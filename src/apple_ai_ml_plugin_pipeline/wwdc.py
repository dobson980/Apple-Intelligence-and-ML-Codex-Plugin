from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

from . import pipeline_state as state
from ._records import record_for_source
from .io_utils import compact_text, dedupe_strings, read_json, sha256_text, slugify, write_json, write_text
from .normalization import topic_row

CURATED_WORKFLOW_FIELD_NAMES = (
    "workflow_fixture",
    "expected_result",
    "fallback_assertion",
    "regression_target",
)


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
    path = state.REPO_ROOT / "sources" / "wwdc-sources.json"
    if path.exists() and not state.FORCE_REFRESH:
        data = read_json(path)
        sessions = data.get("sessions", [])
        if sessions and all(
            session.get("apis_or_symbols")
            and session.get("concepts")
            and session.get("resource_links")
            and all(isinstance(session.get(field), str) and session[field].strip() for field in CURATED_WORKFLOW_FIELD_NAMES)
            and session.get("weak_cue_reviewed") is True
            and session.get("public_safe_workflows")
            and (
                session.get("example_language") in {None, "", "none"}
                or session.get("public_safe_code_examples")
            )
            and session.get("os_relevance") is not None
            for session in sessions
        ):
            return data
    return build_wwdc_sources()


def build_wwdc_sources() -> dict[str, Any]:
    if not state.WWDC_PATH.exists():
        data = {
            "schema_version": 1,
            "corpus_path": state.WWDC_PATH.name,
            "source_path_env": state.WWDC_ENV,
            "file_count": 0,
            "files": [],
            "sessions": [],
            "warnings": [f"WWDC corpus path missing; set {state.WWDC_ENV} to rebuild from a different local path."],
        }
        write_json(state.REPO_ROOT / "sources" / "wwdc-sources.json", data)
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
        source_paths = [state.WWDC_PATH / item["relative_path"] for item in files]
        resource_urls = read_resource_urls_from_files(source_paths)
        example_language = classify_examples([item["normalized_name"] for item in files])
        content_cues = content_cues_from_text(read_public_safe_session_text(source_paths), [title, *tags])
        apis_or_symbols = wwdc_apis_or_symbols(normalized_title, tags, content_cues)
        concepts = wwdc_concepts(normalized_title, tags, content_cues)
        review_fields = curated_workflow_review_fields(normalized_title, tags, apis_or_symbols, concepts)
        takeaways = takeaways_from_cues(
            normalized_title,
            tags,
            content_cues,
            resource_urls,
            example_language,
            workflow_fixture=review_fields["workflow_fixture"],
            expected_result=review_fields["expected_result"],
            fallback_assertion=review_fields["fallback_assertion"],
            regression_target=review_fields["regression_target"],
        )
        example_files = [
            item["path"]
            for item in files
            if item["kind"] in {"code", "sample-code"}
        ]
        resource_links = [{"url": url, "kind": "apple-resource"} for url in resource_urls]
        if not resource_links:
            fallback = next(
                (
                    item
                    for item in files
                    if item["kind"] in {"resources", "transcript-summary"}
                ),
                files[0],
            )
            resource_links = [
                {"local_file": fallback["path"], "kind": "local-public-safe-index"}
            ]
        public_safe_examples = public_safe_code_examples(
            normalized_title,
            example_language,
            example_files,
            apis_or_symbols,
            workflow_fixture=review_fields["workflow_fixture"],
            expected_result=review_fields["expected_result"],
            fallback_assertion=review_fields["fallback_assertion"],
            regression_target=review_fields["regression_target"],
        )
        public_safe_workflows = public_safe_workflows_for(
            normalized_title,
            tags,
            content_cues,
            resource_urls,
            apis_or_symbols,
            example_language,
            workflow_fixture=review_fields["workflow_fixture"],
            expected_result=review_fields["expected_result"],
            fallback_assertion=review_fields["fallback_assertion"],
            regression_target=review_fields["regression_target"],
        )
        session_record = {
            "title": normalized_title,
            "session_title": normalized_title,
            "original_title": title,
            "path": files[0]["session_path"],
            "owning_skill": owner,
            "secondary_skills": secondary_skills_for(owner, tags),
            "tags": tags,
            "resource_urls": resource_urls,
            "resource_links": resource_links,
            "video_url": WWDC_SESSION_URLS.get(normalized_title, ""),
            "transcript_summary": session_summary_from_review_fields(
                normalized_title,
                review_fields["workflow_fixture"],
                review_fields["expected_result"],
                review_fields["fallback_assertion"],
            ),
            "wwdc_summary": session_summary_from_review_fields(
                normalized_title,
                review_fields["workflow_fixture"],
                review_fields["expected_result"],
                review_fields["fallback_assertion"],
            ),
            "content_cues": content_cues,
            "apis_or_symbols": apis_or_symbols,
            "concepts": concepts,
            "takeaways": takeaways,
            "public_safe_workflows": public_safe_workflows,
            "public_safe_code_examples": public_safe_examples,
            **review_fields,
            "weak_cue_reviewed": True,
            "os_relevance": wwdc_os_relevance(normalized_title, tags, concepts),
            "example_language": example_language,
            "example_files": example_files,
            "file_count": len(files),
        }
        session_record["digest_hash"] = sha256_text(
            json.dumps(
                {
                    "title": session_record["title"],
                    "files": [item["relative_path"] for item in files],
                    "content_cues": session_record["content_cues"],
                    "resource_urls": session_record["resource_urls"],
                },
                sort_keys=True,
                ensure_ascii=True,
            )
        )
        session_record["public_safe_digest_hash"] = sha256_text(
            json.dumps(
                {
                    "title": session_record["title"],
                    "owning_skill": session_record["owning_skill"],
                    "secondary_skills": session_record["secondary_skills"],
                    "apis_or_symbols": session_record["apis_or_symbols"],
                    "concepts": session_record["concepts"],
                    "takeaways": session_record["takeaways"],
                    "public_safe_workflows": session_record["public_safe_workflows"],
                    "public_safe_code_examples": session_record["public_safe_code_examples"],
                    **{field: session_record[field] for field in CURATED_WORKFLOW_FIELD_NAMES},
                    "weak_cue_reviewed": session_record["weak_cue_reviewed"],
                },
                sort_keys=True,
                ensure_ascii=True,
            )
        )
        sessions.append(
            session_record
        )
    data = {
        "schema_version": 1,
        "corpus_path": state.WWDC_PATH.name,
        "source_path_env": state.WWDC_ENV,
        "file_count": len(indexed_files),
        "files": indexed_files,
        "sessions": sessions,
    }
    write_json(state.REPO_ROOT / "sources" / "wwdc-sources.json", data)
    return data


