#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import html.parser
import json
import os
import re
import subprocess
import sys
import textwrap
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
CACHE_ROOT = REPO_ROOT / ".cache" / "apple-docs"
RAW_CACHE = CACHE_ROOT / "raw"
DISCOVERED_PATH = CACHE_ROOT / "discovered.json"
SEEDS_PATH = REPO_ROOT / "sources" / "apple-doc-seeds.json"
PLAYBOOKS_DIR = REPO_ROOT / "sources" / "skill-playbooks"
WWDC_ENV = "APPLE_WWDC_CORPUS"
DEFAULT_WWDC_PATH = Path.home() / "Downloads" / "Foundation Models and CoreML"
WWDC_PATH = Path(os.environ.get(WWDC_ENV, str(DEFAULT_WWDC_PATH))).expanduser()
FORCE_REFRESH = False
OFFLINE = False
SOURCE_ROOT_FILTER: str | None = None
SKILL_FILTER: str | None = None
FAIL_ON_PARTIAL = False
LAST_DEDUPE_SUPPRESSED: list[dict[str, str]] = []

SKILLS: list[dict[str, Any]] = [
    {
        "slug": "foundation-models",
        "display": "Foundation Models",
        "short": "Build with Apple's Foundation Models framework",
        "description": "Foundation Models workflows for Apple Intelligence sessions, prompts, guided generation, Generable types, tools, multimodal input, dynamic profiles, Private Cloud Compute, custom providers, context, safety, and performance.",
        "color": "#1F7A8C",
        "focus": [
            "Choose session boundaries, model/profile assumptions, and prompt context deliberately.",
            "Model structured output with guided generation and validate tool calls before side effects.",
            "Separate on-device, Private Cloud Compute, and custom-provider decisions with explicit privacy notes.",
        ],
    },
    {
        "slug": "core-ai",
        "display": "Core AI",
        "short": "Use Core AI runtime and authoring workflows",
        "description": "Core AI workflows for OS27 runtime adoption, .aimodel assets, Core AI Torch and Optimization, specialization, caching, ahead-of-time compile, debugging, deployment, and Core ML migration boundaries.",
        "color": "#2563EB",
        "focus": [
            "Use Core AI for new runtime and authoring paths where .aimodel deployment is the target.",
            "Plan specialization, caching, and ahead-of-time compilation as build and launch-time concerns.",
            "Keep Core ML migration decisions explicit when existing .mlmodel pipelines are already stable.",
        ],
    },
    {
        "slug": "core-ml",
        "display": "Core ML",
        "short": "Integrate and deploy Core ML models",
        "description": "Core ML workflows for model integration, inputs and outputs, compute devices and plans, model encryption, state, tensors, deployment, and migration boundaries with Core AI.",
        "color": "#0F766E",
        "focus": [
            "Inspect model inputs, outputs, compute plans, and state before wiring UI behavior.",
            "Choose compute devices with latency, memory, battery, and deployment constraints in view.",
            "Document encryption, app thinning, and migration boundaries before replacing a Core ML path.",
        ],
    },
    {
        "slug": "python-apple-fm-sdk",
        "display": "Python Apple FM SDK",
        "short": "Automate Foundation Models with Python and fm",
        "description": "Python Apple FM SDK workflows for the fm CLI and Python package, sessions, streaming, guided generation, tools, evaluation workflows, and runnable Python examples.",
        "color": "#7C3AED",
        "focus": [
            "Use the Python SDK for local scripting, repeatable evaluations, and automation around Foundation Models.",
            "Keep Python examples minimal and environment-scoped; never assume app runtime entitlements.",
            "Separate CLI usage, Python session code, streaming, tools, and evaluation outputs.",
        ],
    },
    {
        "slug": "app-intents-apple-intelligence",
        "display": "App Intents + Apple Intelligence",
        "short": "Expose app actions and entities to system AI",
        "description": "App Intents Apple Intelligence workflows for Siri, Shortcuts, Spotlight, App Schemas, entity and query design, and discoverability across Apple Intelligence surfaces.",
        "color": "#B45309",
        "focus": [
            "Start from app nouns and user-visible actions, then choose AppEntity, query, and intent shapes.",
            "Use App Schemas when a system domain exists; use custom intents only when the app model requires it.",
            "Design result display, disambiguation, and side-effect confirmation before adding shortcuts.",
        ],
    },
    {
        "slug": "visual-intelligence",
        "display": "Visual Intelligence",
        "short": "Integrate Visual Intelligence and semantic search",
        "description": "Visual Intelligence workflows for semantic content search, IntentValueQuery, cross-platform image search, App Intents entities, and system-store integrations.",
        "color": "#BE123C",
        "focus": [
            "Define the entity result people should see before implementing image or semantic search.",
            "Keep IntentValueQuery fast, ranked, and bounded across iOS, iPadOS, and macOS inputs.",
            "Use OpenIntent and semantic content search to bridge system results to deep app navigation.",
        ],
    },
    {
        "slug": "evaluations",
        "display": "Evaluations",
        "short": "Evaluate prompts, tools, and agentic apps",
        "description": "Evaluations workflows for datasets, metrics, model-as-judge checks, tool-call evaluation, prompt hill-climbing, and Swift Testing integration.",
        "color": "#4D7C0F",
        "focus": [
            "Define the behavior under test, dataset, metric, and pass threshold before changing prompts.",
            "Use model-as-judge only with rubrics, calibration examples, and human-review fallbacks.",
            "Track tool-call correctness separately from final-answer quality.",
        ],
    },
    {
        "slug": "app-intents-testing",
        "display": "AppIntentsTesting",
        "short": "Validate App Intents adoption",
        "description": "AppIntentsTesting workflows for intent definitions, entity and query validation, annotations, resolved-result checks, and regression coverage.",
        "color": "#C2410C",
        "focus": [
            "Test entity queries, parameter resolution, annotations, and result contracts independently.",
            "Use fixtures that represent real app nouns without coupling tests to production stores.",
            "Add intent tests before expanding Siri, Shortcuts, Spotlight, or Visual Intelligence exposure.",
        ],
    },
    {
        "slug": "music-understanding",
        "display": "Music Understanding",
        "short": "Analyze music and audio signals",
        "description": "Music Understanding workflows for sessions, analysis types, beat, key, tempo, loudness, instrument results, and audio provider patterns.",
        "color": "#9333EA",
        "focus": [
            "Choose the analysis type and audio provider before building app-facing results.",
            "Treat tempo, key, beat, loudness, and instrument outputs as typed signals with confidence handling.",
            "Keep long-running audio work out of interactive UI paths unless it is precomputed or streamed.",
        ],
    },
    {
        "slug": "apple-ai-media-vision",
        "display": "Apple AI Media Vision",
        "short": "Build media, image, and vision AI workflows",
        "description": "Apple AI media and vision workflows for Vision image understanding, Image Playground, image inputs, tap-to-segment, and media features that do not fit only Visual Intelligence.",
        "color": "#0891B2",
        "focus": [
            "Choose Vision, Visual Intelligence, Image Playground, or media-specific APIs by user task and output type.",
            "Keep image inputs, generated images, and segmentation outputs separated by privacy and review needs.",
            "Avoid using system media APIs as generic remote generation services.",
        ],
    },
    {
        "slug": "image-playground",
        "display": "Image Playground",
        "short": "Build user-mediated Image Playground flows",
        "description": "Image Playground workflows for user-mediated image creation, concepts, source-image consent, SwiftUI sheets, view controllers, generated media provenance, availability, and export review.",
        "color": "#DB2777",
        "focus": [
            "Keep image creation explicit, user-mediated, and reviewable before generated media leaves the app.",
            "Track source concepts, source-image consent, generation state, and exported output as separate provenance fields.",
            "Verify platform availability and cancellation or unavailable-device behavior before committing UI contracts.",
        ],
    },
    {
        "slug": "core-spotlight-llm-search",
        "display": "Core Spotlight LLM Search",
        "short": "Ground Foundation Models with Core Spotlight",
        "description": "Core Spotlight LLM search workflows for making indexed app content available to Foundation Models and designing search tools for grounded answers.",
        "color": "#0369A1",
        "focus": [
            "Index content with stable identifiers, useful attributes, and privacy-aware domain boundaries.",
            "Use Core Spotlight search tools to ground Foundation Models responses in app-owned content.",
            "Validate freshness, ranking, and result explanations before exposing search-backed answers.",
        ],
    },
    {
        "slug": "apple-ai-safety-security",
        "display": "Apple AI Safety Security",
        "short": "Review prompt, tool, privacy, and side-effect risks",
        "description": "Apple AI safety and security workflows for prompt and tool risks, confirmations, side effects, privacy boundaries, Private Cloud Compute, on-device decisions, and provider choices.",
        "color": "#991B1B",
        "focus": [
            "Identify assets, prompt inputs, tool authority, side effects, and data boundaries before implementation.",
            "Require confirmations for irreversible actions and high-risk tool calls.",
            "Document on-device, Private Cloud Compute, and custom-provider tradeoffs as security decisions.",
        ],
    },
    {
        "slug": "apple-ai-performance-debugging",
        "display": "Apple AI Performance Debugging",
        "short": "Profile and debug Apple AI runtime behavior",
        "description": "Apple AI performance debugging workflows for Instruments, Foundation Models profiling, Core AI debugging, memory, latency, model size, and deployment guidance.",
        "color": "#5B21B6",
        "focus": [
            "Measure launch, prompt, tool, model load, and generation latency before optimizing.",
            "Use Instruments and framework-specific diagnostics to separate CPU, GPU, Neural Engine, memory, and I/O causes.",
            "Keep model size, cache, and compile decisions tied to user-visible latency budgets.",
        ],
    },
    {
        "slug": "apple-doc-refresh",
        "display": "Apple Doc Refresh",
        "short": "Refresh public-safe Apple doc indexes",
        "description": "Apple doc refresh workflows for crawling, diffing, validating, and regenerating public-safe references as Apple Intelligence and ML documentation changes.",
        "color": "#334155",
        "focus": [
            "Run discover, crawl, normalize, generate, and validate as separate reviewable stages.",
            "Commit only source manifests, normalized indexes, hashes, summaries, and reports.",
            "Review freshness diffs for new topics, removed topics, changed hashes, and unassigned candidates.",
        ],
    },
]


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


