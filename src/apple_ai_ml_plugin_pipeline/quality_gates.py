from __future__ import annotations

import json
import re
import urllib.parse
from collections import Counter
from typing import Any

from .source_normalization import is_valid_python_signature, is_valid_python_symbol


QUALITY_VALUES = {"pass", "limitation", "fail"}
EXAMPLE_CURATION_LEVELS = {"manual", "framework-recipe", "wwdc-curated", "python-sdk-curated"}
SYNTHETIC_EXAMPLE_PHRASES = (
    "Build a focused workflow around",
    "Build the smallest SDK workflow",
    "Prototype the smallest feature path around",
    "Build the smallest source-backed workflow",
    "Build a source-backed",
    "workflow cue",
)
GENERIC_PITFALL_PHRASES = (
    "Treat platform availability as unknown until Apple publishes platform metadata or prose for this topic.",
    "Treat platform availability as unknown unless the source publishes platform metadata.",
    "Do not infer missing availability.",
    "Unknown Apple availability; verify current platform and beta requirements before adopting.",
    "Stay within captured platforms and SDK versions before exposing this API in app code.",
)
GENERIC_SUMMARY_PATTERNS = (
    re.compile(r"\bsupports\b.+\bimplementation decisions involving\b", re.IGNORECASE),
    re.compile(r"\bis a\b.+\bsource for\b.+\bimplementation decisions\b", re.IGNORECASE),
    re.compile(r"\bdistills\b.+\buse\b.+\bto connect\b.+\bimplementation decisions\b", re.IGNORECASE),
)
BOILERPLATE_EXAMPLE_PHRASES = (
    "source discussion to scope a focused",
    "declaration and source sections",
    "write the smallest call-site check",
    "Add an availability note, one failure path, and a review checkpoint",
    "Create a small Python script for",
)
WEAK_FALLBACK_SUMMARY_PHRASES = (
    "has captured source concepts",
    "has captured source tags",
    "is a captured documentation source",
)
DOCC_ARTIFACT_TITLE_RE = re.compile(r"^(?:Figure|Table|Listing|Image)\s*\d+\b", re.IGNORECASE)
MEDIA_ONLY_ANCHOR_RE = re.compile(
    r"^(?:figure|fig|image|media|video|listing|table)[-_]?\d+$",
    re.IGNORECASE,
)
WEAK_WWDC_CUE_FRAGMENTS = (
    "since visual intelligence was",
    "opening framework nearly any",
    "app intents foundation make",
    "take existing app make",
    "image nil",
    "how bring real content",
    "foundation models apis give",
    "generate content",
    "lot sample apps",
    "well bringing visual intelligence",
    "bringing visual intelligence",
    "which ever model",
    "ever model",
    "data data",
    "session languagemodelsession",
    "response await session",
    "response session",
    "results await session",
    "await result await session",
    "await session",
    "title app",
    "think app intents year",
    "state private showingplayground false",
    "state private sourceimage",
    "state private drawing pkdrawing",
    "people app don",
    "follow explaining how framework",
    "through api show how",
    "talk how framework",
    "many apps looking ways",
    "pretty easy foundation models",
    "over model action new",
    "only runs when app",
    "reason model",
    "session musicunderstandingsession",
    "results session",
    "inside session result",
    "result session",
    "app xcuiapplication",
    "count model",
    "create new session new",
    "init session",
)
FINAL_GENERATED_CONTENT_COUNTER_LABELS = (
    "Boilerplate example count",
    "Repeated example structure count",
    "Weak fallback summary count",
    "DocC artifact row count",
    "Weak WWDC cue count",
    "Rows missing required curation metadata count",
)
LIMITATION_REASONS = {
    "article-without-per-topic-availability",
    "sphinx-docs-no-platform-table",
    "wwdc-session-not-api-reference",
    "github-repo-not-platform-reference",
    "no-platform-table-in-docc",
}
SWIFT_SIGNATURE_PREFIXES = (
    "+ ",
    "- ",
    "@",
    "actor ",
    "associatedtype ",
    "case ",
    "class ",
    "convenience(",
    "convenience init",
    "enum ",
    "func ",
    "init(",
    "init?",
    "init<",
    "let ",
    "macro ",
    "operator ",
    "protocol ",
    "static ",
    "static func ",
    "static let ",
    "static var ",
    "struct ",
    "subscript",
    "typealias ",
    "var ",
)