def index_wwdc_files() -> list[dict[str, Any]]:
    files: list[dict[str, Any]] = []
    for path in sorted(state.WWDC_PATH.rglob("*"), key=lambda item: str(item).lower()):
        if not path.is_file():
            continue
        rel = path.relative_to(state.WWDC_PATH)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if path.parent == state.WWDC_PATH:
            session_title = path.stem if path.suffix.lower() == ".md" else path.name
            session_path = str(rel)
        else:
            session_title = path.parent.name
            session_path = str(path.parent.relative_to(state.WWDC_PATH))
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
    "been",
    "but",
    "can",
    "cover",
    "covers",
    "excited",
    "for",
    "from",
    "glad",
    "good",
    "have",
    "into",
    "like",
    "let",
    "morning",
    "matt",
    "name",
    "not",
    "originaltranscript",
    "our",
    "return",
    "some",
    "that",
    "the",
    "their",
    "this",
    "today",
    "transcript",
    "try",
    "use",
    "using",
    "var",
    "welcome",
    "with",
    "work",
    "you",
    "your",
}

WWDC_LOW_VALUE_PATTERNS = [
    re.compile(pattern)
    for pattern in [
        r"\bgood morning\b",
        r"\bwelcome\b",
        r"\bmy name\b",
        r"\bname\b",
        r"\bengineer\b",
        r"\bevangelist\b",
        r"\bexcited\b",
        r"\bglad\b",
        r"\btoday\b",
        r"\btranscript\b",
        r"\boriginaltranscript\b",
        r"\bchristopher\b",
        r"\bernie\b",
        r"\bjordan\b",
        r"\bmatt\b",
        r"\bprompt prompt\b",
    ]
]

WWDC_WEAK_CUE_FRAGMENTS = (
    "since visual intelligence was",
    "opening framework nearly any",
    "app intents foundation make",
    "take existing app make",
    "image nil",
    "how bring real content",
    "foundation models apis give",
    "generate content",
)