def load_playbooks() -> dict[str, dict[str, Any]]:
    playbooks: dict[str, dict[str, Any]] = {}
    for skill in SKILLS:
        slug = skill["slug"]
        path = PLAYBOOKS_DIR / f"{slug}.json"
        if path.exists():
            playbooks[slug] = read_json(path)
        else:
            playbooks[slug] = fallback_playbook(skill)
    return playbooks


def fallback_playbook(skill: dict[str, Any]) -> dict[str, Any]:
    focus = list(skill["focus"])
    return {
        "slug": skill["slug"],
        "use_when": [
            f"Use when a request needs {skill['display']} implementation or review guidance tied to current Apple source metadata.",
            f"Use when selecting architecture, testing, or rollout boundaries for {skill['display']} work.",
            f"Use when generated source references for {skill['display']} must be refreshed before a production decision.",
        ],
        "required_source_reading": [
            "Generated topic rows for source URLs, semantic hashes, and availability notes.",
            "Assigned WWDC corpus notes for implementation context and adjacent framework cues.",
            "Live Apple documentation or project source when beta API names may have changed.",
        ],
        "workflow": [
            "State the user-visible capability and platform target before choosing APIs.",
            "Read generated source topics and confirm availability, framework names, and constraints.",
            "Choose the narrowest implementation pattern that satisfies the requested workflow.",
            "Add tests, validation, or profiling around the behavior most likely to regress.",
            "Document privacy, safety, performance, and source freshness assumptions before handoff.",
        ],
        "implementation_patterns": [{"title": f"Pattern {index + 1}", "guidance": item} for index, item in enumerate(focus)],
        "verification": [
            "Run relevant unit or integration tests for framework boundary behavior.",
            "Verify generated references still cite source URLs and semantic hashes.",
            "Check platform and OS availability against live documentation when APIs are beta.",
            "Review public-repo-safety before committing examples or generated artifacts.",
        ],
        "anti_patterns": [
            "Do not copy Apple prose, WWDC transcript text, Apple images, or large sample-code blocks.",
            "Do not assume source metadata is current when generated freshness reports show drift.",
            "Do not mix app side effects with model or intent planning without confirmation gates.",
            "Do not collapse privacy, performance, and testing decisions into a single generic note.",
        ],
    }


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return re.sub(r"-+", "-", slug) or "untitled"


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def cache_name(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    suffix = ".html" if not url.endswith(".json") else ".json"
    return f"{slugify(parsed.netloc + parsed.path)[:120]}-{sha256_text(url)[:12]}{suffix}"


def fetch_url(url: str, timeout: int = 25) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "apple-intelligence-ml-codex-plugin/0.1"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def cached_fetch(url: str) -> tuple[Path | None, str | None]:
    RAW_CACHE.mkdir(parents=True, exist_ok=True)
    path = RAW_CACHE / cache_name(url)
    if path.exists() and not FORCE_REFRESH:
        return path, None
    if OFFLINE:
        return None, f"offline cache miss for {url}"
    try:
        path.write_bytes(fetch_url(url))
        return path, None
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return None, str(exc)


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
    if SOURCE_ROOT_FILTER:
        needle = SOURCE_ROOT_FILTER.rstrip("/").lower()
        roots = [
            seed for seed in roots
            if seed.get("url", "").rstrip("/").lower() == needle
            or seed.get("title", "").lower() == SOURCE_ROOT_FILTER.lower()
        ]
    if SKILL_FILTER:
        roots = [seed for seed in roots if SKILL_FILTER in seed.get("skills", [])]
    return roots


def active_seeds_document(seeds: dict[str, Any]) -> dict[str, Any]:
    filtered = dict(seeds)
    filtered["roots"] = active_seeds(seeds)
    return filtered


def skill_record(slug: str) -> dict[str, Any]:
    return next(skill for skill in SKILLS if skill["slug"] == slug)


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
        abstract = fragment_text(source_bits.get("abstract"))
        if abstract:
            cues.append(abstract)
        metadata = source_bits.get("metadata")
        if isinstance(metadata, dict):
            role = metadata.get("role")
            if role:
                cues.append(f"metadata role {role}")
        fragments = fragment_text(source_bits.get("fragments"))
        if fragments:
            cues.append(f"declaration fragment {fragments}")
        section_titles = [
            str(section.get("title"))
            for section in source_bits.get("topicSections", []) or []
            if isinstance(section, dict) and section.get("title")
        ]
        if section_titles:
            cues.append("topic sections " + ", ".join(section_titles[:4]))
    if tags:
        cues.append("source tags " + ", ".join(tags[:4]))

    deduped: list[str] = []
    for cue in cues:
        cleaned = compact_text(cue)[:180].rstrip()
        if cleaned and cleaned not in deduped:
            deduped.append(cleaned)
    return deduped


def make_summary(title: str, kind: str, skill: str, tags: list[str], source_bits: Any) -> str:
    display = skill_record(skill)["display"]
    brief_title = title if len(title) <= 56 else title[:53].rstrip() + "..."
    tag_text = ", ".join(tags[:2]) if tags else "source metadata"
    summary = f"{brief_title}: {kind or 'documentation'} metadata for {display}; tags {tag_text}."
    return compact_text(summary)[:520]


def signature_from_reference(ref: dict[str, Any]) -> str | None:
    fragments = ref.get("fragments")
    if not isinstance(fragments, list):
        return None
    text = "".join(str(part.get("text", "")) for part in fragments if isinstance(part, dict)).strip()
    text = re.sub(r"\s+", " ", text)
    if 4 <= len(text) <= 180 and any(token in text for token in ("(", "func", "class", "struct", "protocol", "var", "let")):
        return text
    return None


def public_source_fingerprint(source_bits: Any) -> Any:
    if not isinstance(source_bits, dict):
        return type(source_bits).__name__
    keys = [
        "abstract",
        "fragments",
        "identifier",
        "kind",
        "metadata",
        "platforms",
        "role",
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
            "relationships": relationships_for(source_bits),
        },
        sort_keys=True,
        ensure_ascii=True,
    )
    return {
        "schema_version": 1,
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
        "api_signatures": [],
        "symbols": [],
        "summary": summary,
        "implementation_guidance": guidance_for(title, skill, tags, source_bits),
        "pitfalls": pitfalls_for(title, source_bits),
        "examples": examples_for(title, canonical_source, tags),
        "relationships": relationships_for(source_bits),
        "semantic_hash": sha256_text(hash_input),
        "content_hash": sha256_text(content_input),
        "extraction_status": "parsed",
    }


def availability_details(source_bits: Any) -> dict[str, Any]:
    details: dict[str, Any] = {
        "availability": "Availability absent in metadata.",
        "availability_status": "not-published-in-source",
        "platforms": [],
        "introduced": {},
        "deprecated": {},
        "beta": False,
        "source_limitations": ["availability absent"],
    }
    if not isinstance(source_bits, dict):
        return details
    platforms = source_bits.get("platforms") or source_bits.get("metadata", {}).get("platforms")
    if not isinstance(platforms, list) or not platforms:
        return details

    names: list[str] = []
    introduced: dict[str, str] = {}
    deprecated: dict[str, str] = {}
    beta = False
    for item in platforms:
        if not isinstance(item, dict):
            continue
        name = str(item.get("name") or item.get("platform") or "").strip()
        if not name:
            continue
        names.append(name)
        introduced_at = item.get("introducedAt") or item.get("introduced")
        deprecated_at = item.get("deprecatedAt") or item.get("deprecated")
        if introduced_at:
            introduced[name] = str(introduced_at)
        if deprecated_at:
            deprecated[name] = str(deprecated_at)
        beta = beta or bool(item.get("beta"))
    if not names:
        return details
    status = "deprecated" if deprecated else "beta-mentioned" if beta else "metadata-present"
    return {
        "availability": "Platform metadata: " + ", ".join(names[:6]) + ".",
        "availability_status": status,
        "platforms": sorted(set(names)),
        "introduced": introduced,
        "deprecated": deprecated,
        "beta": beta,
        "source_limitations": [],
    }


def availability_note(source_bits: Any) -> str:
    return str(availability_details(source_bits)["availability"])


def source_metadata_for(source_bits: Any, source_url: str, kind: str) -> dict[str, Any]:
    return {"family": source_family_for_url(source_url)}


def relationships_for(source_bits: Any) -> dict[str, list[str]]:
    if not isinstance(source_bits, dict):
        return {}
    titles = [
        str(section.get("title")).strip()
        for section in (source_bits.get("topicSections", []) or [])[:8]
        if isinstance(section, dict) and section.get("title")
    ]
    return {"topic_sections": titles} if titles else {}


def guidance_for(title: str, skill: str, tags: list[str], source_bits: Any) -> list[str]:
    cue = (", ".join(tags[:2]) if tags else "captured metadata")[:64].rstrip()
    return [f"Use for {cue}."]


def pitfalls_for(title: str, source_bits: Any) -> list[str]:
    details = availability_details(source_bits)
    if details["availability_status"] == "not-published-in-source":
        return ["Do not infer missing availability."]
    return ["Stay within captured platforms."]