def _row_list(rows: Any) -> list[dict[str, Any]]:
    if isinstance(rows, dict):
        return [rows]
    if isinstance(rows, list):
        return [row for row in rows if isinstance(row, dict)]
    return []


def _example_rows(rows: Any) -> list[tuple[dict[str, Any], dict[str, Any]]]:
    examples: list[tuple[dict[str, Any], dict[str, Any]]] = []
    for row in _row_list(rows):
        for example in row.get("examples", []):
            if isinstance(example, dict):
                examples.append((row, example))
    return examples


def _compact_lower(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().lower()


def is_valid_non_python_symbol(symbol: str) -> bool:
    cleaned = str(symbol).strip()
    if not cleaned or len(cleaned) > 80 or re.search(r"\s", cleaned):
        return False
    if cleaned[0].isdigit():
        return False
    if "#" in cleaned:
        return False
    if re.fullmatch(r"[./<>!=+\-*%&|~?^]+(?:\([_:]+\))?", cleaned):
        return True
    if not re.search(r"[A-Za-z_]", cleaned):
        return False
    return bool(re.fullmatch(r"[`@A-Za-z_][`A-Za-z0-9_@.():<>!=+\-*%&|~?,\[\]]*", cleaned))


def is_valid_non_python_signature(signature: str) -> bool:
    cleaned = str(signature).strip()
    if not cleaned:
        return False
    if cleaned.startswith(("+ ", "- ")):
        return bool(re.match(r"^[+-]\s+[A-Za-z_][A-Za-z0-9_:]+", cleaned))
    if cleaned.startswith(("func ", "static func ")):
        rest = cleaned.split("func ", 1)[1].strip()
        name = rest.split("(", 1)[0].strip()
        return "(" in rest and bool(name) and is_valid_non_python_symbol(name)
    if cleaned.startswith(("var ", "let ", "static var ", "static let ")):
        return ":" in cleaned and bool(re.search(r"\b(var|let)\s+[A-Za-z_`][A-Za-z0-9_`.]*", cleaned))
    if cleaned.startswith(("init(", "init?", "init<", "convenience init", "convenience(")):
        return "(" in cleaned
    if cleaned.startswith("subscript"):
        return "(" in cleaned and ")" in cleaned
    if cleaned.startswith("static "):
        rest = cleaned.removeprefix("static ").strip()
        name = rest.split("(", 1)[0].strip()
        return "(" in rest and bool(name) and is_valid_non_python_symbol(name)
    if cleaned.startswith(("@",)):
        return bool(re.match(r"^@[A-Za-z_][A-Za-z0-9_]*(?:\(|$)", cleaned))
    for prefix in ("actor ", "associatedtype ", "case ", "class ", "enum ", "macro ", "operator ", "protocol ", "struct ", "typealias "):
        if cleaned.startswith(prefix):
            rest = cleaned.removeprefix(prefix).strip()
            name = re.split(r"[\s(:<]", rest, 1)[0]
            return is_valid_non_python_symbol(name)
    return False


def real_relationship_count(relationships: Any) -> int:
    if not isinstance(relationships, dict):
        return 0
    return sum(
        len(values)
        for key, values in relationships.items()
        if key != "no_relationship_reason" and isinstance(values, list)
    )


def is_synthetic_example(example: Any) -> bool:
    if not isinstance(example, dict):
        return True
    body = f"{example.get('title', '')} {example.get('summary', '')}"
    return any(phrase in body for phrase in SYNTHETIC_EXAMPLE_PHRASES)


def synthetic_example_count(row: dict[str, Any]) -> int:
    return sum(1 for example in row.get("examples", []) if is_synthetic_example(example))


def boilerplate_example_count(rows: Any) -> int:
    count = 0
    for _row, example in _example_rows(rows):
        body = json.dumps(example, sort_keys=True, ensure_ascii=False)
        if any(phrase in body for phrase in BOILERPLATE_EXAMPLE_PHRASES):
            count += 1
    return count


def normalized_example_structure(row: dict[str, Any], example: dict[str, Any]) -> str:
    summary = str(example.get("summary", ""))
    opening = re.split(r"(?<=[.!?])\s+|;\s+", summary, maxsplit=1)[0]
    opening = re.sub(r"https?://\S+", " <url> ", opening)
    opening = re.sub(r"\b\d+(?:\.\d+)?\b", " <number> ", opening)
    words = re.findall(r"`[^`]+`|<[^>]+>|[a-z0-9_.:()]+", _compact_lower(opening))
    return " ".join(words[:18])


def repeated_example_structure_count(rows: Any, *, threshold: int = 20) -> int:
    structures = Counter(
        structure
        for row, example in _example_rows(rows)
        if (structure := normalized_example_structure(row, example))
    )
    return sum(count for count in structures.values() if count >= threshold)


def weak_fallback_summary_count(rows: Any) -> int:
    count = 0
    for row in _row_list(rows):
        summary = _compact_lower(str(row.get("summary", "")))
        if any(phrase in summary for phrase in WEAK_FALLBACK_SUMMARY_PHRASES):
            count += 1
    return count


def media_only_anchor(row: dict[str, Any]) -> str:
    source_url = str(row.get("source_url", ""))
    fragment = urllib.parse.urlparse(source_url).fragment
    if fragment and MEDIA_ONLY_ANCHOR_RE.fullmatch(fragment):
        return fragment
    canonical_id = str(row.get("canonical_id", ""))
    match = re.search(r"(?:^|-)(figure|fig|image|media|video|listing|table)-\d+$", canonical_id, re.IGNORECASE)
    return match.group(0) if match else ""


def docc_artifact_row_count(rows: Any) -> int:
    count = 0
    for row in _row_list(rows):
        if row.get("source_family") != "apple-docc":
            continue
        title = str(row.get("title", ""))
        if DOCC_ARTIFACT_TITLE_RE.search(title) or media_only_anchor(row):
            count += 1
    return count


def _wwdc_records(wwdc: Any) -> list[dict[str, Any]]:
    if isinstance(wwdc, dict):
        sessions = wwdc.get("sessions", [])
        return [session for session in sessions if isinstance(session, dict)]
    if isinstance(wwdc, list):
        return [session for session in wwdc if isinstance(session, dict)]
    return []


def weak_wwdc_cue_count(wwdc: Any) -> int:
    count = 0
    for session in _wwdc_records(wwdc):
        body = json.dumps(session, sort_keys=True, ensure_ascii=False).lower()
        count += sum(1 for fragment in WEAK_WWDC_CUE_FRAGMENTS if fragment in body)
        for key in ("content_cues", "concepts"):
            for value in session.get(key, []) or []:
                if isinstance(value, str) and weak_wwdc_phrase(value):
                    count += 1
    return count


def weak_wwdc_phrase(value: str) -> bool:
    phrase = re.sub(r"\s+", " ", value.strip().lower())
    if not phrase:
        return False
    if phrase in {"app intents", "foundation models"}:
        return False
    if any(fragment in phrase for fragment in WEAK_WWDC_CUE_FRAGMENTS):
        return True
    words = phrase.split()
    if (
        phrase.startswith("session ")
        or phrase.endswith(" session")
        or re.search(r"\bsession\s+[a-z0-9]*session\b", phrase)
        or re.search(r"\b(?:await|response|responses|result|results|inside|init|new|create)\s+session\b", phrase)
    ):
        return True
    if any(word in words for word in {"xcuiapplication", "init", "inside", "count"}):
        return True
    if phrase in {"count model", "new session", "result session", "results session", "inside session result", "create new session new"}:
        return True
    return False


def example_missing_required_curation_metadata(example: Any) -> bool:
    if not isinstance(example, dict):
        return True
    curation_level = example.get("curation_level")
    if curation_level not in EXAMPLE_CURATION_LEVELS:
        return True
    verification_focus = example.get("verification_focus")
    if not isinstance(verification_focus, str) or not verification_focus.strip():
        return True
    specificity_terms = example.get("specificity_terms")
    if not isinstance(specificity_terms, list) or not 3 <= len(specificity_terms) <= 8:
        return True
    return any(not isinstance(term, str) or not term.strip() for term in specificity_terms)


def missing_example_curation_metadata_count(rows: Any) -> int:
    return sum(
        1
        for row in _row_list(rows)
        if any(example_missing_required_curation_metadata(example) for example in row.get("examples", []))
    )


def final_generated_content_counters(rows: Any, wwdc: Any | None = None) -> dict[str, int]:
    return {
        "Boilerplate example count": boilerplate_example_count(rows),
        "Repeated example structure count": repeated_example_structure_count(rows),
        "Weak fallback summary count": weak_fallback_summary_count(rows),
        "DocC artifact row count": docc_artifact_row_count(rows),
        "Weak WWDC cue count": weak_wwdc_cue_count(wwdc),
        "Rows missing required curation metadata count": missing_example_curation_metadata_count(rows),
    }


def generic_pitfall_count(row: dict[str, Any]) -> int:
    body = "\n".join(str(item) for item in row.get("pitfalls", []))
    return sum(1 for phrase in GENERIC_PITFALL_PHRASES if phrase in body)


def invalid_symbol_signature_count(row: dict[str, Any]) -> int:
    count = 0
    if row.get("source_family") == "python-apple-fm-sdk":
        for symbol in row.get("symbols", []):
            if not is_valid_python_symbol(str(symbol)):
                count += 1
        for signature in row.get("api_signatures", []):
            if not is_valid_python_signature(str(signature)):
                count += 1
        return count
    for symbol in row.get("symbols", []):
        if not is_valid_non_python_symbol(str(symbol)):
            count += 1
    for signature in row.get("api_signatures", []):
        if not is_valid_non_python_signature(str(signature)):
            count += 1
    return count


def hidden_partial_row_count(rows: list[dict[str, Any]]) -> int:
    return sum(1 for row in rows if "partial" in set(row.get("quality", {}).values()))


def verified_availability_limitation(row: dict[str, Any]) -> bool:
    evidence = row.get("availability_evidence", {})
    if (
        row.get("quality", {}).get("availability") == "limitation"
        and row.get("availability_status") in {"metadata-present", "beta-mentioned", "deprecated"}
        and row.get("source_limitations")
        and isinstance(evidence, dict)
        and evidence.get("status") in {"metadata-present", "beta-mentioned", "deprecated"}
        and bool(evidence.get("verified_at"))
    ):
        return True
    return (
        row.get("quality", {}).get("availability") == "limitation"
        and isinstance(evidence, dict)
        and evidence.get("status") == "verified-absent"
        and evidence.get("verified_absent_reason") in LIMITATION_REASONS
        and bool(evidence.get("verified_at"))
    )


def verified_relationship_limitation(row: dict[str, Any]) -> bool:
    return (
        row.get("quality", {}).get("relationships") == "limitation"
        and real_relationship_count(row.get("relationships", {})) == 0
        and bool(row.get("relationships", {}).get("no_relationship_reason"))
        and bool(row.get("relationship_evidence"))
    )


def verified_example_limitation(row: dict[str, Any]) -> bool:
    return (
        row.get("quality", {}).get("examples") == "limitation"
        and row.get("examples") == []
        and row.get("example_evidence") == []
    )


def verified_symbol_limitation(row: dict[str, Any]) -> bool:
    metadata = row.get("source_metadata", {})
    return (
        row.get("quality", {}).get("symbols") == "limitation"
        and isinstance(metadata, dict)
        and bool(
            metadata.get("symbol_limitation")
            or metadata.get("verified_no_symbol_reason")
            or metadata.get("parser_limitation")
        )
    )


def limitation_fields(row: dict[str, Any]) -> list[str]:
    quality = row.get("quality", {})
    if not isinstance(quality, dict):
        return []
    return [field for field, status in quality.items() if status == "limitation"]


def unresolved_limitation_fields(row: dict[str, Any]) -> list[str]:
    unresolved: list[str] = []
    for field in limitation_fields(row):
        if field == "availability" and not verified_availability_limitation(row):
            unresolved.append(field)
        elif field == "relationships" and not verified_relationship_limitation(row):
            unresolved.append(field)
        elif field == "examples" and not verified_example_limitation(row):
            unresolved.append(field)
        elif field == "symbols" and not verified_symbol_limitation(row):
            unresolved.append(field)
        elif field == "summary":
            unresolved.append(field)
    return unresolved


def row_has_failure(row: dict[str, Any]) -> bool:
    return "fail" in set(row.get("quality", {}).values())


def quality_blocker_count(row: dict[str, Any]) -> int:
    quality = row.get("quality", {})
    if not isinstance(quality, dict):
        return 1
    return sum(1 for value in quality.values() if value == "fail")


def row_is_keyword_bag(row: dict[str, Any]) -> bool:
    summary = str(row.get("summary", ""))
    return bool(
        re.match(
            r"^(maps|documents|covers)\s+[`A-Za-z0-9_.:/() -]+(?:,\s*[`A-Za-z0-9_.:/() -]+)+\.?$",
            summary,
            re.I,
        )
    )


def generic_content_count(row: dict[str, Any]) -> int:
    count = 0
    summary = str(row.get("summary", ""))
    if "metadata for" in summary.lower() or row_is_keyword_bag(row):
        count += 1
    if any(pattern.search(summary) for pattern in GENERIC_SUMMARY_PATTERNS):
        count += 1
    if row.get("availability") == "Availability absent in metadata.":
        count += 1
    if any(str(item).startswith("Use for ") for item in row.get("implementation_guidance", [])):
        count += 1
    count += generic_pitfall_count(row)
    count += synthetic_example_count(row)
    if "session cue" in json.dumps(row, sort_keys=True).lower():
        count += 1
    return count


def limitation_row_count(rows: list[dict[str, Any]]) -> int:
    return sum(1 for row in rows if limitation_fields(row))


def verified_limitation_row_count(rows: list[dict[str, Any]]) -> int:
    return sum(1 for row in rows if limitation_fields(row) and not unresolved_limitation_fields(row))


def unresolved_limitation_row_count(rows: list[dict[str, Any]]) -> int:
    return sum(1 for row in rows if unresolved_limitation_fields(row))


def overall_quality_status(
    *,
    rows: list[dict[str, Any]],
    audit_status: str,
    coverage_status: str,
    wwdc_quality_count: int,
    wwdc_session_count: int,
    crawl_error_count: int,
    final_content_counters: dict[str, int] | None = None,
) -> str:
    content_counters = final_content_counters or final_generated_content_counters(rows)
    blockers = (
        audit_status != "pass"
        or crawl_error_count > 0
        or any(row_has_failure(row) for row in rows)
        or sum(synthetic_example_count(row) for row in rows) > 0
        or sum(generic_pitfall_count(row) for row in rows) > 0
        or sum(generic_content_count(row) for row in rows) > 0
        or sum(invalid_symbol_signature_count(row) for row in rows) > 0
        or hidden_partial_row_count(rows) > 0
        or unresolved_limitation_row_count(rows) > 0
        or wwdc_quality_count != wwdc_session_count
        or any(value > 0 for value in content_counters.values())
    )
    if blockers:
        return "fail"
    if limitation_row_count(rows) or coverage_status != "pass":
        return "pass-with-limits"
    return "pass"