CURATED_WORKFLOW_OVERRIDES = {
    "Best practices for integrating visual intelligence in your app": {
        "workflow_fixture": "visual-intelligence query built from app-provided visual context",
        "expected_result": "bounded result or explicit unavailable response",
        "fallback_assertion": "visual intelligence unavailable state returns a bounded response",
        "regression_target": "visual-intelligence result routing",
    },
    "Bring an LLM provider to the Foundation Models framework": {
        "workflow_fixture": "custom provider routing a Foundation Models prompt to a selected backend",
        "expected_result": "streamed model response or provider-unavailable fallback",
        "fallback_assertion": "selected backend unavailability is reported before prompt execution",
        "regression_target": "custom Foundation Models provider routing",
    },
    "Build intelligent Siri experiences with App Schemas": {
        "workflow_fixture": "AppEntity and AppIntent schema resolution case",
        "expected_result": "Siri resolves the entity and invokes the intended action",
        "fallback_assertion": "schema resolution failure returns unavailable or disambiguation handling",
        "regression_target": "App Schema entity resolution and action invocation",
    },
    "Code Along - Make your app available to Siri": {
        "workflow_fixture": "calendar-style App Intent donation and shortcut exposure",
        "expected_result": "system surface can discover the action and handle unavailable state",
        "fallback_assertion": "shortcut exposure is hidden or unavailable when app context is missing",
        "regression_target": "Siri donation and shortcut discoverability",
    },
    "Create high-quality images using Image Playground": {
        "workflow_fixture": "ImagePlaygroundConcept with text or source-image input",
        "expected_result": "generation flow is available or hidden behind an availability fallback",
        "fallback_assertion": "Image Playground availability is checked before showing generation controls",
        "regression_target": "Image Playground concept input availability",
    },
    "Create UI prototypes using agents in Xcode": {
        "workflow_fixture": "SwiftUI preview generated from a bounded app screen request",
        "expected_result": "preview renders with real content fixture or records missing-context fallback",
        "fallback_assertion": "prototype request records missing context instead of fabricating UI data",
        "regression_target": "Xcode agent SwiftUI preview fixture",
    },
    "Debug and profile agentic app experiences with Instruments": {
        "workflow_fixture": "LanguageModelSession run captured with Instruments/signposts",
        "expected_result": "trace records latency and model-call boundaries",
        "fallback_assertion": "profiling run records unavailable model state without issuing generation",
        "regression_target": "Instruments trace boundaries for LanguageModelSession",
    },
}

WWDC_SESSION_URLS = {
    "Apple Intelligence Group Lab": "https://developer.apple.com/videos/play/wwdc2026/8011/",
    "Best practices for integrating visual intelligence in your app": "https://developer.apple.com/videos/play/wwdc2026/297/",
    "Bring an LLM provider to the Foundation Models framework": "https://developer.apple.com/videos/play/wwdc2026/339/",
    "Build agentic app experiences with the Foundation Models framework": "https://developer.apple.com/videos/play/wwdc2026/242/",
    "Build AI-powered scripts with the fm CLI and Python SDK": "https://developer.apple.com/videos/play/wwdc2026/334/",
    "Build intelligent Siri experiences with App Schemas": "https://developer.apple.com/videos/play/wwdc2026/240/",
    "Build with the new Apple Foundation Model on Private Cloud Compute": "https://developer.apple.com/videos/play/wwdc2026/319/",
    "Code Along - Make your app available to Siri": "https://developer.apple.com/videos/play/wwdc2026/344/",
    "Coding Intelligence, Machine Learning & AI Group Lab": "https://developer.apple.com/videos/play/wwdc2026/8121/",
    "Create high-quality images using Image Playground": "https://developer.apple.com/videos/play/wwdc2026/375/",
    "Create robust evaluations for agentic apps": "https://developer.apple.com/videos/play/wwdc2026/299/",
    "Create UI prototypes using agents in Xcode": "https://developer.apple.com/videos/play/wwdc2026/227/",
    "Debug and profile agentic app experiences with Instruments": "https://developer.apple.com/videos/play/wwdc2026/243/",
    "Discover new capabilities in the App Intents framework": "https://developer.apple.com/videos/play/wwdc2026/345/",
    "Dive into Core AI model authoring and optimization": "https://developer.apple.com/videos/play/wwdc2026/325/",
    "Explore advanced App Intents features for Siri and Apple Intelligence": "https://developer.apple.com/videos/play/wwdc2026/343/",
    "Improve your prompts by hill-climbing with Evaluations": "https://developer.apple.com/videos/play/wwdc2026/335/",
    "Integrate on-device AI models into your app using Core AI": "https://developer.apple.com/videos/play/wwdc2026/326/",
    "LLM search using Core Spotlight": "https://developer.apple.com/videos/play/wwdc2026/246/",
    "Machine Learning & AI Group Lab": "https://developer.apple.com/videos/play/wwdc2026/8016/",
    "Meet Core AI": "https://developer.apple.com/videos/play/wwdc2026/324/",
    "Meet the Evaluations framework": "https://developer.apple.com/videos/play/wwdc2026/298/",
    "Meet the Music Understanding framework": "https://developer.apple.com/videos/play/wwdc2026/253/",
    "Secure your app - mitigate risks to agentic features": "https://developer.apple.com/videos/play/wwdc2026/347/",
    "Validate your App Intents adoption with AppIntentsTesting": "https://developer.apple.com/videos/play/wwdc2026/295/",
    "What\u2019s new in image understanding": "https://developer.apple.com/videos/play/wwdc2026/237/",
    "What\u2019s new in Shortcuts": "https://developer.apple.com/videos/play/wwdc2026/310/",
    "What\u2019s new in the Foundation Models framework": "https://developer.apple.com/videos/play/wwdc2026/241/",
}