def examples_for(title: str, source_url: str, tags: list[str]) -> list[dict[str, str]]:
    if "python-apple-fm-sdk" in source_url:
        lower = title.lower()
        if "stream" in lower:
            summary = "Collect async chunks from session.stream_response(prompt), then reconcile timeout, cancellation, and final output."
        elif "guided" in lower or "generable" in lower:
            summary = "Use @fm.generable, fm.guide constraints, and session.respond(prompt, generating=Type) or json_schema."
        elif "evaluation" in lower:
            summary = "Load JSON fixtures with id, prompt, optional schema, and expected_contains; write per-case success or error."
        elif "session" in lower or "basic" in lower or "getting" in lower:
            summary = "Import apple_fm_sdk as fm, check SystemLanguageModel().is_available(), then create LanguageModelSession()."
        else:
            summary = "Use this SDK page as provenance for Python script setup, sessions, streaming, schemas, or evaluation."
        return [{"title": f"{title} workflow cue", "summary": summary, "source_url": source_url}]
    return []


def discover() -> dict[str, Any]:
    seeds = active_seeds_document(read_json(SEEDS_PATH))
    discovered: dict[str, Any] = {"generated_at": now_iso(), "roots": [], "errors": []}

    for seed in seeds["roots"]:
        root_entry = {"seed": seed, "crawl_urls": [seed["endpoint"]], "topic_urls": []}
        path, error = cached_fetch(seed["endpoint"])
        if error:
            discovered["errors"].append({"url": seed["endpoint"], "error": error})
            discovered["roots"].append(root_entry)
            continue
        if not path or not path.suffix == ".json":
            discovered["roots"].append(root_entry)
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            discovered["errors"].append({"url": seed["endpoint"], "error": str(exc)})
            discovered["roots"].append(root_entry)
            continue
        refs = data.get("references", {})
        if isinstance(refs, dict):
            for ref in refs.values():
                if not isinstance(ref, dict):
                    continue
                ref_url = absolute_doc_url(str(ref.get("url", "")))
                if not ref_url:
                    continue
                if should_include_ref_url(ref_url, seed):
                    endpoint = endpoint_for_doc_url(ref_url)
                    if endpoint and endpoint not in root_entry["crawl_urls"]:
                        root_entry["crawl_urls"].append(endpoint)
                    root_entry["topic_urls"].append(ref_url)
        discovered["roots"].append(root_entry)

    write_json(DISCOVERED_PATH, discovered)
    return discovered


def crawl() -> dict[str, Any]:
    discovered = read_json(DISCOVERED_PATH) if DISCOVERED_PATH.exists() else discover()
    fetched: list[dict[str, str]] = []
    errors: list[dict[str, str]] = []
    crawl_url_count = 0
    for root in discovered["roots"]:
        for url in root["crawl_urls"]:
            crawl_url_count += 1
            path, error = cached_fetch(url)
            if path:
                fetched.append({"url": url, "cache_path": str(path.relative_to(REPO_ROOT))})
            if error:
                errors.append({"url": url, "error": error})
    return {
        "generated_at": now_iso(),
        "crawl_url_count": crawl_url_count,
        "fetched": fetched,
        "errors": errors,
        "skipped_count": 0,
    }


def normalize() -> list[dict[str, Any]]:
    seeds = active_seeds_document(read_json(SEEDS_PATH))
    discovered = read_json(DISCOVERED_PATH) if DISCOVERED_PATH.exists() else {"roots": []}
    crawl_urls_by_seed = {
        root.get("seed", {}).get("url"): list(root.get("crawl_urls", []))
        for root in discovered.get("roots", [])
        if isinstance(root, dict)
    }
    rows: list[dict[str, Any]] = []
    for seed in seeds["roots"]:
        seed_rows: list[dict[str, Any]] = []
        for endpoint in crawl_urls_by_seed.get(seed["url"], [seed["endpoint"]]):
            cache_path = RAW_CACHE / cache_name(str(endpoint))
            if cache_path.exists() and cache_path.suffix == ".json":
                seed_rows.extend(parse_docc_cache(cache_path, seed, str(endpoint)))
        if seed_rows:
            rows.extend(seed_rows)
        else:
            rows.append(topic_row(seed["url"], seed["title"], "root", primary_skill(seed), seed.get("skills", []), seed.get("tags", []), seed, seed["url"]))

    rows.extend(python_sdk_rows(seeds))
    rows.extend(wwdc_topic_rows(load_or_build_wwdc_sources()))
    return dedupe_rows(rows)


def python_sdk_rows(seeds: dict[str, Any]) -> list[dict[str, Any]]:
    candidates = [root for root in seeds["roots"] if "python-apple-fm-sdk" in root["skills"]]
    if not candidates:
        return []
    seed = candidates[0]
    root_path = RAW_CACHE / cache_name(seed["endpoint"])
    rows = [topic_row(seed["url"], seed["title"], "sphinx-root", "python-apple-fm-sdk", seed["skills"], seed["tags"], seed, seed["url"])]
    if not root_path.exists():
        return rows
    try:
        parser = LinkParser()
        parser.feed(root_path.read_text(encoding="utf-8", errors="ignore"))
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
        rows.append(topic_row(url, title, "sphinx-page", "python-apple-fm-sdk", seed["skills"], seed["tags"], {"url": url}, seed["url"]))
    return rows[:24]


def dedupe_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    global LAST_DEDUPE_SUPPRESSED
    LAST_DEDUPE_SUPPRESSED = []
    seen: dict[str, int] = {}
    seen_url: dict[str, dict[str, Any]] = {}
    output: list[dict[str, Any]] = []
    for row in rows:
        url = row["source_url"]
        if url in seen_url:
            existing = seen_url[url]
            merged_secondaries = (
                set(existing.get("secondary_skills", []))
                | {row["primary_skill"]}
                | set(row.get("secondary_skills", []))
            ) - {existing["primary_skill"]}
            existing["secondary_skills"] = sorted(merged_secondaries)
            existing["tags"] = sorted(set(existing.get("tags", [])) | set(row.get("tags", [])))
            existing["api_signatures"] = sorted(set(existing.get("api_signatures", [])) | set(row.get("api_signatures", [])))
            existing["symbols"] = sorted(set(existing.get("symbols", [])) | set(row.get("symbols", [])))[:16]
            merged_crawl_endpoints = set(existing.get("crawl_endpoints", [])) | set(row.get("crawl_endpoints", []))
            if merged_crawl_endpoints:
                existing["crawl_endpoints"] = sorted(merged_crawl_endpoints)[:16]
            LAST_DEDUPE_SUPPRESSED.append({"source_url": url, "kept_skill": existing["primary_skill"], "suppressed_skill": row["primary_skill"]})
            continue
        base = row["canonical_id"]
        if base in seen:
            seen[base] += 1
            row["canonical_id"] = f"{base}-{seen[base]}"
        else:
            seen[base] = 0
        seen_url[url] = row
        output.append(row)
    return output


def classify_session(title: str) -> tuple[str, list[str]]:
    lower = title.lower()
    if "appintentstesting" in lower or "validate your app intents" in lower:
        return "app-intents-testing", ["app-intents", "testing"]
    if "app intents" in lower or "siri" in lower or "shortcuts" in lower or "app schemas" in lower:
        return "app-intents-apple-intelligence", ["app-intents", "siri", "shortcuts"]
    if "evaluation" in lower or "hill-climbing" in lower:
        return "evaluations", ["evaluations", "metrics"]
    if "visual intelligence" in lower:
        return "visual-intelligence", ["visual-intelligence", "semantic-content"]
    if "image" in lower or "vision" in lower or "media" in lower:
        return "apple-ai-media-vision", ["vision", "media"]
    if "music" in lower:
        return "music-understanding", ["audio", "music"]
    if "spotlight" in lower:
        return "core-spotlight-llm-search", ["core-spotlight", "search"]
    if "secure" in lower or "risks" in lower or "private cloud" in lower:
        return "apple-ai-safety-security", ["safety", "privacy"]
    if "debug" in lower or "profile" in lower or "instruments" in lower:
        return "apple-ai-performance-debugging", ["performance", "debugging"]
    if "core ai" in lower:
        return "core-ai", ["core-ai", "runtime"]
    if "core ml" in lower:
        return "core-ml", ["core-ml", "deployment"]
    if "fm cli" in lower or "python sdk" in lower:
        return "python-apple-fm-sdk", ["python", "fm-cli"]
    return "foundation-models", ["foundation-models", "apple-intelligence"]


def load_or_build_wwdc_sources() -> dict[str, Any]:
    path = REPO_ROOT / "sources" / "wwdc-sources.json"
    if path.exists():
        return read_json(path)
    return build_wwdc_sources()


