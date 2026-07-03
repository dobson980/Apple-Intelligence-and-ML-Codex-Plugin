from __future__ import annotations

import re
from typing import Any

from . import pipeline_state as state
from .io_utils import compact_text, dedupe_strings, fragment_text, public_content_text, source_discussion_text

def source_platform_entries(source_bits: dict[str, Any]) -> list[dict[str, Any]]:
    platforms = source_bits.get("platforms")
    if not isinstance(platforms, list):
        metadata = source_bits.get("metadata")
        if isinstance(metadata, dict):
            platforms = metadata.get("platforms")
    return platforms if isinstance(platforms, list) else []


PLATFORM_NORMALIZATION = {
    "ios": "iOS",
    "ipados": "iPadOS",
    "macos": "macOS",
    "tvos": "tvOS",
    "watchos": "watchOS",
    "visionos": "visionOS",
    "xcode": "Xcode",
    "swift": "Swift",
    "mac catalyst": "Mac Catalyst",
}


def normalize_platform_name(name: str) -> str:
    cleaned = compact_text(name).replace("OSX", "macOS")
    return PLATFORM_NORMALIZATION.get(cleaned.lower(), cleaned)


def availability_text(source_bits: dict[str, Any]) -> str:
    metadata = source_bits.get("metadata")
    metadata_text = ""
    if isinstance(metadata, dict):
        metadata_text = " ".join(
            str(metadata.get(key, ""))
            for key in ("title", "roleHeading", "symbolKind")
            if metadata.get(key)
        )
    return compact_text(
        " ".join(
            part
            for part in [
                fragment_text(source_bits.get("abstract")),
                source_discussion_text(source_bits),
                metadata_text,
            ]
            if part
        )
    )


def parse_prose_availability(text: str) -> tuple[list[str], dict[str, str], list[str]]:
    if not has_explicit_availability_context(text):
        return [], {}, []
    found: list[str] = []
    introduced: dict[str, str] = {}
    limitations: list[str] = []
    pattern = re.compile(r"\b(iPadOS|iOS|macOS|tvOS|watchOS|visionOS|Xcode|Swift)\s*(\d+(?:\.\d+)*)?", re.IGNORECASE)
    for match in pattern.finditer(text):
        platform = normalize_platform_name(match.group(1))
        version = match.group(2)
        if platform not in found:
            found.append(platform)
        if version:
            introduced[platform] = version
        elif "platform-present-without-version" not in limitations:
            limitations.append("platform-present-without-version")
    if found:
        limitations.insert(0, "availability-mentioned-only-in-prose")
    return found, introduced, limitations


def has_explicit_availability_context(text: str) -> bool:
    if not text:
        return False
    availability_terms = re.search(
        r"\b(available|availability|introduced|deprecated|deprecates|requires|requirement|"
        r"supported|supports|unavailable|beta|version|versions|platform|platforms)\b",
        text,
        re.IGNORECASE,
    )
    platform_with_version = re.search(
        r"\b(iPadOS|iOS|macOS|tvOS|watchOS|visionOS|Xcode|Swift)\s+\d+(?:\.\d+)*\b",
        text,
        re.IGNORECASE,
    )
    return bool(availability_terms and re.search(r"\b(iPadOS|iOS|macOS|tvOS|watchOS|visionOS|Xcode|Swift)\b", text, re.IGNORECASE)) or bool(platform_with_version)


def missing_availability_reason(source_bits: Any) -> str:
    if not isinstance(source_bits, dict):
        return "article-without-per-topic-availability"
    url = str(source_bits.get("url") or source_bits.get("source_url") or "").lower()
    source_family = str(source_bits.get("source_family") or source_bits.get("source_metadata", {}).get("source_family", "")).lower()
    kind = str(source_bits.get("kind") or source_bits.get("role") or source_bits.get("metadata", {}).get("role") or "").lower()
    if "python-apple-fm-sdk" in url or source_family == "python-apple-fm-sdk":
        return "sphinx-docs-no-platform-table"
    if "developer.apple.com/videos" in url or kind == "wwdc-session" or source_family == "wwdc":
        return "wwdc-session-not-api-reference"
    if "github.com" in url:
        return "github-repo-not-platform-reference"
    if kind in {"article", "collection", "tutorial", "sample-code"}:
        return "article-without-per-topic-availability"
    return "no-platform-table-in-docc"


