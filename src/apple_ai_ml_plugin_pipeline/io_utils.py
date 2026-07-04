from __future__ import annotations

import hashlib
import html.parser
import json
import re
import urllib.parse
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from . import pipeline_state as state

class LinkParser(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return
        for key, value in attrs:
            if key == "href" and value:
                self.links.append(value)


def now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return re.sub(r"-+", "-", slug) or "untitled"


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def absolute_doc_url(value: str) -> str | None:
    if value.startswith("https://developer.apple.com/") or value.startswith("https://apple.github.io/"):
        return value
    if value.startswith("/documentation/"):
        return "https://developer.apple.com" + value
    return None


def endpoint_for_doc_url(url: str) -> str | None:
    parsed = urllib.parse.urlparse(url)
    if parsed.netloc == "apple.github.io":
        return url
    if parsed.netloc != "developer.apple.com":
        return None
    if not parsed.path.startswith("/documentation/"):
        return None
    doc_path = parsed.path.removeprefix("/documentation/").strip("/")
    if not doc_path:
        return None
    return f"https://developer.apple.com/tutorials/data/documentation/{doc_path.lower()}.json"


def doc_url_for_endpoint(endpoint: str) -> str | None:
    parsed = urllib.parse.urlparse(endpoint)
    if parsed.netloc != "developer.apple.com":
        return endpoint if parsed.scheme in {"http", "https"} else None
    prefix = "/tutorials/data/documentation/"
    if not parsed.path.startswith(prefix) or not parsed.path.endswith(".json"):
        return None
    doc_path = parsed.path.removeprefix(prefix).removesuffix(".json")
    if not doc_path:
        return None
    return f"https://developer.apple.com/documentation/{doc_path}"


def title_from_slug(value: str) -> str:
    value = urllib.parse.unquote(value.rstrip("/").split("/")[-1])
    return re.sub(r"[-_]+", " ", value).strip().title()


def primary_skill(seed: dict[str, Any]) -> str:
    return seed["skills"][0]


def active_seeds(seeds: dict[str, Any]) -> list[dict[str, Any]]:
    roots = list(seeds.get("roots", []))
    if state.SOURCE_ROOT_FILTER:
        needle = state.SOURCE_ROOT_FILTER.rstrip("/").lower()
        roots = [
            seed for seed in roots
            if seed.get("url", "").rstrip("/").lower() == needle
            or seed.get("title", "").lower() == state.SOURCE_ROOT_FILTER.lower()
        ]
    if state.SKILL_FILTER:
        roots = [seed for seed in roots if state.SKILL_FILTER in seed.get("skills", [])]
    return roots


def active_seeds_document(seeds: dict[str, Any]) -> dict[str, Any]:
    filtered = dict(seeds)
    filtered["roots"] = active_seeds(seeds)
    return filtered


def skill_record(slug: str) -> dict[str, Any]:
    return next(skill for skill in state.SKILLS if skill["slug"] == slug)


def compact_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def fragment_text(value: Any) -> str:
    if isinstance(value, str):
        return compact_text(value)
    if isinstance(value, list):
        parts: list[str] = []
        for item in value:
            if isinstance(item, dict):
                parts.append(str(item.get("text", "")))
            else:
                parts.append(str(item))
        return compact_text(" ".join(part for part in parts if part))
    return ""


def public_source_cues(source_bits: Any, tags: list[str]) -> list[str]:
    cues: list[str] = []
    if isinstance(source_bits, dict):
        concept_phrase = source_concept_phrase("", source_bits, tags)
        if concept_phrase:
            cues.append(concept_phrase)
        fragments = declaration_text(source_bits)
        if fragments:
            cues.append(f"declaration fragment {fragments}")
        section_titles = [
            str(section.get("title"))
            for section in source_bits.get("topicSections", []) or []
            if isinstance(section, dict) and section.get("title")
        ]
        if section_titles:
            cues.append(", ".join(section_titles[:4]))
    if tags:
        cues.append(", ".join(tags[:4]))

    deduped: list[str] = []
    for cue in cues:
        cleaned = sanitize_generated_summary(compact_text(cue))[:180].rstrip()
        if cleaned and cleaned not in deduped:
            deduped.append(cleaned)
    return deduped


def make_summary(title: str, kind: str, skill: str, tags: list[str], source_bits: Any) -> str:
    from .relationships import relationships_for

    display = skill_record(skill)["display"]
    relationships = relationships_for(source_bits)
    concepts = source_concept_phrase(title, source_bits, tags)
    source_summary = ""
    if isinstance(source_bits, dict):
        source_summary = fragment_text(source_bits.get("abstract"))
        if not source_summary:
            source_summary = source_discussion_text(source_bits)
        if not source_summary and source_bits.get("sphinx_body"):
            section_names = [
                compact_text(str(section.get("title") if isinstance(section, dict) else section))
                for section in source_bits.get("sphinx_sections", []) or []
            ]
            sdk_terms = dedupe_strings([
                *[item for item in section_names if item],
                *[str(item) for item in source_bits.get("sphinx_symbols", []) or []],
                *[str(item).split("(", 1)[0] for item in source_bits.get("sphinx_signatures", []) or []],
            ])
            source_summary = (
                "Python Apple FM SDK source page covering "
                + (", ".join(sdk_terms[:4]) if sdk_terms else title)
                + " workflows and API checks."
            )
        if not source_summary and source_bits.get("sphinx_body"):
            source_summary = compact_text(str(source_bits["sphinx_body"]))[:300]
        if not source_summary and source_bits.get("wwdc_summary"):
            source_summary = compact_text(str(source_bits["wwdc_summary"]))[:300]
        if not source_summary:
            source_summary = curated_root_summary(source_bits)
    section_note = ""
    if relationships.get("topic_sections"):
        sections = ", ".join(relationships["topic_sections"][:3])
        section_note = f" Source sections include {sections}."
    if source_summary and source_summary.lower() != title.lower():
        summary = f"{title}: {source_summary.rstrip('.')}.{section_note}"
    elif relationships.get("topic_sections"):
        sections = ", ".join(relationships["topic_sections"][:3])
        summary = f"{title}: source relationships list {sections} for {display} implementation review."
    elif concepts:
        summary = (
            f"{title}: source metadata identifies {concepts} for {display}; "
            "verify API shape, availability evidence, and fallback behavior before implementation."
        )
    elif tags:
        summary = (
            f"{title}: source metadata is tagged for {', '.join(tags[:3])} in {display}; "
            "verify API shape, availability evidence, and fallback behavior before implementation."
        )
    else:
        summary = ""
    summary = sanitize_generated_summary(compact_text(summary))
    if source_summary and len(summary) < 20:
        summary = f"{summary} Source context: {title}."
    return compact_text(summary)[:520]


def curated_root_summary(source_bits: dict[str, Any]) -> str:
    for key in ("root_summary", "curated_root_summary"):
        summary = fragment_text(source_bits.get(key))
        if summary:
            return sanitize_generated_summary(compact_text(summary))

    metadata = source_bits.get("source_metadata") or source_bits.get("metadata")
    if isinstance(metadata, dict):
        for key in ("root_summary", "curated_root_summary"):
            summary = fragment_text(metadata.get(key))
            if summary:
                return sanitize_generated_summary(compact_text(summary))
    return ""


SOURCE_TERM_STOPWORDS = {
    "about",
    "across",
    "additional",
    "allows",
    "also",
    "and",
    "app",
    "apps",
    "are",
    "around",
    "available",
    "before",
    "can",
    "codevoice",
    "create",
    "creating",
    "could",
    "data",
    "does",
    "either",
    "for",
    "from",
    "have",
    "into",
    "inlinecontent",
    "isactive",
    "needs",
    "not",
    "object",
    "otherwise",
    "overview",
    "provides",
    "reference",
    "similar",
    "that",
    "the",
    "their",
    "then",
    "this",
    "text",
    "type",
    "use",
    "used",
    "uses",
    "using",
    "value",
    "values",
    "variety",
    "version",
    "when",
    "with",
    "work",
    "your",
}


def source_concept_phrase(title: str, source_bits: Any, tags: list[str]) -> str:
    pieces = [title]
    if isinstance(source_bits, dict):
        pieces.extend(
            [
                fragment_text(source_bits.get("abstract")),
                source_discussion_text(source_bits),
                " ".join(
                    str(section.get("title"))
                    for section in source_bits.get("topicSections", []) or []
                    if isinstance(section, dict) and section.get("title")
                ),
            ]
        )
    pieces.extend(tags)
    text = " ".join(piece for piece in pieces if piece)
    terms: list[str] = []
    for raw in re.findall(r"[A-Za-z][A-Za-z0-9]+(?:\.[A-Za-z0-9]+)?", text):
        lower = raw.lower()
        if len(raw) < 3 or lower in SOURCE_TERM_STOPWORDS:
            continue
        if lower not in [term.lower() for term in terms]:
            terms.append(raw)
        if len(terms) >= 7:
            break
    if terms:
        return ", ".join(terms)
    filtered_tags = [
        tag
        for tag in tags
        if re.sub(r"[^a-z0-9]+", "", tag.lower()) not in SOURCE_TERM_STOPWORDS
    ]
    if filtered_tags:
        return ", ".join(filtered_tags[:3])
    if re.sub(r"[^a-z0-9]+", "", title.lower()) in SOURCE_TERM_STOPWORDS:
        return ""
    return title


def sanitize_generated_summary(summary: str) -> str:
    return re.sub(r"\bmetadata for\b", "metadata associated with", summary, flags=re.IGNORECASE)


def signature_from_reference(ref: dict[str, Any]) -> str | None:
    text = declaration_text(ref)
    text = re.sub(r"\s+", " ", text)
    declaration_pattern = r"(^[+-]\s)|\(|\b(func|class|struct|protocol|enum|var|let|init|case|macro|associatedtype|typealias)\b"
    if 4 <= len(text) <= 180 and re.search(declaration_pattern, text):
        return text
    return None


def declaration_text(source_bits: dict[str, Any]) -> str:
    fragments = source_bits.get("fragments")
    if isinstance(fragments, list):
        text = "".join(str(part.get("text", "")) for part in fragments if isinstance(part, dict)).strip()
        if text:
            return compact_text(text)

    metadata = source_bits.get("metadata")
    if isinstance(metadata, dict) and isinstance(metadata.get("fragments"), list):
        text = "".join(str(part.get("text", "")) for part in metadata["fragments"] if isinstance(part, dict)).strip()
        if text:
            return compact_text(text)

    for section in source_bits.get("primaryContentSections", []) or []:
        if not isinstance(section, dict) or section.get("kind") != "declarations":
            continue
        for declaration in section.get("declarations", []) or []:
            if not isinstance(declaration, dict) or not isinstance(declaration.get("tokens"), list):
                continue
            text = "".join(str(part.get("text", "")) for part in declaration["tokens"] if isinstance(part, dict)).strip()
            if text:
                return compact_text(text)
    return ""


def source_discussion_text(source_bits: dict[str, Any]) -> str:
    direct = fragment_text(source_bits.get("discussion"))
    if direct:
        return direct
    chunks: list[str] = []
    for section in source_bits.get("primaryContentSections", []) or []:
        if not isinstance(section, dict) or section.get("kind") != "content":
            continue
        chunks.append(public_content_text(section.get("content", [])))
    for section in source_bits.get("sections", []) or []:
        if isinstance(section, dict):
            chunks.append(public_content_text(section.get("content", [])))
    return compact_text(" ".join(chunk for chunk in chunks if chunk))[:520]


def public_content_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        chunks: list[str] = []
        for item in value:
            if isinstance(item, str):
                chunks.append(item)
            elif isinstance(item, dict):
                chunks.append(str(item.get("text") or item.get("inlineContent") or ""))
                chunks.append(public_content_text(item.get("content", [])))
        return compact_text(" ".join(chunk for chunk in chunks if chunk))
    if isinstance(value, dict):
        return public_content_text(value.get("content", []))
    return ""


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




def dedupe_strings(values: list[str]) -> list[str]:
    output: list[str] = []
    for value in values:
        cleaned = compact_text(str(value))
        if cleaned and cleaned not in output:
            output.append(cleaned)
    return output