def build_wwdc_sources() -> dict[str, Any]:
    if not WWDC_PATH.exists():
        data = {
            "schema_version": 1,
            "corpus_path": WWDC_PATH.name,
            "source_path_env": WWDC_ENV,
            "file_count": 0,
            "files": [],
            "sessions": [],
            "warnings": [f"WWDC corpus path missing; set {WWDC_ENV} to rebuild from a different local path."],
        }
        write_json(REPO_ROOT / "sources" / "wwdc-sources.json", data)
        return data

    indexed_files = index_wwdc_files()
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for file_record in indexed_files:
        grouped[file_record["session_title"]].append(file_record)

    sessions: list[dict[str, Any]] = []
    for title in sorted(grouped, key=str.lower):
        files = grouped[title]
        normalized_title = normalize_wwdc_filename(title)
        owner, tags = classify_session(title)
        source_paths = [WWDC_PATH / item["relative_path"] for item in files]
        resource_urls = read_resource_urls_from_files(source_paths)
        example_language = classify_examples([item["normalized_name"] for item in files])
        content_cues = content_cues_from_text(read_public_safe_session_text(source_paths), [title, *tags])
        takeaways = takeaways_from_cues(normalized_title, tags, content_cues, resource_urls, example_language)
        sessions.append(
            {
                "title": normalized_title,
                "original_title": title,
                "path": files[0]["session_path"],
                "owning_skill": owner,
                "secondary_skills": secondary_skills_for(owner, tags),
                "tags": tags,
                "resource_urls": resource_urls,
                "transcript_summary": session_summary_from_cues(normalized_title, content_cues, takeaways),
                "content_cues": content_cues,
                "takeaways": takeaways,
                "example_language": example_language,
                "example_files": [
                    item["path"]
                    for item in files
                    if item["kind"] in {"code", "sample-code"}
                ],
                "file_count": len(files),
            }
        )
    data = {
        "schema_version": 1,
        "corpus_path": WWDC_PATH.name,
        "source_path_env": WWDC_ENV,
        "file_count": len(indexed_files),
        "files": indexed_files,
        "sessions": sessions,
    }
    write_json(REPO_ROOT / "sources" / "wwdc-sources.json", data)
    return data


def index_wwdc_files() -> list[dict[str, Any]]:
    files: list[dict[str, Any]] = []
    for path in sorted(WWDC_PATH.rglob("*"), key=lambda item: str(item).lower()):
        if not path.is_file():
            continue
        rel = path.relative_to(WWDC_PATH)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if path.parent == WWDC_PATH:
            session_title = path.stem if path.suffix.lower() == ".md" else path.name
            session_path = str(rel)
        else:
            session_title = path.parent.name
            session_path = str(path.parent.relative_to(WWDC_PATH))
        files.append(
            {
                "path": str(rel),
                "relative_path": str(rel),
                "session_title": session_title,
                "session_path": session_path,
                "original_name": path.name,
                "normalized_name": normalize_wwdc_filename(path.name),
                "kind": classify_wwdc_file(path.name),
                "language": language_for_file(path.name),
            }
        )
    return files


def normalize_wwdc_filename(value: str) -> str:
    replacements = {
        "Exmaples": "Examples",
        "exmaples": "examples",
        "availabe": "available",
        "Availabe": "Available",
    }
    normalized = value
    for wrong, right in replacements.items():
        normalized = normalized.replace(wrong, right)
    return normalized


def classify_wwdc_file(name: str) -> str:
    lower = normalize_wwdc_filename(name).lower()
    if lower.startswith("resources") or lower.endswith("resources.md"):
        return "resources"
    if lower.endswith((".swift", ".py")) and "sample" in lower:
        return "sample-code"
    if lower.endswith((".swift", ".py")) and "code" in lower:
        return "code"
    if lower.endswith(".md"):
        return "transcript-summary"
    return "support"


def language_for_file(name: str) -> str:
    suffix = Path(name).suffix.lower()
    if suffix == ".swift":
        return "swift"
    if suffix == ".py":
        return "python"
    if suffix == ".md":
        return "markdown"
    return "other"


def read_resource_urls(folder: Path, markdown_file: Path | None = None) -> list[str]:
    candidates: list[Path] = []
    if markdown_file:
        candidates.append(markdown_file)
    candidates.extend(path for path in folder.glob("*esources.md") if path.is_file())
    urls: list[str] = []
    for path in candidates:
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        urls.extend(re.findall(r"https?://[^\s)>\"]+", text))
    deduped: list[str] = []
    for url in urls:
        cleaned = url.rstrip(".,")
        if cleaned not in deduped:
            deduped.append(cleaned)
    return deduped[:8]


def read_resource_urls_from_files(paths: list[Path]) -> list[str]:
    urls: list[str] = []
    for path in paths:
        if path.suffix.lower() != ".md":
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        urls.extend(re.findall(r"https?://[^\s)>\"]+", text))
    deduped: list[str] = []
    for url in urls:
        cleaned = url.rstrip(".,")
        if cleaned not in deduped:
            deduped.append(cleaned)
    return deduped[:8]


WWDC_STOPWORDS = {
    "about",
    "after",
    "again",
    "also",
    "and",
    "are",
    "because",
    "but",
    "can",
    "for",
    "from",
    "have",
    "into",
    "like",
    "not",
    "our",
    "that",
    "the",
    "their",
    "this",
    "use",
    "using",
    "with",
    "you",
    "your",
}


def read_public_safe_session_text(paths: list[Path]) -> str:
    chunks: list[str] = []
    for path in paths:
        if path.suffix.lower() not in {".md", ".swift", ".py"}:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        chunks.append(text[:12_000])
    return "\n".join(chunks)


def content_cues_from_text(text: str, fallback_terms: list[str]) -> list[str]:
    cues: list[str] = []
    seen: set[str] = set()
    for chunk in re.split(r"[,.;:()\n]+", text.lower()):
        words = [
            word
            for word in re.findall(r"[a-z][a-z0-9-]*", chunk)
            if len(word) > 2 and word not in WWDC_STOPWORDS
        ]
        if len(words) >= 3:
            phrase = " ".join(words[:4])
        elif len(words) >= 2:
            phrase = " ".join(words)
        else:
            continue
        phrase = phrase[:80]
        if phrase not in seen:
            seen.add(phrase)
            cues.append(phrase)
        if len(cues) >= 8:
            break
    for term in fallback_terms:
        cleaned = slugify(term).replace("-", " ")
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            cues.append(cleaned[:80])
        if len(cues) >= 3:
            break
    while len(cues) < 3:
        cues.append(f"session cue {len(cues) + 1}")
    return cues[:8]


def takeaways_from_cues(title: str, tags: list[str], cues: list[str], resource_urls: list[str], example_language: str) -> list[str]:
    compact_title = title if len(title) <= 56 else title[:53].rstrip() + "..."
    primary = ", ".join(cues[:2])
    tag_text = ", ".join(tags[:2]) if tags else "Apple AI"
    resource_note = "linked resources" if resource_urls else "the indexed local source files"
    examples_note = f"{example_language} examples" if example_language != "none" else "available session notes"
    return [
        f"Use {compact_title} to plan {tag_text} work around {primary}.",
        f"Ground implementation notes in {resource_note} and {examples_note}, keeping guidance concise and original.",
    ]


def session_summary_from_cues(title: str, cues: list[str], takeaways: list[str]) -> str:
    cue_text = "; ".join(cues[:5])
    return compact_text(f"Content-derived cues for {title}: {cue_text}. {takeaways[0]}")


def classify_examples(files: list[str]) -> str:
    lower = " ".join(files).lower()
    languages = []
    if ".swift" in lower:
        languages.append("swift")
    if ".py" in lower or "python" in lower:
        languages.append("python")
    return "+".join(languages) if languages else "none"


def secondary_skills_for(owner: str, tags: list[str]) -> list[str]:
    secondaries: list[str] = []
    if owner != "apple-ai-safety-security" and any(tag in tags for tag in ["safety", "privacy"]):
        secondaries.append("apple-ai-safety-security")
    if owner != "apple-ai-performance-debugging" and any(tag in tags for tag in ["performance", "debugging"]):
        secondaries.append("apple-ai-performance-debugging")
    if owner != "foundation-models" and any(tag in tags for tag in ["foundation-models", "apple-intelligence"]):
        secondaries.append("foundation-models")
    return secondaries


def wwdc_topic_rows(wwdc: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for session in wwdc.get("sessions", []):
        urls = [url for url in session.get("resource_urls", []) if url.startswith("https://developer.apple.com/")]
        if not urls:
            continue
        row = topic_row(
            urls[0],
            session["title"],
            "wwdc-session",
            session["owning_skill"],
            [session["owning_skill"], *session.get("secondary_skills", [])],
            session.get("tags", []),
            session,
            "https://developer.apple.com/videos/",
        )
        row["summary"] = session["transcript_summary"][:520]
        rows.append(row)
    return rows


def write_topic_index(rows: list[dict[str, Any]]) -> None:
    path = REPO_ROOT / "generated" / "apple-ai-ml-topic-index.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=True, separators=(",", ":")) + "\n")


def committable_files() -> list[str]:
    output = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=REPO_ROOT,
        text=True,
    )
    return [line for line in output.splitlines() if line.strip()]


def public_safety_audit() -> dict[str, Any]:
    findings: list[dict[str, str]] = []
    raw_apple_docs = False
    raw_wwdc = False
    apple_images = False
    large_samples = False
    secrets = False
    forbidden_prefixes = (".cache/apple-docs/raw/", ".cache/apple-docs/docc/", ".cache/wwdc/raw/", "raw/")
    secret_patterns = [
        re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
        re.compile(r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"][^'\"]{16,}['\"]"),
    ]

    files = committable_files()
    for rel in files:
        path = REPO_ROOT / rel
        if any(rel == prefix.rstrip("/") or rel.startswith(prefix) for prefix in forbidden_prefixes):
            raw_apple_docs = True
            findings.append({"path": rel, "issue": "forbidden raw source path"})
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp"} and re.search(r"(?i)(apple-logo|sf-symbol|wwdc|screenshot)", rel):
            apple_images = True
            findings.append({"path": rel, "issue": "suspicious Apple asset name"})
        if not path.is_file() or path.stat().st_size > 2_000_000:
            if path.is_file() and path.stat().st_size > 2_000_000:
                large_samples = True
                findings.append({"path": rel, "issue": "file exceeds public-size guardrail"})
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if rel.endswith(".json") and '"schemaVersion"' in text and '"metadata"' in text and '"sections"' in text:
            raw_apple_docs = True
            findings.append({"path": rel, "issue": "raw DocC-like JSON committed"})
        if "WWDC" in rel and ("transcript" in rel.lower() or text.count("\n") > 800):
            raw_wwdc = True
            findings.append({"path": rel, "issue": "raw WWDC transcript-like file"})
        if path.suffix.lower() == ".md" and (text.count("```swift") + text.count("```python") > 12 or len(re.findall(r"(?m)^ {4,}\S", text)) > 120):
            large_samples = True
            findings.append({"path": rel, "issue": "large copied sample/code-block risk"})
        if any(pattern.search(text) for pattern in secret_patterns):
            secrets = True
            findings.append({"path": rel, "issue": "secret-like pattern"})

    return {
        "generated_at": now_iso(),
        "status": "pass" if not findings else "fail",
        "raw_apple_docs_committed": raw_apple_docs,
        "raw_wwdc_transcripts_committed": raw_wwdc,
        "apple_images_committed": apple_images,
        "large_copied_sample_blocks": large_samples,
        "secret_patterns_found": secrets,
        "scanned_file_count": len(files),
        "forbidden_findings": findings,
        "method": "Scans committable files for forbidden raw paths, raw DocC-like JSON, raw WWDC transcript-like files, suspicious Apple asset names, large copied code blocks, oversized files, and secret-like patterns.",
    }