def _phrase_cues(text: str) -> list[str]:
    phrases: list[str] = []
    seen: set[str] = set()
    for chunk in re.split(r"[,.;:()\n]+", text.lower()):
        words = re.findall(r"[a-z][a-z0-9-]*", chunk)
        terms = [word for word in words if word not in WWDC_STOPWORDS and len(word) > 2]
        if len(terms) >= 2:
            phrase = " ".join(terms[-3:])
        elif terms:
            phrase = terms[0]
        else:
            continue
        if phrase not in seen:
            seen.add(phrase)
            phrases.append(phrase)
    return phrases


def _summary_from_text(text: str) -> str:
    cleaned = compact_text(text)
    cues = _phrase_cues(cleaned)
    if cues:
        return "Derived public-safe cues: " + "; ".join(cues[:6]) + "."
    if cleaned:
        return f"Derived public-safe cues: {cleaned[:80]}."
    return "Derived public-safe cues are unavailable from the provided source text."


def extract_wwdc_records(files: list[dict[str, Any]], skill: str) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for item in files:
        title = str(item.get("session_title") or item.get("title") or "WWDC Session")
        relative_path = str(item.get("relative_path") or slugify(title))
        source_url = str(item.get("source_url") or f"https://developer.apple.com/videos/play/{slugify(title)}/")
        records.append(
            record_for_source(
                source_url=source_url,
                title=title,
                kind=str(item.get("kind") or "wwdc-session"),
                primary_skill_slug=skill,
                summary=_summary_from_text(str(item.get("text") or "")),
                source_root="https://developer.apple.com/videos/",
                source_metadata={
                    "relative_path": relative_path,
                    "language": item.get("language"),
                    "source_family": "wwdc",
                },
            )
        )
    return records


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
            for word in collapse_repeated_words(re.findall(r"[a-z][a-z0-9-]*", chunk))
            if len(word) > 2 and word not in WWDC_STOPWORDS
        ]
        if len(words) >= 3:
            phrase = " ".join(words[:4])
        elif len(words) >= 2:
            phrase = " ".join(words)
        else:
            continue
        phrase = phrase[:80]
        if is_low_value_wwdc_cue(phrase):
            continue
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
    fallback_cues = [
        "indexed implementation resources",
        "public safe session digest",
        "skill mapped apple ai workflow",
    ]
    for cue in fallback_cues:
        if len(cues) >= 3:
            break
        if cue not in seen:
            seen.add(cue)
            cues.append(cue)
    return cues[:8]


def is_low_value_wwdc_cue(phrase: str) -> bool:
    if any(fragment in phrase for fragment in WWDC_WEAK_CUE_FRAGMENTS):
        return True
    if any(pattern.search(phrase) for pattern in WWDC_LOW_VALUE_PATTERNS):
        return True
    technical_markers = {
        "ai",
        "api",
        "app",
        "apps",
        "availability",
        "cloud",
        "compute",
        "content",
        "core",
        "data",
        "framework",
        "generation",
        "image",
        "intelligence",
        "intent",
        "language",
        "model",
        "models",
        "private",
        "prompt",
        "schema",
        "search",
        "session",
        "swift",
        "tool",
        "tools",
        "visual",
    }
    return not bool(set(phrase.split()) & technical_markers)


