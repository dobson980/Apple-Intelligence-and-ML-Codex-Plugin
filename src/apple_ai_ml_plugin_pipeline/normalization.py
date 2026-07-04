from __future__ import annotations

import html
import json
import re
import urllib.parse
from pathlib import Path
from typing import Any

from . import quality_gates
from .availability import availability_details, availability_note, availability_text, parse_prose_availability, source_platform_entries
from .crawl import cache_name, cached_fetch
from .examples import example_evidence_for, examples_for, is_template_example
from .io_utils import (
    absolute_doc_url,
    compact_text,
    declaration_text,
    dedupe_strings,
    doc_url_for_endpoint,
    endpoint_for_doc_url,
    fragment_text,
    LinkParser,
    make_summary,
    primary_skill,
    public_content_text,
    public_source_cues,
    read_json,
    sha256_text,
    signature_from_reference,
    skill_record,
    slugify,
    source_discussion_text,
    source_family_for_url,
    source_root_key,
    title_from_slug,
)
from .relationships import real_relationship_count, relationship_evidence_for, relationships_for
from .source_normalization import sphinx_api_metadata as normalized_sphinx_api_metadata
from . import pipeline_state as state

def public_source_fingerprint(source_bits: Any) -> Any:
    if not isinstance(source_bits, dict):
        return type(source_bits).__name__
    keys = [
        "abstract",
        "discussion",
        "fragments",
        "identifier",
        "kind",
        "metadata",
        "platforms",
        "primaryContentSections",
        "references",
        "role",
        "seeAlsoSections",
        "title",
        "topicSections",
        "url",
    ]
    return {key: source_bits.get(key) for key in keys if key in source_bits}