def generate_reports(rows: list[dict[str, Any]], crawl_result: dict[str, Any]) -> None:
    seeds = active_seeds_document(read_json(SEEDS_PATH))
    wwdc = load_or_build_wwdc_sources()
    skill_counts: dict[str, int] = defaultdict(int)
    for row in rows:
        skill_counts[row["primary_skill"]] += 1
        for secondary in row.get("secondary_skills", []):
            skill_counts[secondary] += 1
    duplicate_ids = sorted(find_duplicates(row["canonical_id"] for row in rows))
    write_json(
        REPO_ROOT / "generated" / "apple-doc-crawl-manifest.json",
        {
            "generated_at": now_iso(),
            "status": "generated" if not crawl_result.get("errors") else "partial",
            "seed_count": len(seeds["roots"]),
            "crawl_url_count": int(crawl_result.get("crawl_url_count", len(crawl_result.get("fetched", [])) + len(crawl_result.get("errors", [])))),
            "fetched_count": len(crawl_result.get("fetched", [])),
            "skipped_count": int(crawl_result.get("skipped_count", 0)),
            "error_count": len(crawl_result.get("errors", [])),
            "raw_cache_committed": False,
            "raw_cache_path": ".cache/apple-docs/raw",
            "errors": crawl_result.get("errors", [])[:20],
        },
    )
    write_json(
        REPO_ROOT / "generated" / "dedupe-report.json",
        {
            "generated_at": now_iso(),
            "topic_count": len(rows),
            "duplicate_canonical_ids": duplicate_ids,
            "suppressed_duplicate_source_urls": LAST_DEDUPE_SUPPRESSED,
        },
    )
    write_json(REPO_ROOT / "generated" / "summary-copyright-audit.json", public_safety_audit())
    coverage_lines = [
        "# Coverage Report",
        "",
        f"Generated: {now_iso()}",
        "",
        "## Topic Counts By Skill",
        "",
    ]
    for skill in SKILLS:
        coverage_lines.append(f"- `{skill['slug']}`: {skill_counts.get(skill['slug'], 0)} topics")
    coverage_lines.extend(
        [
            "",
            "## Source Roots",
            "",
            *[f"- {root['title']}: {root['url']} -> {', '.join(root['skills'])}" for root in seeds["roots"]],
            "",
            "All in-scope seed roots are assigned to at least one skill. New adjacent candidates should be added to `sources/apple-doc-seeds.json` before refresh.",
        ]
    )
    write_text(REPO_ROOT / "generated" / "coverage-report.md", "\n".join(coverage_lines))
    freshness_lines = [
        "# Freshness Diff",
        "",
        f"Generated: {now_iso()}",
        "",
        "- Baseline: current generated artifact set in this repository.",
        "- Current crawl errors: " + str(len(crawl_result.get("errors", []))),
        "- Changed semantic hashes: review with version control diff after rerunning the pipeline.",
        "- New or removed topic candidates: review `generated/apple-ai-ml-topic-index.jsonl` diff.",
    ]
    write_text(REPO_ROOT / "generated" / "freshness-diff.md", "\n".join(freshness_lines))
    write_fact_surfaces(rows, crawl_result, seeds, wwdc)


def write_fact_surfaces(rows: list[dict[str, Any]], crawl_result: dict[str, Any], seeds: dict[str, Any], wwdc: dict[str, Any]) -> None:
    discovered = read_json(DISCOVERED_PATH) if DISCOVERED_PATH.exists() else {"roots": [], "errors": []}
    write_source_graph(discovered, crawl_result, seeds)
    write_availability_surface(rows)
    write_wwdc_extraction_index(wwdc)
    coverage = extraction_coverage(rows, crawl_result, seeds, discovered)
    write_json(REPO_ROOT / "generated" / "extraction-coverage.json", coverage)
    write_source_quality_report(rows, crawl_result, coverage)


def write_source_graph(discovered: dict[str, Any], crawl_result: dict[str, Any], seeds: dict[str, Any]) -> None:
    fetched_urls = {item.get("url") for item in crawl_result.get("fetched", []) if isinstance(item, dict)}
    error_urls = {item.get("url") for item in crawl_result.get("errors", []) if isinstance(item, dict)}
    roots: list[dict[str, Any]] = []
    for root in discovered.get("roots", []):
        seed = root.get("seed", {})
        crawl_urls = list(root.get("crawl_urls", []))
        root_errors = [error for error in crawl_result.get("errors", []) if error.get("url") in crawl_urls]
        roots.append(
            {
                "title": seed.get("title"),
                "source_root": seed.get("url"),
                "endpoint": seed.get("endpoint"),
                "skills": seed.get("skills", []),
                "tags": seed.get("tags", []),
                "crawl_urls": crawl_urls,
                "topic_url_count": len(root.get("topic_urls", [])),
                "fetched_count": sum(1 for url in crawl_urls if url in fetched_urls),
                "error_count": len(root_errors),
                "status": "error" if root_errors else "fetched",
            }
        )
    if not roots:
        roots = [
            {
                "title": seed.get("title"),
                "source_root": seed.get("url"),
                "endpoint": seed.get("endpoint"),
                "skills": seed.get("skills", []),
                "tags": seed.get("tags", []),
                "crawl_urls": [seed.get("endpoint")],
                "topic_url_count": 0,
                "fetched_count": 1 if seed.get("endpoint") in fetched_urls else 0,
                "error_count": 1 if seed.get("endpoint") in error_urls else 0,
                "status": "error" if seed.get("endpoint") in error_urls else "seeded",
            }
            for seed in seeds.get("roots", [])
        ]
    status_counts = Counter(root["status"] for root in roots)
    for status in ["fetched", "seeded", "error"]:
        status_counts.setdefault(status, 0)
    write_json(
        REPO_ROOT / "generated" / "source-graph.json",
        {
            "generated_at": now_iso(),
            "status": "generated" if not crawl_result.get("errors") else "partial",
            "root_count": len(roots),
            "crawl_url_count": int(crawl_result.get("crawl_url_count", 0)),
            "fetched_count": len(crawl_result.get("fetched", [])),
            "error_count": len(crawl_result.get("errors", [])),
            "status_counts": dict(status_counts),
            "roots": roots,
            "errors": [
                {"source_url": item.get("url", ""), "error": item.get("error", "")}
                for item in crawl_result.get("errors", [])[:50]
            ],
            "exclusions": [
                {
                    "path": ".cache/apple-docs/raw",
                    "reason": "raw downloaded source material is intentionally ignored and not public-repo-safe",
                }
            ],
            "raw_cache_committed": False,
        },
    )


def write_availability_surface(rows: list[dict[str, Any]]) -> None:
    path = REPO_ROOT / "generated" / "apple-ai-ml-availability.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(availability_surface_row(row), sort_keys=True, ensure_ascii=True, separators=(",", ":")) + "\n")


def availability_surface_row(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "canonical_id": row["canonical_id"],
        "title": row["title"],
        "source_url": row["source_url"],
        "source_family": row["source_family"],
        "primary_skill": row["primary_skill"],
        "secondary_skills": row.get("secondary_skills", []),
        "availability": row["availability"],
        "availability_status": row["availability_status"],
        "platforms": row.get("platforms", []),
        "introduced": row.get("introduced", {}),
        "deprecated": row.get("deprecated", {}),
        "beta": row.get("beta", False),
        "source_limitations": row.get("source_limitations", []),
        "semantic_hash": row["semantic_hash"],
        "content_hash": row["content_hash"],
        "public_safe": True,
    }


def write_wwdc_extraction_index(wwdc: dict[str, Any]) -> None:
    path = REPO_ROOT / "generated" / "wwdc-extraction-index.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for session in wwdc.get("sessions", []):
            handle.write(json.dumps(wwdc_extraction_row(session), sort_keys=True, ensure_ascii=True, separators=(",", ":")) + "\n")


def wwdc_extraction_digest_fields(source: dict[str, Any]) -> dict[str, Any]:
    return {
        "title": source.get("title"),
        "owning_skill": source.get("owning_skill"),
        "secondary_skills": source.get("secondary_skills", []),
        "tags": source.get("tags", []),
        "resource_urls": source.get("resource_urls", [])[:8],
        "content_cues": source.get("content_cues", [])[:8],
        "takeaways": source.get("takeaways", [])[:4],
        "example_language": source.get("example_language", "none"),
        "file_count": source.get("file_count", 0),
        "source_family": "wwdc",
    }