def curated_workflow_review_fields(
    title: str,
    tags: list[str],
    symbols: list[str],
    concepts: list[str],
) -> dict[str, Any]:
    override = CURATED_WORKFLOW_OVERRIDES.get(title)
    if override:
        return {**override, "weak_cue_reviewed": True}

    session_text = " ".join([title, *tags]).lower()
    api = symbols[0] if symbols else "the mapped API"
    secondary = symbols[1] if len(symbols) > 1 else api
    if "appintentstesting" in session_text or "validate your app intents" in session_text:
        fixture = "AppIntent test case with resolved entity and parameter fixtures"
        expected = "intent validation reports resolved output or explicit failure details"
        fallback = "missing entity fixtures fail without invoking app side effects"
        target = "AppIntentsTesting resolution contract"
    elif "app-intents" in session_text or "app intent" in session_text or "siri" in session_text or "shortcut" in session_text or "app schema" in session_text:
        fixture = "AppIntent action with AppEntity resolution fixture"
        expected = "system surface resolves the action result or unavailable state"
        fallback = "unavailable app context is reported before side effects"
        target = "App Intent system-surface invocation"
    elif "visual-intelligence" in session_text or "visual intelligence" in session_text:
        fixture = "visual-intelligence query with bounded app entity results"
        expected = "IntentValueQuery returns ranked results or unavailable response"
        fallback = "visual query unavailability returns a bounded fallback"
        target = "Visual Intelligence entity-result routing"
    elif "python" in session_text or "fm cli" in session_text:
        fixture = "Python SDK or fm CLI session prompt with bounded fixture data"
        expected = "script records streamed response or environment-unavailable fallback"
        fallback = "missing local model support exits with an explicit unavailable result"
        target = "Python Foundation Models automation output"
    elif "private cloud" in session_text:
        fixture = "Foundation Models request routed by on-device or Private Cloud policy"
        expected = "response records selected execution route or unavailable fallback"
        fallback = "unavailable route returns explicit fallback before sending request"
        target = "Foundation Models execution-route selection"
    elif "secure" in session_text or "risk" in session_text or "privacy" in session_text or "safety" in session_text:
        fixture = "agentic tool request with side-effect and privacy review inputs"
        expected = "safety review records allowed action or blocked fallback"
        fallback = "unsafe or unavailable tool path is blocked before side effects"
        target = "agentic safety and side-effect gating"
    elif "image playground" in session_text or "image-playground" in session_text:
        fixture = "ImagePlaygroundConcept input with reviewed generation context"
        expected = "Image Playground presents generated media or unavailable state"
        fallback = "generation controls stay hidden when Image Playground is unavailable"
        target = "Image Playground availability and output review"
    elif "image" in session_text or "vision" in session_text or "media" in session_text:
        fixture = "image understanding request with bounded visual input"
        expected = "image analysis returns structured observations or unavailable fallback"
        fallback = "unsupported image input returns an explicit unavailable result"
        target = "image understanding output contract"
    elif "evaluation" in session_text or "hill-climbing" in session_text:
        fixture = "evaluation dataset row with prompt, tool, and expected rubric fields"
        expected = "evaluation metric records pass/fail output with review notes"
        fallback = "missing dataset or model access records an unavailable evaluation result"
        target = "agentic evaluation metric stability"
    elif "instruments" in session_text or "profile" in session_text or "debug" in session_text:
        fixture = f"{secondary} run with signpost and latency capture"
        expected = "trace records latency, tool-call boundaries, and unavailable state"
        fallback = "profiling path records unavailable model state without model execution"
        target = "model-call profiling boundary"
    elif "core spotlight" in session_text or "spotlight" in session_text or "search" in session_text:
        fixture = "Core Spotlight indexed item query grounded by app-owned content"
        expected = "search tool returns cited indexed results or no-result fallback"
        fallback = "empty or unavailable index returns a bounded no-result response"
        target = "Core Spotlight grounded-search behavior"
    elif "music" in session_text:
        fixture = "MusicUnderstanding analysis request with bounded audio provider input"
        expected = "analysis returns requested music signals or unavailable response"
        fallback = "unsupported audio input returns an unavailable analysis result"
        target = "Music Understanding analysis output contract"
    elif "core ai" in session_text:
        fixture = "Core AI model asset loaded with declared input and output contract"
        expected = "Core AI inference returns typed output or model-unavailable fallback"
        fallback = "missing model asset fails before runtime inference"
        target = "Core AI model-loading and inference boundary"
    elif "core ml" in session_text:
        fixture = "Core ML model request with declared input and compute constraints"
        expected = "model prediction returns typed output or compute-unavailable fallback"
        fallback = "unsupported compute path reports unavailable prediction state"
        target = "Core ML prediction contract"
    elif "foundation-models" in session_text or "foundation models" in session_text or "apple-intelligence" in session_text:
        fixture = "LanguageModelSession prompt with bounded app context"
        expected = "model session returns structured or streamed output or unavailable fallback"
        fallback = "SystemLanguageModel availability is checked before session execution"
        target = "Foundation Models session output contract"
    else:
        fixture = f"{api} workflow fixture with bounded input and source-backed context"
        expected = f"{api} returns typed output or explicit unavailable fallback"
        fallback = f"{api} unavailable path is asserted before user-visible output"
        target = f"{api} workflow regression"

    return {
        "workflow_fixture": fixture,
        "expected_result": expected,
        "fallback_assertion": fallback,
        "regression_target": target,
        "weak_cue_reviewed": True,
    }