def source_family_for_url(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower()
    path = parsed.path.lower()
    if host == "developer.apple.com" and path.startswith("/videos/"):
        return "wwdc"
    if host == "developer.apple.com":
        return "apple-docc"
    if host == "apple.github.io" and path.startswith("/python-apple-fm-sdk"):
        return "python-apple-fm-sdk"
    if host == "apple.github.io" and path.startswith("/coreai-torch"):
        return "coreai-torch"
    if host == "apple.github.io" and path.startswith("/coreai-optimization"):
        return "coreai-optimization"
    if host == "github.com" and path.startswith("/apple/"):
        return "apple-github"
    if host == "github.com" and path.startswith("/ml-explore/"):
        return "ml-explore-github"
    return host or "unknown"


def source_root_key(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    normalized = parsed._replace(query="", fragment="", path=parsed.path.rstrip("/").lower()).geturl()
    return normalized.rstrip("/")


def row_crawl_endpoints(row: dict[str, Any], crawl_urls: set[str]) -> set[str]:
    endpoints = {str(item) for item in row.get("crawl_endpoints", []) if isinstance(item, str)}
    matched = endpoints & crawl_urls
    if matched:
        return matched
    derived = endpoint_for_doc_url(str(row.get("source_url", "")))
    if derived and derived in crawl_urls:
        return {derived}
    return set()


def should_include_ref_url(ref_url: str, seed: dict[str, Any]) -> bool:
    ref_path = urllib.parse.urlparse(ref_url).path.rstrip("/").lower()
    seed_path = urllib.parse.urlparse(seed["url"]).path.rstrip("/").lower()
    endpoint_path = urllib.parse.urlparse(seed["endpoint"]).path.rstrip("/").lower()
    endpoint_doc_path = endpoint_path.removeprefix("/tutorials/data/documentation/").removesuffix(".json")
    endpoint_public_path = f"/documentation/{endpoint_doc_path}".rstrip("/").lower()
    root_seed = seed_path == endpoint_public_path
    if root_seed:
        return ref_path == seed_path or ref_path.startswith(seed_path + "/")
    return ref_path == seed_path or ref_path.startswith(seed_path + "/")


NON_TOPIC_ARTIFACT_TITLE_RE = re.compile(r"^(?:Figure|Fig\.?|Table|Listing|Image)\s*\d+\b", re.IGNORECASE)
MEDIA_ONLY_ARTIFACT_ANCHOR_RE = re.compile(
    r"^(?:figure|fig|image|media|video|listing|table)[-_]?\d+$",
    re.IGNORECASE,
)
NON_TOPIC_ARTIFACT_KINDS = {"figure", "image", "listing", "media", "table", "video"}


def is_non_topic_artifact(title: str, source_bits: Any) -> bool:
    normalized_title = str(title or "").strip()
    if NON_TOPIC_ARTIFACT_TITLE_RE.search(normalized_title):
        return True
    if not isinstance(source_bits, dict):
        return False

    raw_metadata = source_bits.get("metadata") if isinstance(source_bits.get("metadata"), dict) else {}
    kind = str(source_bits.get("kind") or source_bits.get("role") or raw_metadata.get("role") or "").strip().lower()
    if kind in NON_TOPIC_ARTIFACT_KINDS:
        return True

    ref_url = str(source_bits.get("url") or "")
    fragment = urllib.parse.urlparse(ref_url).fragment
    return bool(fragment and MEDIA_ONLY_ARTIFACT_ANCHOR_RE.fullmatch(fragment))


def parse_docc_cache(path: Path, seed: dict[str, Any], crawl_endpoint: str | None = None) -> list[dict[str, Any]]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []

    rows: list[dict[str, Any]] = []
    seed_skill = primary_skill(seed)
    seed_tags = list(seed.get("tags", []))
    endpoint_public_url = doc_url_for_endpoint(crawl_endpoint or "") if crawl_endpoint else None
    seed_url_key = source_root_key(seed["url"])
    endpoint_url_key = source_root_key(endpoint_public_url or "")
    use_seed_root = bool(crawl_endpoint == seed.get("endpoint") and endpoint_public_url and endpoint_url_key != seed_url_key)
    root_url = seed["url"] if use_seed_root else absolute_doc_url(str(data.get("url", ""))) or endpoint_public_url or seed["url"]
    root_title = seed["title"] if use_seed_root else data.get("metadata", {}).get("title") or seed["title"]
    root_kind = data.get("metadata", {}).get("role") or "root"
    root_row = topic_row(root_url, root_title, root_kind, seed_skill, seed.get("skills", []), seed_tags, data, seed["url"])
    rows.append(root_row)

    refs = data.get("references", {})
    if not isinstance(refs, dict):
        return rows
    for identifier, ref in refs.items():
        if not isinstance(ref, dict):
            continue
        ref_url = absolute_doc_url(str(ref.get("url", "")))
        if not ref_url:
            continue
        if not should_include_ref_url(ref_url, seed):
            continue
        title = str(ref.get("title") or title_from_slug(ref_url))
        if is_non_topic_artifact(title, ref):
            continue
        kind = str(ref.get("kind") or ref.get("role") or "symbol")
        row = topic_row(ref_url, title, kind, seed_skill, seed.get("skills", []), seed_tags, ref, seed["url"])
        sig = signature_from_reference(ref)
        if sig:
            row["api_signatures"] = [sig]
        rows.append(row)
    return rows


def topic_row(
    source_url: str,
    title: str,
    kind: str,
    skill: str,
    skills: list[str],
    tags: list[str],
    source_bits: Any,
    source_root: str | None = None,
) -> dict[str, Any]:
    canonical_source = urllib.parse.urlparse(source_url)._replace(query="", fragment="").geturl()
    canonical_id = slugify(urllib.parse.urlparse(canonical_source).path) or slugify(title)
    source_metadata = source_metadata_for(source_bits, canonical_source, kind)
    summary = make_summary(title, kind, skill, tags, source_bits)
    availability = availability_details(source_bits)
    relationships = relationships_for(source_bits)
    api_signatures = api_signatures_for(source_bits)
    symbols = symbols_for(title, source_bits)
    example_source_bits = dict(source_bits) if isinstance(source_bits, dict) else source_bits
    if isinstance(example_source_bits, dict):
        example_source_bits.setdefault("primary_skill", skill)
        example_source_bits.setdefault("owning_skill", skill)
        example_source_bits.setdefault("secondary_skills", [item for item in skills if item != skill])
    examples = examples_for(title, canonical_source, tags, example_source_bits, skill)
    summary_evidence = summary_evidence_for(source_bits)
    relationship_evidence = relationship_evidence_for(relationships)
    example_evidence = example_evidence_for(examples, source_bits, canonical_source)
    quality = quality_for_row_parts(
        summary,
        availability,
        examples,
        relationships,
        symbols,
        api_signatures,
        source_metadata,
    )
    hash_input = json.dumps(
        {
            "url": canonical_source,
            "title": title,
            "kind": kind,
            "primary_skill": skill,
            "tags": tags,
            "source_metadata": source_metadata,
            "summary": summary,
        },
        sort_keys=True,
        ensure_ascii=True,
    )
    content_input = json.dumps(
        {
            "source_fingerprint": public_source_fingerprint(source_bits),
            "summary": summary,
            "availability": availability,
            "api_signatures": api_signatures,
            "symbols": symbols,
            "examples": examples,
            "relationships": relationships,
            "summary_evidence": summary_evidence,
            "availability_evidence": availability["availability_evidence"],
            "example_evidence": example_evidence,
            "relationship_evidence": relationship_evidence,
            "quality": quality,
        },
        sort_keys=True,
        ensure_ascii=True,
    )
    return {
        "schema_version": 6,
        "canonical_id": canonical_id,
        "title": title,
        "source_url": canonical_source,
        "source_family": source_family_for_url(canonical_source),
        "source_metadata": source_metadata,
        "source_root": urllib.parse.urlparse(source_root or canonical_source)._replace(query="", fragment="").geturl(),
        "kind": kind,
        "primary_skill": skill,
        "secondary_skills": [item for item in skills if item != skill],
        "tags": tags,
        "availability": availability["availability"],
        "availability_status": availability["availability_status"],
        "platforms": availability["platforms"],
        "introduced": availability["introduced"],
        "deprecated": availability["deprecated"],
        "beta": availability["beta"],
        "source_limitations": availability["source_limitations"],
        "api_signatures": api_signatures,
        "symbols": symbols,
        "summary": summary,
        "summary_evidence": summary_evidence,
        "availability_evidence": availability["availability_evidence"],
        "implementation_guidance": guidance_for(title, skill, tags, source_bits),
        "pitfalls": pitfalls_for(title, source_bits),
        "examples": examples,
        "example_evidence": example_evidence,
        "relationships": relationships,
        "relationship_evidence": relationship_evidence,
        "quality": quality,
        "semantic_hash": sha256_text(hash_input),
        "content_hash": sha256_text(content_input),
        "extraction_status": "parsed",
    }


def refresh_row_hashes(row: dict[str, Any]) -> dict[str, Any]:
    semantic_input = json.dumps(
        {
            "url": row.get("source_url"),
            "title": row.get("title"),
            "kind": row.get("kind"),
            "primary_skill": row.get("primary_skill"),
            "tags": row.get("tags", []),
            "source_metadata": row.get("source_metadata", {}),
            "summary": row.get("summary", ""),
        },
        sort_keys=True,
        ensure_ascii=True,
    )
    content_input = json.dumps(
        {
            "source_url": row.get("source_url"),
            "source_family": row.get("source_family"),
            "source_metadata": row.get("source_metadata", {}),
            "summary": row.get("summary", ""),
            "availability": row.get("availability"),
            "availability_evidence": row.get("availability_evidence", {}),
            "api_signatures": row.get("api_signatures", []),
            "symbols": row.get("symbols", []),
            "examples": row.get("examples", []),
            "example_evidence": row.get("example_evidence", []),
            "relationships": row.get("relationships", {}),
            "relationship_evidence": row.get("relationship_evidence", []),
            "quality": row.get("quality", {}),
        },
        sort_keys=True,
        ensure_ascii=True,
    )
    row["semantic_hash"] = sha256_text(semantic_input)
    row["content_hash"] = sha256_text(content_input)
    return row


def summary_evidence_for(source_bits: Any) -> list[str]:
    evidence: list[str] = []
    if not isinstance(source_bits, dict):
        return ["source-metadata"]
    if fragment_text(source_bits.get("abstract")):
        evidence.append("abstract")
    if source_discussion_text(source_bits):
        evidence.append("discussion")
    if source_bits.get("topicSections"):
        evidence.append("topicSections")
    if source_bits.get("references"):
        evidence.append("references")
    if source_bits.get("sphinx_body"):
        evidence.append("sphinx-body")
    if source_bits.get("wwdc_summary"):
        evidence.append("wwdc-summary")
    if source_bits.get("playbook"):
        evidence.append("playbook")
    return evidence or ["source-metadata"]


def source_metadata_for(source_bits: Any, source_url: str, kind: str) -> dict[str, Any]:
    metadata: dict[str, Any] = {}
    source_family = source_family_for_url(source_url)
    metadata["source_family"] = source_family
    metadata["source_page_type"] = kind
    metadata["path_components"] = [part for part in urllib.parse.urlparse(source_url).path.split("/") if part]
    if not isinstance(source_bits, dict):
        metadata["family"] = source_family
        return metadata

    raw_metadata = source_bits.get("metadata") if isinstance(source_bits.get("metadata"), dict) else {}
    identifier = source_bits.get("identifier")
    if isinstance(identifier, dict):
        metadata["docc_identifier"] = identifier.get("url")
        if identifier.get("interfaceLanguage"):
            metadata["language"] = identifier.get("interfaceLanguage")
    elif identifier:
        metadata["docc_identifier"] = identifier
    if source_bits.get("kind"):
        metadata["docc_kind"] = source_bits.get("kind")
    elif raw_metadata.get("role"):
        metadata["docc_kind"] = raw_metadata.get("role")
    modules = raw_metadata.get("modules")
    if isinstance(modules, list) and modules and isinstance(modules[0], dict):
        module = str(modules[0].get("name") or "").strip()
        if module:
            metadata["module"] = module
            metadata["framework"] = module
    if "language" not in metadata:
        for variant in source_bits.get("variants", []) or []:
            if not isinstance(variant, dict):
                continue
            for trait in variant.get("traits", []) or []:
                if isinstance(trait, dict) and trait.get("interfaceLanguage"):
                    metadata["language"] = trait["interfaceLanguage"]
                    break
            if "language" in metadata:
                break
    if source_family == "python-apple-fm-sdk":
        metadata["language"] = "python"
        metadata["package"] = "apple_fm_sdk"
        usable_python_symbols = [
            symbol for symbol in source_bits.get("sphinx_symbols", []) or []
            if not re.search(r"\s", str(symbol))
        ]
        if source_bits.get("sphinx_signatures") and not usable_python_symbols:
            metadata["symbol_limitation"] = "sphinx-page-exposes-cli-command-without-api-symbol"
    metadata["has_declaration"] = bool(declaration_text(source_bits) or source_bits.get("sphinx_signatures"))
    metadata["has_discussion"] = bool(source_discussion_text(source_bits))
    metadata["has_topics"] = bool(source_bits.get("topicSections") or source_bits.get("sphinx_sections"))
    metadata["has_availability"] = bool(source_platform_entries(source_bits) or parse_prose_availability(availability_text(source_bits))[0])
    if source_family == "wwdc":
        for key in ("example_language", "example_files", "resource_links", "digest_hash", "public_safe_digest_hash"):
            if key in source_bits:
                metadata[key] = source_bits[key]
    if metadata.get("symbol_limitation"):
        pass
    elif not metadata.get("has_declaration") and kind not in {"symbol", "sphinx-page"}:
        metadata["symbol_limitation"] = "no-declaration-expected-for-page-type"
    elif not metadata.get("has_declaration") and kind == "sphinx-page":
        metadata["parser_limitation"] = "sphinx-page-did-not-expose-python-domain-signatures"
        metadata["symbol_limitation"] = "sphinx-page-did-not-expose-python-domain-signatures"
    elif not metadata.get("has_declaration"):
        metadata["symbol_limitation"] = "declaration-not-present-in-source"
    return metadata


def guidance_for(title: str, skill: str, tags: list[str], source_bits: Any) -> list[str]:
    display = skill_record(skill)["display"]
    cues = public_source_cues(source_bits, tags)
    primary = cues[0] if cues else title
    guidance = [
        f"Apply `{title}` when {display} work involves {primary[:160].rstrip('.')}.",
    ]
    relationships = relationships_for(source_bits)
    if relationships.get("topic_sections"):
        guidance.append(
            "Check the related source sections before coding: "
            + ", ".join(relationships["topic_sections"][:3])
            + "."
        )
    availability = availability_details(source_bits)
    if availability["platforms"]:
        guidance.append("Gate implementation to captured platforms: " + ", ".join(availability["platforms"][:6]) + ".")
    return guidance


def pitfalls_for(title: str, source_bits: Any) -> list[str]:
    details = availability_details(source_bits)
    if details["availability_status"] == "not-published-in-source":
        reason = details.get("availability_evidence", {}).get("verified_absent_reason") or "source-lacks-platform-table"
        return [f"Availability limitation ({reason}): verify current platform requirements against the source URL before shipping."]
    platform_note = ", ".join(details["platforms"][:6]) if details["platforms"] else details["availability_status"]
    pitfalls = [f"Gate this API to captured availability evidence ({platform_note}) before exposing it in app code."]
    if details["beta"]:
        pitfalls.append("Treat beta APIs as source-sensitive and isolate call sites behind availability checks.")
    if details["source_limitations"]:
        pitfalls.append("Record source limitations explicitly: " + ", ".join(details["source_limitations"][:3]) + ".")
    return pitfalls

def quality_for_row_parts(
    summary: str,
    availability: dict[str, Any],
    examples: list[dict[str, str]],
    relationships: dict[str, list[str]],
    symbols: list[str],
    api_signatures: list[str],
    source_metadata: dict[str, Any],
) -> dict[str, str]:
    keyword_bag = re.match(r"^(maps|documents|covers)\s+[`A-Za-z0-9_.:/() -]+(?:,\s*[`A-Za-z0-9_.:/() -]+)+\.?$", summary, re.I)
    source_backed_summary = bool(
        source_metadata.get("has_declaration")
        or source_metadata.get("has_discussion")
        or source_metadata.get("has_topics")
        or source_metadata.get("source_family") in {"wwdc", "python-apple-fm-sdk", "github"}
    )
    minimum_summary_length = 20 if source_backed_summary else 45
    summary_status = "pass" if len(summary) >= minimum_summary_length and not keyword_bag else "fail"
    availability_status = "pass"
    if availability["availability_status"] == "not-published-in-source":
        evidence = availability.get("availability_evidence", {})
        availability_status = "limitation" if evidence.get("verified_absent_reason") else "fail"
    elif availability.get("source_limitations"):
        availability_status = "limitation"
    examples_status = "pass" if examples and not any(is_template_example(example) for example in examples) else "limitation"
    if any(is_template_example(example) for example in examples):
        examples_status = "fail"
    relationships_status = "pass" if real_relationship_count(relationships) else "limitation" if relationships.get("no_relationship_reason") else "fail"
    symbol_limitation = (
        source_metadata.get("symbol_limitation")
        or source_metadata.get("verified_no_symbol_reason")
        or source_metadata.get("parser_limitation")
    )
    symbols_status = "pass" if symbols or api_signatures else "limitation" if symbol_limitation else "fail"
    return {
        "summary": summary_status,
        "availability": availability_status,
        "examples": examples_status,
        "relationships": relationships_status,
        "symbols": symbols_status,
    }


def api_signatures_for(source_bits: Any) -> list[str]:
    if not isinstance(source_bits, dict):
        return []
    signatures: list[str] = []
    for signature in source_bits.get("sphinx_signatures", []) or []:
        signatures.append(str(signature))
    signature = signature_from_reference(source_bits)
    if signature:
        signatures.append(signature)
    return dedupe_strings(signatures)[:16]


def symbols_for(title: str, source_bits: Any) -> list[str]:
    if not isinstance(source_bits, dict):
        return []
    symbols: list[str] = []

    def add(value: Any) -> None:
        text = compact_text(str(value or ""))
        if not text:
            return
        if re.search(r"\s", text):
            return
        if len(text) > 80 or text.lower() in {"overview", "technology", "technologies"}:
            return
        if text not in symbols:
            symbols.append(text)

    if str(source_bits.get("kind") or source_bits.get("role") or "").lower() == "symbol":
        add(title)
    for symbol in source_bits.get("sphinx_symbols", []) or []:
        add(symbol)
    metadata = source_bits.get("metadata")
    if isinstance(metadata, dict) and str(metadata.get("role") or "").lower() == "symbol":
        add(title)
    for fragments in (source_bits.get("fragments"), metadata.get("fragments") if isinstance(metadata, dict) else None):
        if not isinstance(fragments, list):
            continue
        for part in fragments:
            if isinstance(part, dict) and part.get("kind") in {"identifier", "typeIdentifier"}:
                add(part.get("text"))

    references = source_bits.get("references")
    if isinstance(references, dict):
        identifiers: set[str] = set()
        for section in source_bits.get("topicSections", []) or []:
            if isinstance(section, dict):
                identifiers.update(str(item) for item in section.get("identifiers", []) if item)
        for identifier in identifiers:
            ref = references.get(identifier)
            if isinstance(ref, dict) and str(ref.get("kind") or ref.get("role") or "").lower() == "symbol":
                add(ref.get("title"))
    return symbols[:16]


def html_text(html_value: str) -> str:
    text = re.sub(r"<script\b.*?</script>", " ", html_value, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<style\b.*?</style>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    return compact_text(html.unescape(text))


def sphinx_api_metadata(url: str, title: str, html_value: str) -> dict[str, Any]:
    return normalized_sphinx_api_metadata(url, title, html_value)


def python_sdk_rows(seeds: dict[str, Any]) -> list[dict[str, Any]]:
    candidates = [root for root in seeds["roots"] if "python-apple-fm-sdk" in root["skills"]]
    if not candidates:
        return []
    seed = candidates[0]
    root_path = state.RAW_CACHE / cache_name(seed["endpoint"])
    root_html = ""
    if root_path.exists():
        root_html = root_path.read_text(encoding="utf-8", errors="ignore")
    root_bits = sphinx_api_metadata(seed["url"], seed["title"], root_html) if root_html else {**seed, "url": seed["url"]}
    rows = [topic_row(seed["url"], seed["title"], "sphinx-root", "python-apple-fm-sdk", seed["skills"], seed["tags"], root_bits, seed["url"])]
    if not root_path.exists():
        return rows
    try:
        parser = LinkParser()
        parser.feed(root_html)
    except OSError:
        return rows
    for href in parser.links:
        if href.startswith(("#", "mailto:")):
            continue
        if not href.endswith(".html"):
            continue
        url = urllib.parse.urljoin(seed["url"], href)
        if any(part in url for part in ("genindex", "search", "_sources", "_static")):
            continue
        title = title_from_slug(url.removesuffix(".html"))
        page_path, error = cached_fetch(url)
        html_value = ""
        if page_path and page_path.exists() and not error:
            html_value = page_path.read_text(encoding="utf-8", errors="ignore")
        source_bits = sphinx_api_metadata(url, title, html_value) if html_value else {"url": url, "source_family": "python-apple-fm-sdk"}
        rows.append(topic_row(url, title, "sphinx-page", "python-apple-fm-sdk", seed["skills"], seed["tags"], source_bits, seed["url"]))
    return rows


def dedupe_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    state.LAST_DEDUPE_SUPPRESSED.clear()
    seen: dict[str, int] = {}
    seen_url: dict[str, dict[str, Any]] = {}
    seen_url_index: dict[str, int] = {}
    output: list[dict[str, Any]] = []
    for row in rows:
        url = row["source_url"]
        if url in seen_url:
            existing = seen_url[url]
            merged = merge_duplicate_rows(existing, row)
            seen_url[url] = merged
            output[seen_url_index[url]] = merged
            state.LAST_DEDUPE_SUPPRESSED.append({"source_url": url, "kept_skill": existing["primary_skill"], "suppressed_skill": row["primary_skill"]})
            continue
        base = row["canonical_id"]
        if base in seen:
            seen[base] += 1
            row["canonical_id"] = f"{base}-{seen[base]}"
        else:
            seen[base] = 0
        seen_url[url] = row
        seen_url_index[url] = len(output)
        output.append(row)
    return output


def merge_duplicate_rows(existing: dict[str, Any], candidate: dict[str, Any]) -> dict[str, Any]:
    preferred = candidate if row_quality_score(candidate) > row_quality_score(existing) else existing
    other = existing if preferred is candidate else candidate
    merged = dict(preferred)
    primary_skill_value = existing["primary_skill"]
    merged["canonical_id"] = existing["canonical_id"]
    merged["primary_skill"] = primary_skill_value
    merged_secondaries = (
        set(existing.get("secondary_skills", []))
        | {candidate["primary_skill"]}
        | set(candidate.get("secondary_skills", []))
    ) - {primary_skill_value}
    merged["secondary_skills"] = sorted(merged_secondaries)
    merged["tags"] = sorted(set(existing.get("tags", [])) | set(candidate.get("tags", [])))
    merged["api_signatures"] = sorted(set(existing.get("api_signatures", [])) | set(candidate.get("api_signatures", [])))[:16]
    merged["symbols"] = sorted(set(existing.get("symbols", [])) | set(candidate.get("symbols", [])))[:16]
    merged["relationships"] = merge_relationships(existing.get("relationships", {}), candidate.get("relationships", {}))
    merged["examples"] = merge_examples(existing.get("examples", []), candidate.get("examples", []))
    merged["summary_evidence"] = dedupe_strings(existing.get("summary_evidence", []) + candidate.get("summary_evidence", []))
    merged["relationship_evidence"] = relationship_evidence_for(merged["relationships"])
    merged["example_evidence"] = [
        *existing.get("example_evidence", []),
        *candidate.get("example_evidence", []),
    ][: len(merged["examples"]) or None]
    merged["quality"] = quality_for_row_parts(
        merged.get("summary", ""),
        {
            "availability_status": merged.get("availability_status"),
            "availability_evidence": merged.get("availability_evidence", {}),
            "source_limitations": merged.get("source_limitations", []),
        },
        merged.get("examples", []),
        merged.get("relationships", {}),
        merged.get("symbols", []),
        merged.get("api_signatures", []),
        merged.get("source_metadata", {}),
    )
    merged_crawl_endpoints = set(existing.get("crawl_endpoints", [])) | set(candidate.get("crawl_endpoints", []))
    if merged_crawl_endpoints:
        merged["crawl_endpoints"] = sorted(merged_crawl_endpoints)[:16]
    if row_quality_score(other) > row_quality_score(preferred):
        merged["source_metadata"] = other.get("source_metadata", merged.get("source_metadata", {}))
    return merged


def row_quality_score(row: dict[str, Any]) -> int:
    metadata = row.get("source_metadata", {})
    score = 0
    if row.get("availability_status") != "not-published-in-source":
        score += 30
    score += min(len(row.get("platforms", [])), 8) * 3
    score += min(len(row.get("api_signatures", [])), 8) * 5
    score += min(len(row.get("symbols", [])), 16) * 2
    score += min(len(row.get("examples", [])), 4) * 2
    score += min(real_relationship_count(row.get("relationships", {})), 6) * 6
    if isinstance(metadata, dict):
        for key in ("has_availability", "has_declaration", "has_discussion", "has_topics"):
            if metadata.get(key):
                score += 4
        for key in ("docc_identifier", "module", "framework", "language"):
            if metadata.get(key):
                score += 2
    summary = str(row.get("summary", ""))
    if summary and "metadata for" not in summary:
        score += 2
    if len(summary) >= 80:
        score += 1
    return score


def merge_relationships(first: Any, second: Any) -> dict[str, list[str]]:
    merged: dict[str, list[str]] = {}
    for relationships in (first, second):
        if not isinstance(relationships, dict):
            continue
        for key, values in relationships.items():
            if isinstance(values, list):
                merged[key] = dedupe_strings([*merged.get(key, []), *[str(value) for value in values]])[:16]
    if any(key != "no_relationship_reason" for key in merged):
        merged.pop("no_relationship_reason", None)
    return merged


def merge_examples(first: Any, second: Any) -> list[dict[str, Any]]:
    merged: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str, str]] = set()
    for examples in (first, second):
        if not isinstance(examples, list):
            continue
        for example in examples:
            if not isinstance(example, dict):
                continue
            key = (
                str(example.get("title") or "").strip().lower(),
                str(example.get("source_url") or "").strip(),
                str(example.get("derived_from") or "").strip(),
                str(example.get("example_kind") or "").strip(),
            )
            if key in seen:
                continue
            seen.add(key)
            merged.append({str(k): v for k, v in example.items()})
    return merged[:6]