def wwdc_extraction_row(session: dict[str, Any]) -> dict[str, Any]:
    row = wwdc_extraction_digest_fields(session)
    row["digest_hash"] = sha256_text(json.dumps(row, sort_keys=True, ensure_ascii=True))
    row["public_safe"] = True
    return row


def extraction_coverage(
    rows: list[dict[str, Any]],
    crawl_result: dict[str, Any],
    seeds: dict[str, Any],
    discovered: dict[str, Any],
) -> dict[str, Any]:
    rows_by_root: dict[str, list[dict[str, Any]]] = defaultdict(list)
    seed_pairs = sorted(
        [(seed, source_root_key(seed["url"])) for seed in seeds.get("roots", [])],
        key=lambda pair: len(pair[1]),
        reverse=True,
    )
    for row in rows:
        row_key = source_root_key(row["source_url"])
        for seed, seed_key in seed_pairs:
            if row_key == seed_key or row_key.startswith(seed_key + "/"):
                rows_by_root[seed["url"]].append(row)
                break
    crawl_errors = {item.get("url"): item.get("error", "") for item in crawl_result.get("errors", []) if isinstance(item, dict)}
    discovered_by_root = {
        root.get("seed", {}).get("url"): root
        for root in discovered.get("roots", [])
        if isinstance(root, dict)
    }
    source_roots: list[dict[str, Any]] = []
    missing_roots: list[str] = []
    error_roots: list[dict[str, str]] = []
    partial_roots: list[dict[str, Any]] = []
    for seed in seeds.get("roots", []):
        seed_url = seed["url"]
        root = discovered_by_root.get(seed_url, {})
        crawl_urls = [str(url) for url in root.get("crawl_urls", [seed.get("endpoint")]) if url]
        crawl_url_set = set(crawl_urls)
        errors = [{"source_url": url, "error": crawl_errors[url]} for url in crawl_urls if url in crawl_errors]
        root_rows = rows_by_root.get(seed_url, [])
        parsed_topic_rows = len(root_rows)
        parsed_crawl_urls = set()
        for row in root_rows:
            parsed_crawl_urls.update(row_crawl_endpoints(row, crawl_url_set))
        if not parsed_crawl_urls and parsed_topic_rows > 0 and len(crawl_urls) == 1:
            parsed_crawl_urls.add(crawl_urls[0])
        parsed_count = len(parsed_crawl_urls)
        discovered_count = len(crawl_urls)
        if parsed_topic_rows == 0:
            missing_roots.append(seed_url)
        if errors:
            error_roots.extend(errors)
        if parsed_count < discovered_count:
            missing_crawl_urls = sorted(crawl_url_set - parsed_crawl_urls)
            partial_roots.append(
                {
                    "title": seed["title"],
                    "source_root": seed_url,
                    "discovered": discovered_count,
                    "parsed": parsed_count,
                    "parsed_topic_rows": parsed_topic_rows,
                    "missing_count": discovered_count - parsed_count,
                    "missing_crawl_url_count": len(missing_crawl_urls),
                    "missing_crawl_urls": missing_crawl_urls[:20],
                    "reason": "discovered crawl URLs exceed parsed public-safe crawl URLs",
                }
            )
        source_roots.append(
            {
                "title": seed["title"],
                "source_root": seed_url,
                "expected": 1,
                "discovered": discovered_count,
                "parsed": parsed_count,
                "parsed_topic_rows": parsed_topic_rows,
                "missing": parsed_topic_rows == 0,
                "partial": parsed_count < discovered_count,
                "errors": errors,
                "skills": seed.get("skills", []),
            }
        )
    known_limitations = [
        (
            f"{root['title']} has {root['discovered']} discovered crawl URLs but "
            f"{root['parsed']} parsed crawl URLs in this extraction pass."
        )
        for root in partial_roots
    ]
    return {
        "generated_at": now_iso(),
        "status": "pass" if not missing_roots and not error_roots and not partial_roots else "partial",
        "expected_root_count": len(seeds.get("roots", [])),
        "discovered_root_count": len(discovered.get("roots", [])) or len(seeds.get("roots", [])),
        "parsed_topic_count": len(rows),
        "missing_roots": missing_roots,
        "error_roots": error_roots,
        "partial_roots": partial_roots,
        "known_limitations": known_limitations,
        "source_roots": source_roots,
    }


def write_source_quality_report(rows: list[dict[str, Any]], crawl_result: dict[str, Any], coverage: dict[str, Any]) -> None:
    audit = public_safety_audit()
    missing_availability = [
        row for row in rows
        if row.get("availability_status") == "not-published-in-source"
    ]
    lines = [
        "# Source Quality Report",
        "",
        f"Generated: {now_iso()}",
        "",
        f"Public-safety status: {audit['status']}",
        f"Topic rows: {len(rows)}",
        f"Crawl errors: {len(crawl_result.get('errors', []))}",
        f"Coverage status: {coverage['status']}",
        "",
        "## Missing Availability",
        "",
        f"- Rows needing source verification: {len(missing_availability)}",
        *[
            f"- [{row['title']}]({row['source_url']}) -> `{row['primary_skill']}`"
            for row in missing_availability[:12]
        ],
        "",
        "## Stale Or Partial Coverage",
        "",
        f"- Missing roots: {len(coverage.get('missing_roots', []))}",
        f"- Error roots: {len(coverage.get('error_roots', []))}",
        f"- Partial roots: {len(coverage.get('partial_roots', []))}",
        *[
            f"- Partial: {root['title']} parsed {root['parsed']} of {root['discovered']} discovered crawl URLs."
            for root in coverage.get("partial_roots", [])[:12]
        ],
        "",
        "## Known Limitations",
        "",
        *[
            f"- {item}"
            for item in coverage.get("known_limitations", ["No known extraction limitations recorded."])
        ],
        "",
        "- Freshness remains a review prompt; rerun the stable pipeline before relying on beta API names.",
        "",
        "## Public-Safety Status",
        "",
        "- Raw DocC JSON, raw WWDC transcript text, Apple images, copied sample blocks, and secrets are excluded by validation.",
        "- Generated fact surfaces contain URLs, hashes, counts, ownership, availability notes, and original summaries only.",
    ]
    write_text(REPO_ROOT / "generated" / "source-quality-report.md", "\n".join(lines))


def find_duplicates(values: Any) -> set[str]:
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return duplicates


def generate_skill_files(rows: list[dict[str, Any]], wwdc: dict[str, Any]) -> None:
    playbooks = load_playbooks()
    rows_by_skill: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        rows_by_skill[row["primary_skill"]].append(row)
        for secondary in row.get("secondary_skills", []):
            rows_by_skill[secondary].append(row)
    sessions_by_skill: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for session in wwdc.get("sessions", []):
        sessions_by_skill[session["owning_skill"]].append(session)

    for skill in SKILLS:
        slug = skill["slug"]
        playbook = playbooks[slug]
        skill_dir = REPO_ROOT / "skills" / slug
        write_text(skill_dir / "SKILL.md", skill_markdown(skill, playbook))
        write_text(skill_dir / "agents" / "openai.yaml", skill_openai_yaml(skill))
        write_text(
            skill_dir / "references" / "index.md",
            skill_reference_markdown(skill, playbook, rows_by_skill[slug], sessions_by_skill[slug]),
        )
        source_icon = REPO_ROOT / "assets" / "skills" / f"{slug}.png"
        if source_icon.exists():
            target_icon = skill_dir / "assets" / "icon.png"
            target_icon.parent.mkdir(parents=True, exist_ok=True)
            target_icon.write_bytes(source_icon.read_bytes())


def skill_markdown(skill: dict[str, Any], playbook: dict[str, Any]) -> str:
    body_lines = [
        "---",
        f"name: {skill['slug']}",
        f"description: \"{skill['description']}\"",
        "---",
        "",
        f"# {skill['display']}",
        "",
        "Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.",
        "Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.",
        "",
        "## When To Use",
        "",
    ]
    body_lines.extend(f"- {item}" for item in playbook.get("use_when", [])[:4])
    body_lines.extend(
        [
            "",
            "## Required Source Reading",
            "",
        ]
    )
    body_lines.extend(f"- {item}" for item in playbook.get("required_source_reading", [])[:4])
    body_lines.extend(
        [
            "",
            "## Workflow",
            "",
        ]
    )
    body_lines.extend(f"{index}. {item}" for index, item in enumerate(playbook.get("workflow", [])[:7], start=1))
    body_lines.extend(
        [
            "",
            "## Verification",
            "",
        ]
    )
    body_lines.extend(f"- {item}" for item in playbook.get("verification", [])[:5])
    body_lines.extend(
        [
            "",
            "## Anti-Patterns",
            "",
        ]
    )
    body_lines.extend(f"- {item}" for item in playbook.get("anti_patterns", [])[:5])
    body_lines.extend(
        [
            "",
            "## Public-Safe Boundaries",
            "",
            "- Do not claim Apple affiliation or use Apple branding assets.",
            "- Do not paste long excerpts from Apple documentation or WWDC transcripts.",
            "- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.",
        ]
    )
    return "\n".join(body_lines)

def skill_openai_yaml(skill: dict[str, Any]) -> str:
    return "\n".join(
        [
            "interface:",
            f"  display_name: \"{skill['display']}\"",
            f"  short_description: \"{skill['short']}\"",
            "  icon_small: \"./assets/icon.png\"",
            "  icon_large: \"./assets/icon.png\"",
            f"  brand_color: \"{skill['color']}\"",
            f"  default_prompt: \"Use ${skill['slug']} to produce source-backed implementation guidance.\"",
            "",
            "policy:",
            "  allow_implicit_invocation: true",
        ]
    )