def collapse_repeated_words(words: list[str]) -> list[str]:
    output: list[str] = []
    for word in words:
        if output and output[-1] == word:
            continue
        output.append(word)
    return output


def wwdc_apis_or_symbols(title: str, tags: list[str], cues: list[str]) -> list[str]:
    text = " ".join([title, *tags, *cues]).lower()
    symbols: list[str] = []
    if "core ai" in text:
        symbols.extend([
            "CoreAI",
            "AIModel",
            "AIModelAsset",
            "InferenceFunction",
            "SpecializationOptions",
            "AIModelCache",
            "coreai-build",
            "Core ML",
        ])
    elif "appintentstesting" in text or "validate your app intents" in text:
        symbols.extend(["AppIntentsTesting", "AppIntent", "AppEntity"])
    elif "app-intents" in text or "app intent" in text or "siri" in text or "shortcut" in text or "app schema" in text:
        symbols.extend(["AppIntent", "AppEntity", "AppShortcut"])
    elif "python" in text or "fm cli" in text:
        symbols.extend(["apple_fm_sdk", "fm CLI", "LanguageModelSession"])
    elif "evaluation" in text or "hill-climbing" in text:
        symbols.extend(["Evaluations", "Dataset", "Metric"])
    elif "core spotlight" in text or "spotlight" in text or "search" in text:
        symbols.extend(["CoreSpotlight", "CSSearchableItem", "IntentValueQuery"])
    elif "private cloud" in text:
        symbols.extend(["PrivateCloudCompute", "FoundationModels", "LanguageModelSession"])
    elif "image playground" in text or "image-playground" in text:
        symbols.extend(["ImagePlayground", "ImagePlaygroundConcept", "Vision"])
    elif "visual-intelligence" in text or "visual intelligence" in text:
        symbols.extend(["VisualIntelligence", "IntentValueQuery"])
    elif "image" in text or "vision" in text or "media" in text:
        symbols.extend(["Vision", "ImagePlayground", "VisualIntelligence"])
    elif "music" in text:
        symbols.extend(["MusicUnderstanding", "MusicAnalysis"])
    elif "instruments" in text or "profile" in text or "debug" in text:
        symbols.extend(["Instruments", "os_signpost", "LanguageModelSession"])
    elif "secure" in text or "risk" in text or "privacy" in text or "safety" in text:
        symbols.extend(["Tool", "ToolCall", "FoundationModels"])
    elif "core ml" in text:
        symbols.extend(["MLModel", "MLComputePlan", "ModelDeployment"])
    elif "foundation-models" in text or "foundation models" in text or "apple-intelligence" in text:
        symbols.extend(["FoundationModels", "LanguageModelSession", "SystemLanguageModel"])

    mapping = {
        "foundation": ["FoundationModels", "LanguageModelSession", "SystemLanguageModel"],
        "guided": ["@Generable", "Guide", "GeneratedContent"],
        "tool": ["Tool", "ToolCall"],
        "python": ["apple_fm_sdk", "fm CLI", "LanguageModelSession"],
        "siri": ["AppIntent", "AppEntity", "AppShortcut"],
        "shortcut": ["AppIntent", "AppShortcut"],
        "spotlight": ["CoreSpotlight", "CSSearchableItem", "IntentValueQuery"],
        "visual": ["VisualIntelligence", "IntentValueQuery"],
        "image": ["ImagePlayground", "Vision"],
        "evaluation": ["Evaluations", "Dataset", "Metric"],
        "music": ["MusicUnderstanding", "MusicAnalysis"],
        "core ai": ["CoreAI", "AIModeled", "Core AI Tools"],
        "model": ["MLModel", "MLComputePlan", "ModelDeployment"],
        "private cloud": ["PrivateCloudCompute", "FoundationModels"],
        "instruments": ["Instruments", "os_signpost"],
    }
    for key, values in mapping.items():
        if key in text:
            symbols.extend(values)
    if not symbols:
        symbols.extend(["Apple Intelligence", "FoundationModels"])
    return dedupe_strings(symbols)[:8]