def availability_source_fields(source_bits: Any, present: bool = False) -> list[str]:
    fields: list[str] = []
    if isinstance(source_bits, dict):
        if source_bits.get("platforms"):
            fields.append("platforms")
        metadata = source_bits.get("metadata")
        if isinstance(metadata, dict) and metadata.get("platforms"):
            fields.append("metadata.platforms")
        if source_bits.get("variants"):
            fields.append("variants")
        if present and fields:
            return dedupe_strings(fields)
        if availability_text(source_bits):
            fields.append("abstract/discussion")
        if source_bits.get("fragments"):
            fields.append("fragments")
    if fields:
        return dedupe_strings(fields)
    if present:
        return ["source availability text"]
    return ["metadata.platforms", "platforms", "variants", "abstract/discussion", "fragments"]


def availability_evidence(
    status: str,
    source_fields: list[str],
    reason: str | None = None,
) -> dict[str, Any]:
    evidence_status = "verified-absent" if status == "not-published-in-source" else status
    return {
        "status": evidence_status,
        "source_fields": source_fields,
        "verified_absent_reason": reason or "",
        "verified_at": state.VERIFIED_AT,
    }


def availability_details(source_bits: Any) -> dict[str, Any]:
    missing_reason = missing_availability_reason(source_bits)
    details: dict[str, Any] = {
        "availability": state.VERIFIED_MISSING_AVAILABILITY,
        "availability_status": "not-published-in-source",
        "platforms": [],
        "introduced": {},
        "deprecated": {},
        "beta": False,
        "source_limitations": ["availability-not-present-in-source"],
        "availability_evidence": availability_evidence(
            "not-published-in-source",
            availability_source_fields(source_bits),
            missing_reason,
        ),
    }
    if not isinstance(source_bits, dict):
        return details
    platforms = source_platform_entries(source_bits)
    source_text = availability_text(source_bits)
    source_beta = bool(source_bits.get("beta"))
    if not platforms:
        prose_platforms, prose_introduced, prose_limitations = parse_prose_availability(source_text)
        if not prose_platforms:
            if source_beta or re.search(r"\bbeta\b", source_text, re.IGNORECASE):
                return {
                    "availability": "Beta availability is mentioned, but no platform version is published in the captured source.",
                    "availability_status": "beta-mentioned",
                    "platforms": [],
                    "introduced": {},
                    "deprecated": {},
                    "beta": True,
                    "source_limitations": ["beta-without-version"],
                    "availability_evidence": availability_evidence(
                        "beta-mentioned",
                        availability_source_fields(source_bits, present=True),
                    ),
                }
            return details
        status = "beta-mentioned" if re.search(r"\bbeta\b", source_text, re.IGNORECASE) else "metadata-present"
        return {
            "availability": "Availability mentioned in source prose: " + ", ".join(
                f"{platform} {prose_introduced[platform]}" if platform in prose_introduced else platform
                for platform in prose_platforms
            ) + ".",
            "availability_status": status,
            "platforms": prose_platforms,
            "introduced": prose_introduced,
            "deprecated": {},
            "beta": status == "beta-mentioned",
            "source_limitations": prose_limitations,
            "availability_evidence": availability_evidence(
                status,
                availability_source_fields(source_bits, present=True),
            ),
        }

    names: list[str] = []
    introduced: dict[str, str] = {}
    deprecated: dict[str, str] = {}
    beta = source_beta
    limitations: list[str] = []
    for item in platforms:
        if not isinstance(item, dict):
            continue
        name = normalize_platform_name(str(item.get("name") or item.get("platform") or "").strip())
        if not name:
            continue
        names.append(name)
        introduced_at = item.get("introducedAt") or item.get("introduced")
        deprecated_at = item.get("deprecatedAt") or item.get("deprecated")
        if introduced_at:
            introduced[name] = str(introduced_at)
        else:
            limitations.append("platform-present-without-version")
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
        "source_limitations": sorted(set(limitations)),
        "availability_evidence": availability_evidence(
            status,
            availability_source_fields(source_bits, present=True),
        ),
    }


def availability_note(source_bits: Any) -> str:
    return str(availability_details(source_bits)["availability"])