def skill_reference_markdown(
    skill: dict[str, Any],
    playbook: dict[str, Any],
    rows: list[dict[str, Any]],
    sessions: list[dict[str, Any]],
) -> str:
    source_families = Counter(row["source_family"] for row in rows)
    refresh_skill = skill["slug"] == "apple-doc-refresh"
    lines = [
        f"# {skill['display']} Reference",
        "",
        "This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.",
        "",
        "## Source Families",
        "",
    ]
    if source_families:
        lines.extend(f"- `{family}`: {count} assigned topics" for family, count in sorted(source_families.items()))
    else:
        lines.append("- No generated source families are assigned yet; run `$apple-doc-refresh`.")
    if refresh_skill:
        lines.extend(
            [
                "",
                "## Refresh Source Surfaces",
                "",
                "- `sources/apple-doc-seeds.json` owns public source roots, endpoints, skill ownership, and tags.",
                "- `sources/wwdc-sources.json` owns public-safe WWDC file and session indexing.",
                "- `sources/skill-playbooks/` owns generated workflow, verification, and anti-pattern guidance.",
                "- `schemas/` owns source, topic, coverage, WWDC, and skill manifest contracts.",
                "- `generated/source-graph.json`, `generated/apple-ai-ml-topic-index.jsonl`, `generated/apple-ai-ml-availability.jsonl`, `generated/wwdc-extraction-index.jsonl`, `generated/extraction-coverage.json`, and `generated/source-quality-report.md` are the refresh outputs to inspect.",
                "- This skill is process-backed rather than assigned to one Apple API root; use the repo-local surfaces above as its source evidence.",
            ]
        )
    lines.extend(["", "## Implementation Playbook", ""])
    for pattern in playbook.get("implementation_patterns", []):
        lines.append(f"### {pattern['title']}")
        lines.append("")
        lines.append(pattern["guidance"])
        lines.append("")
    lines.extend(["## Workflow", ""])
    lines.extend(f"{index}. {item}" for index, item in enumerate(playbook.get("workflow", []), start=1))
    lines.extend(["", "## Verification Matrix", ""])
    lines.extend(f"- {item}" for item in playbook.get("verification", []))
    lines.extend(["", "## Anti-Patterns", ""])
    lines.extend(f"- {item}" for item in playbook.get("anti_patterns", []))
    lines.extend(["", "## Source Reading Checklist", ""])
    lines.extend(f"- {item}" for item in playbook.get("required_source_reading", []))
    lines.extend(["", "## Source Topics", ""])
    if rows:
        lines.append("- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.")
        if len(rows) > 18:
            lines.append(f"- Showing 18 of {len(rows)} assigned topic rows. Use the full generated index for exhaustive source selection.")
        lines.append("")
    for row in rows[:18]:
        signatures = "; ".join(row.get("api_signatures", [])[:2])
        signature_text = f" Signatures: `{signatures}`." if signatures else ""
        availability = row.get("availability") or "Captured source metadata does not publish platform availability for this topic."
        lines.append(f"- [{row['title']}]({row['source_url']}) - {row['summary']} Availability: {availability} Hash: `{row['semantic_hash'][:12]}`.{signature_text}")
    if not rows:
        lines.append("- No generated source topics are assigned yet; run `$apple-doc-refresh`.")
    lines.extend(["", "## WWDC Corpus Notes", ""])
    for session in sessions[:12]:
        urls = session.get("resource_urls", [])
        link = urls[0] if urls else ""
        prefix = f"[{session['title']}]({link})" if link else session["title"]
        file_note = f" Files indexed: {session.get('file_count', 0)}."
        digest = wwdc_extraction_row(session)["digest_hash"][:12]
        lines.append(f"- {prefix} - {session['transcript_summary']} Source family: `wwdc`. Digest: `{digest}`. Example language: `{session['example_language']}`.{file_note}")
    if not sessions:
        lines.append("- No local WWDC sessions are assigned to this skill.")
    lines.extend(
        [
            "",
            "## Public-Safe Use",
            "",
            "- Cite links and generated hashes when provenance matters.",
            "- Re-check live documentation for beta or OS-specific API names before committing production code.",
            "- Keep examples short and original; refer to Apple samples by link instead of copying them.",
        ]
    )
    return "\n".join(lines)


def write_wwdc_index(wwdc: dict[str, Any]) -> None:
    lines = [
        "# WWDC Index",
        "",
        f"Generated from the local corpus named `{wwdc.get('corpus_path', 'Foundation Models and CoreML')}`. Set `{WWDC_ENV}` to rebuild from a different local path.",
        f"Indexed files: {wwdc.get('file_count', 0)}.",
        "Summaries are original distilled notes and are not transcript copies.",
        "",
        "| Session | Files | Owning skill | Secondary skills | Tags | Resources | Summary | Examples |",
        "| --- | ---: | --- | --- | --- | --- | --- | --- |",
    ]
    for session in wwdc.get("sessions", []):
        resources = "<br>".join(f"[link]({url})" for url in session.get("resource_urls", [])[:3]) or ""
        secondary = ", ".join(session.get("secondary_skills", []))
        tags = ", ".join(session.get("tags", []))
        summary = session["transcript_summary"].replace("|", "\\|")
        lines.append(f"| {session['title']} | {session.get('file_count', 0)} | `{session['owning_skill']}` | {secondary} | {tags} | {resources} | {summary} | `{session['example_language']}` |")
    write_text(REPO_ROOT / "references" / "wwdc-index.md", "\n".join(lines))


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path.relative_to(REPO_ROOT)}:{line_number}: invalid JSONL: {exc}") from exc
        if not isinstance(value, dict):
            raise ValueError(f"{path.relative_to(REPO_ROOT)}:{line_number}: JSONL row must be an object")
        rows.append(value)
    return rows


def validate_source_graph_surface(seeds: dict[str, Any], manifest: dict[str, Any]) -> list[str]:
    graph = read_json(REPO_ROOT / "generated" / "source-graph.json")
    errors: list[str] = []
    seed_roots = {root["url"]: root for root in seeds.get("roots", [])}
    graph_roots = {root.get("source_root"): root for root in graph.get("roots", []) if isinstance(root, dict)}
    if graph.get("root_count") != len(seed_roots) or set(graph_roots) != set(seed_roots):
        errors.append("root set/count does not match current seed roots")
    for seed_url, seed in seed_roots.items():
        graph_root = graph_roots.get(seed_url)
        if not graph_root:
            continue
        if graph_root.get("skills") != seed.get("skills", []):
            errors.append(f"{seed.get('title', seed_url)} ownership does not match current seeds")
        if seed.get("title") == "Image Playground" and graph_root.get("skills", [])[:2] != ["image-playground", "apple-ai-media-vision"]:
            errors.append("Image Playground ownership is stale")
    if graph.get("crawl_url_count") != manifest.get("crawl_url_count"):
        errors.append("crawl_url_count does not match crawl manifest")
    if graph.get("fetched_count") != manifest.get("fetched_count"):
        errors.append("fetched_count does not match crawl manifest")
    if graph.get("error_count") != manifest.get("error_count"):
        errors.append("error_count does not match crawl manifest")
    if graph.get("raw_cache_committed") is not False:
        errors.append("raw_cache_committed must be false")
    return errors


def validate_availability_surface(topic_rows: list[dict[str, Any]]) -> list[str]:
    availability_rows = read_jsonl(REPO_ROOT / "generated" / "apple-ai-ml-availability.jsonl")
    expected_rows = [availability_surface_row(row) for row in topic_rows]
    expected_by_id = {row["canonical_id"]: row for row in expected_rows}
    actual_by_id = {row.get("canonical_id"): row for row in availability_rows}
    topic_ids = [row.get("canonical_id") for row in expected_rows]
    availability_ids = [row.get("canonical_id") for row in availability_rows]
    errors: list[str] = []
    if len(availability_rows) != len(expected_rows) or set(availability_ids) != set(topic_ids):
        errors.append("canonical IDs/count do not match topic index")
    for row in availability_rows:
        canonical_id = str(row.get("canonical_id", "<unknown>"))
        expected = expected_by_id.get(row.get("canonical_id"))
        if not expected:
            continue
        if row != expected:
            changed = sorted(key for key in set(row) | set(expected) if row.get(key) != expected.get(key))
            errors.append(f"{canonical_id} does not match topic index fields: {', '.join(changed)}")
    for canonical_id, row in actual_by_id.items():
        if row.get("public_safe") is not True:
            errors.append(f"{canonical_id or '<unknown>'} is not marked public_safe")
        if not row.get("availability"):
            errors.append(f"{canonical_id or '<unknown>'} is missing availability")
        if not row.get("semantic_hash") or not re.fullmatch(r"[0-9a-f]{64}", str(row.get("semantic_hash"))):
            errors.append(f"{canonical_id or '<unknown>'} has invalid semantic_hash")
    return errors


def wwdc_digest_for_row(row: dict[str, Any]) -> str:
    digest = wwdc_extraction_digest_fields(row)
    return sha256_text(json.dumps(digest, sort_keys=True, ensure_ascii=True))


def validate_wwdc_extraction_surface(wwdc: dict[str, Any]) -> list[str]:
    rows = read_jsonl(REPO_ROOT / "generated" / "wwdc-extraction-index.jsonl")
    expected_rows = [wwdc_extraction_row(session) for session in wwdc.get("sessions", [])]
    errors: list[str] = []
    if len(rows) != len(expected_rows):
        errors.append("row count does not match WWDC sessions")
    for index, row in enumerate(rows):
        title = str(row.get("title", "<unknown>"))
        expected = expected_rows[index] if index < len(expected_rows) else None
        if expected and row != expected:
            changed = sorted(key for key in set(row) | set(expected) if row.get(key) != expected.get(key))
            errors.append(f"row {index} does not match WWDC manifest fields: {', '.join(changed)}")
        if row.get("public_safe") is not True:
            errors.append(f"{title} is not marked public_safe")
        digest_hash = str(row.get("digest_hash", ""))
        if not re.fullmatch(r"[0-9a-f]{64}", digest_hash) or digest_hash != wwdc_digest_for_row(row):
            errors.append(f"{title} has invalid digest_hash")
        if "transcript" in json.dumps(row, sort_keys=True).lower():
            errors.append(f"{title} includes transcript-like content")
    return errors