def wwdc_concepts(title: str, tags: list[str], cues: list[str]) -> list[str]:
    concepts = dedupe_strings([
        *[tag.replace("-", " ") for tag in tags],
        *[cue for cue in cues if not is_low_value_wwdc_cue(cue)],
    ])
    if "core ai" in title.lower() and "core ml migration" not in concepts:
        concepts.append("core ml migration")
    if "model" in title.lower() and "on-device model workflow" not in concepts:
        concepts.append("on-device model workflow")
    return concepts[:8] or ["apple intelligence workflow"]


def public_safe_workflows_for(
    title: str,
    tags: list[str],
    cues: list[str],
    resource_urls: list[str],
    symbols: list[str],
    example_language: str,
    *,
    workflow_fixture: str | None = None,
    expected_result: str | None = None,
    fallback_assertion: str | None = None,
    regression_target: str | None = None,
) -> list[str]:
    api = symbols[0] if symbols else "the mapped API"
    if not all([workflow_fixture, expected_result, fallback_assertion, regression_target]):
        review_fields = curated_workflow_review_fields(title, tags, symbols, cues)
        workflow_fixture = workflow_fixture or review_fields["workflow_fixture"]
        expected_result = expected_result or review_fields["expected_result"]
        fallback_assertion = fallback_assertion or review_fields["fallback_assertion"]
        regression_target = regression_target or review_fields["regression_target"]
    return [
        (
            f"Prototype `{tags[0] if tags else 'apple-ai'}`: fixture {workflow_fixture}; "
            f"expected {expected_result}; fallback {fallback_assertion}; target {regression_target}; "
            f"API `{api}`; digest pinned."
        )
    ]


def public_safe_code_examples(
    title: str,
    language: str,
    files: list[str],
    symbols: list[str],
    *,
    workflow_fixture: str | None = None,
    expected_result: str | None = None,
    fallback_assertion: str | None = None,
    regression_target: str | None = None,
) -> list[str]:
    if language == "none" or not files:
        return []
    primary = symbols[0] if symbols else "the primary API"
    file_note = ", ".join(Path(item).name for item in files[:2])
    if not all([workflow_fixture, expected_result, fallback_assertion, regression_target]):
        review_fields = curated_workflow_review_fields(title, [], symbols, [])
        workflow_fixture = workflow_fixture or review_fields["workflow_fixture"]
        expected_result = expected_result or review_fields["expected_result"]
        fallback_assertion = fallback_assertion or review_fields["fallback_assertion"]
        regression_target = regression_target or review_fields["regression_target"]
    return [
        (
            f"Use {language} outline ({file_note}) to test `{primary}`: fixture {workflow_fixture}; "
            f"expected {expected_result}; fallback {fallback_assertion}; regression {regression_target}."
        )
    ]


def wwdc_os_relevance(title: str, tags: list[str], concepts: list[str]) -> str:
    text = " ".join([title, *tags, *concepts]).lower()
    if "core ai" in text or "os27" in text:
        return "OS27 relevance is source-backed where Core AI runtime or authoring workflows are discussed."
    if any(term in text for term in ["foundation", "siri", "apple intelligence", "visual", "image", "evaluation"]):
        return "OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed."
    if "music" in text:
        return "OS26+ relevance is limited to the indexed Music Understanding workflow; verify current DocC platform availability before shipping audio analysis code."
    if "testing" in text or "appintents" in text:
        return "OS26+ relevance is limited to App Intents regression workflow coverage; verify current framework availability before expanding system-surface tests."
    if "secure" in text or "safety" in text or "privacy" in text:
        return "OS26+/OS27 relevance is a safety-review workflow for agentic features; verify API-specific availability separately before shipping side effects."
    return "OS26+/OS27 relevance is limited to concept mapping in this indexed session; verify API-specific DocC availability before implementation."


def takeaways_from_cues(
    title: str,
    tags: list[str],
    cues: list[str],
    resource_urls: list[str],
    example_language: str,
    *,
    workflow_fixture: str | None = None,
    expected_result: str | None = None,
    fallback_assertion: str | None = None,
    regression_target: str | None = None,
) -> list[str]:
    if not all([workflow_fixture, expected_result, fallback_assertion, regression_target]):
        review_fields = curated_workflow_review_fields(title, tags, [], cues)
        workflow_fixture = workflow_fixture or review_fields["workflow_fixture"]
        expected_result = expected_result or review_fields["expected_result"]
        fallback_assertion = fallback_assertion or review_fields["fallback_assertion"]
        regression_target = regression_target or review_fields["regression_target"]
    tag_text = ", ".join(tags[:2]) if tags else "Apple AI"
    resource_note = "linked Apple resources" if resource_urls else "indexed local resources"
    examples_note = f"{example_language} examples" if example_language != "none" else "session notes"
    takeaways = [
        f"`{title}` maps {tag_text} work to fixture {workflow_fixture}; start implementation by naming the API boundary and expected user-visible result.",
        f"For `{title}`, expect {expected_result} and assert {fallback_assertion}.",
        f"Bind `{title}` to {regression_target} so future prompt, model, or intent changes preserve the same observable behavior.",
        f"Keep `{title}` provenance with {resource_note}, {examples_note}, and the generated digest before expanding beyond the first workflow.",
    ]
    return [item[:177].rstrip() + "..." if len(item) > 180 else item for item in takeaways]


def session_summary_from_cues(title: str, cues: list[str], takeaways: list[str]) -> str:
    cue_text = "; ".join(cues[:5])
    return compact_text(f"{title}: public-safe WWDC cues include {cue_text}.")


def session_summary_from_review_fields(
    title: str,
    workflow_fixture: str,
    expected_result: str,
    fallback_assertion: str,
) -> str:
    return compact_text(
        f"{title}: public-safe WWDC distillation uses fixture {workflow_fixture}, "
        f"expected result {expected_result}, and fallback assertion {fallback_assertion}."
    )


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
    if owner != "core-ml" and any(tag in tags for tag in ["core-ai", "runtime", "deployment"]):
        secondaries.append("core-ml")
    if owner != "core-ai" and any(tag in tags for tag in ["core-ml", "deployment"]):
        secondaries.append("core-ai")
    return secondaries


def wwdc_topic_rows(wwdc: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for session in wwdc.get("sessions", []):
        urls = [wwdc_session_url(session)]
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


def wwdc_session_url(session: dict[str, Any]) -> str:
    for key in ("video_url", "source_url", "url"):
        value = str(session.get(key) or "")
        if value.startswith("https://developer.apple.com/videos/"):
            return value
    mapped = WWDC_SESSION_URLS.get(str(session.get("title") or ""))
    if mapped:
        return mapped
    return f"https://developer.apple.com/videos/{slugify(str(session['title']))}/"


def write_wwdc_index(wwdc: dict[str, Any]) -> None:
    lines = [
        "# WWDC Public-Safe Index",
        "",
        "Generated from local public-safe WWDC notes, resource links, hashes, and original distillations. Raw transcripts and copied sample code are intentionally omitted.",
        "",
    ]
    for session in wwdc.get("sessions", []):
        link = wwdc_session_url(session)
        title = str(session.get("title") or "WWDC Session")
        workflow = (session.get("public_safe_workflows") or ["No workflow recorded."])[0]
        digest = session.get("public_safe_digest_hash") or session.get("digest_hash", "")
        lines.extend(
            [
                f"## {title}",
                "",
                f"- Video: {link}",
                f"- Owning skill: `{session.get('owning_skill', 'unassigned')}`",
                f"- Secondary skills: {', '.join(f'`{item}`' for item in session.get('secondary_skills', [])) or 'none'}",
                f"- APIs/concepts: {', '.join(session.get('apis_or_symbols', [])[:6])}",
                f"- Resources: {', '.join(str(item.get('url') or item.get('local_file')) for item in session.get('resource_links', [])[:4])}",
                f"- OS relevance: {session.get('os_relevance', '')}",
                f"- Workflow: {workflow}",
                "- Takeaways:",
                *[f"  - {item}" for item in session.get("takeaways", [])[:6]],
                f"- Code examples: {'present' if session.get('public_safe_code_examples') else 'not indexed'}",
                f"- Digest: `{digest}`",
                "",
            ]
        )
    write_text(state.REPO_ROOT / "references" / "wwdc-index.md", "\n".join(lines))