def validate_extraction_coverage_surface(coverage: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    low_coverage = [
        root for root in coverage.get("source_roots", [])
        if int(root.get("discovered", 0)) > 1 and int(root.get("parsed", 0)) < int(root.get("discovered", 0))
    ]
    partial_roots = coverage.get("partial_roots", [])
    known_limitations = coverage.get("known_limitations", [])
    if coverage.get("status") == "pass" and low_coverage:
        errors.append("status pass hides low-coverage roots")
    elif coverage.get("status") == "partial":
        if not partial_roots or not known_limitations:
            errors.append("partial coverage must record partial_roots and known_limitations")
        if FAIL_ON_PARTIAL:
            errors.append("partial coverage is not allowed with --fail-on-partial")
    elif coverage.get("status") != "pass":
        errors.append("coverage status must be pass or documented partial")
    if coverage.get("missing_roots") or coverage.get("error_roots"):
        errors.append("missing or error roots require a refresh before validation can pass")
    return errors


def validate_source_quality_report(coverage: dict[str, Any]) -> list[str]:
    report = (REPO_ROOT / "generated" / "source-quality-report.md").read_text(encoding="utf-8")
    errors: list[str] = []
    expected_status = f"Coverage status: {coverage.get('status')}"
    if "Public-safety status: pass" not in report or "## Missing Availability" not in report:
        errors.append("public-safety or availability sections are missing")
    if expected_status not in report:
        errors.append("coverage status does not match extraction-coverage.json")
    if coverage.get("status") == "partial":
        for root in coverage.get("partial_roots", [])[:12]:
            if str(root.get("title")) not in report:
                errors.append(f"{root.get('title')} partial coverage is not reported")
                break
        if "## Known Limitations" not in report:
            errors.append("known limitations section is missing")
    return errors


def validate() -> int:
    required = [
        REPO_ROOT / ".codex-plugin" / "plugin.json",
        REPO_ROOT / "agents" / "openai.yaml",
        REPO_ROOT / "sources" / "apple-doc-seeds.json",
        REPO_ROOT / "sources" / "wwdc-sources.json",
        REPO_ROOT / "generated" / "apple-ai-ml-topic-index.jsonl",
        REPO_ROOT / "generated" / "summary-copyright-audit.json",
        REPO_ROOT / "generated" / "source-graph.json",
        REPO_ROOT / "generated" / "apple-ai-ml-availability.jsonl",
        REPO_ROOT / "generated" / "wwdc-extraction-index.jsonl",
        REPO_ROOT / "generated" / "extraction-coverage.json",
        REPO_ROOT / "generated" / "source-quality-report.md",
    ]
    missing = [str(path.relative_to(REPO_ROOT)) for path in required if not path.exists()]
    for skill in SKILLS:
        playbook_path = PLAYBOOKS_DIR / f"{skill['slug']}.json"
        if not playbook_path.exists():
            missing.append(str(playbook_path.relative_to(REPO_ROOT)))
        for rel in ["SKILL.md", "agents/openai.yaml", "references/index.md"]:
            path = REPO_ROOT / "skills" / skill["slug"] / rel
            if not path.exists():
                missing.append(str(path.relative_to(REPO_ROOT)))
    if missing:
        print("Missing required files:", *missing, sep="\n- ", file=sys.stderr)
        return 1
    playbook_errors = validate_playbooks(load_playbooks())
    if playbook_errors:
        print("Invalid skill playbooks:", *playbook_errors, sep="\n- ", file=sys.stderr)
        return 1
    wwdc = read_json(REPO_ROOT / "sources" / "wwdc-sources.json")
    if int(wwdc.get("file_count", 0)) < 70 or len(wwdc.get("files", [])) != int(wwdc.get("file_count", 0)):
        print("WWDC manifest is missing complete file-level indexing", file=sys.stderr)
        return 1
    manifest = read_json(REPO_ROOT / "generated" / "apple-doc-crawl-manifest.json")
    if manifest.get("status") != "generated" or manifest.get("error_count") != 0:
        print("Crawl manifest has required source errors", file=sys.stderr)
        return 1
    seeds = read_json(SEEDS_PATH)
    source_graph_errors = validate_source_graph_surface(seeds, manifest)
    if source_graph_errors:
        print("Source graph is stale:", *source_graph_errors, sep="\n- ", file=sys.stderr)
        return 1
    try:
        topic_rows = read_jsonl(REPO_ROOT / "generated" / "apple-ai-ml-topic-index.jsonl")
        availability_errors = validate_availability_surface(topic_rows)
    except ValueError as exc:
        availability_errors = [str(exc)]
    if availability_errors:
        print("Availability surface is stale:", *availability_errors, sep="\n- ", file=sys.stderr)
        return 1
    try:
        wwdc_errors = validate_wwdc_extraction_surface(wwdc)
    except ValueError as exc:
        wwdc_errors = [str(exc)]
    if wwdc_errors:
        print("WWDC extraction index is stale:", *wwdc_errors, sep="\n- ", file=sys.stderr)
        return 1
    coverage = read_json(REPO_ROOT / "generated" / "extraction-coverage.json")
    coverage_errors = validate_extraction_coverage_surface(coverage)
    if coverage_errors:
        print("Extraction coverage is incomplete:", *coverage_errors, sep="\n- ", file=sys.stderr)
        return 1
    report_errors = validate_source_quality_report(coverage)
    if report_errors:
        print("Source quality report is incomplete:", *report_errors, sep="\n- ", file=sys.stderr)
        return 1
    audit = public_safety_audit()
    if audit.get("status") != "pass" or audit.get("forbidden_findings"):
        print("Copyright audit did not pass", file=sys.stderr)
        return 1
    return 0


def validate_playbooks(playbooks: dict[str, dict[str, Any]]) -> list[str]:
    required = {
        "use_when": 3,
        "required_source_reading": 3,
        "workflow": 5,
        "implementation_patterns": 5,
        "verification": 4,
        "anti_patterns": 4,
    }
    errors: list[str] = []
    for skill in SKILLS:
        slug = skill["slug"]
        playbook = playbooks.get(slug, {})
        if playbook.get("slug") != slug:
            errors.append(f"{slug}: slug mismatch")
        for key, minimum in required.items():
            items = playbook.get(key)
            if not isinstance(items, list) or len(items) < minimum:
                errors.append(f"{slug}: {key} needs at least {minimum} entries")
    return errors


def run_all() -> int:
    build_wwdc_sources()
    discovered = discover()
    crawl_result = crawl()
    rows = normalize()
    write_topic_index(rows)
    wwdc = load_or_build_wwdc_sources()
    generate_reports(rows, crawl_result)
    generate_skill_files(rows, wwdc)
    write_wwdc_index(wwdc)
    print(f"Discovered {len(discovered['roots'])} roots")
    print(f"Generated {len(rows)} topic rows")
    return validate()


def collect_contract_smoke() -> dict[str, Any]:
    return {
        "ok": True,
        "package": "apple_ai_ml_plugin_pipeline",
        "commands": ["discover", "crawl", "normalize", "generate", "validate", "all"],
    }


def main(argv: list[str] | None = None) -> int:
    global FAIL_ON_PARTIAL, FORCE_REFRESH, OFFLINE, SKILL_FILTER, SOURCE_ROOT_FILTER
    parser = argparse.ArgumentParser(description="Refresh public-safe Apple Intelligence and ML plugin references.")
    parser.add_argument("--force-refresh", action="store_true", help="Refetch public source URLs instead of reusing the ignored raw cache.")
    parser.add_argument("--offline", action="store_true", help="Use existing ignored caches and local manifests without fetching missing URLs.")
    parser.add_argument("--source-root", help="Limit refresh commands to one seed URL or exact seed title.")
    parser.add_argument("--skill", help="Limit refresh commands to seeds assigned to a skill slug.")
    parser.add_argument("--fail-on-partial", action="store_true", help="Treat documented partial extraction coverage as a validation failure.")
    parser.add_argument("--contract-smoke", action="store_true", help="Print a minimal package import smoke result.")
    parser.add_argument("command", nargs="?", choices=["discover", "crawl", "normalize", "generate", "validate", "all"])
    args = parser.parse_args(argv)
    FORCE_REFRESH = args.force_refresh
    OFFLINE = args.offline
    SOURCE_ROOT_FILTER = args.source_root
    SKILL_FILTER = args.skill
    FAIL_ON_PARTIAL = args.fail_on_partial
    if args.contract_smoke:
        print(json.dumps(collect_contract_smoke(), sort_keys=True))
        return 0
    if not args.command:
        parser.error("command is required unless --contract-smoke is used")
    if args.command == "discover":
        discover()
        return 0
    if args.command == "crawl":
        crawl()
        return 0
    if args.command == "normalize":
        rows = normalize()
        write_topic_index(rows)
        return 0
    if args.command == "generate":
        build_wwdc_sources()
        discover()
        crawl_result = crawl()
        rows = normalize()
        write_topic_index(rows)
        generate_reports(rows, crawl_result)
        wwdc = load_or_build_wwdc_sources()
        generate_skill_files(rows, wwdc)
        write_wwdc_index(wwdc)
        return 0
    if args.command == "validate":
        return validate()
    return run_all()


if __name__ == "__main__":
    raise SystemExit(main())
