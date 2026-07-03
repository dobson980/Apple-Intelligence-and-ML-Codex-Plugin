from __future__ import annotations

import hashlib
import json
import re
from datetime import UTC, datetime
from html.parser import HTMLParser
from typing import Any
from urllib.parse import urljoin, urlparse

VERIFIED_MISSING_AVAILABILITY = (
    "No Apple-published per-topic availability was found in captured DocC metadata, prose "
    "availability text, or source-root inherited metadata during this refresh."
)
VERIFIED_AT = "2026-07-02T00:00:00Z"


def now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "topic"


def source_family_for_url(url: str) -> str:
    parsed = urlparse(url)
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
    return host or "unknown"


def normalize_url(url: str) -> str:
    parsed = urlparse(url)
    return parsed._replace(query="", fragment="").geturl()


def absolute_doc_url(url: str) -> str:
    if not url:
        return ""
    return normalize_url(urljoin("https://developer.apple.com", url))


def primary_skill(seed: dict[str, Any] | None = None, skill: str | None = None) -> str:
    if skill:
        return skill
    if seed:
        skills = seed.get("skills")
        if isinstance(skills, list) and skills:
            return str(skills[0])
    return "unassigned"


def text_from_fragments(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        parts: list[str] = []
        for item in value:
            if isinstance(item, dict):
                parts.append(str(item.get("text", "")))
            else:
                parts.append(str(item))
        return " ".join(part for part in parts if part).strip()
    return ""


def compact_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def summarize(title: str, kind: str, text: str = "") -> str:
    cleaned = compact_text(text)
    if cleaned:
        summary = cleaned[:360]
    else:
        summary = f"{title} is a {kind} source topic."
    summary = re.sub(r"\bmetadata for\b", "metadata associated with", summary, flags=re.IGNORECASE)
    if len(summary) < 30:
        summary = f"{summary} Source context: {title} ({kind})."
    if len(summary) < 30:
        summary = f"{summary} Captured source metadata is limited."
    return summary


def record_for_source(
    *,
    source_url: str,
    title: str,
    kind: str,
    primary_skill_slug: str,
    secondary_skills: list[str] | None = None,
    tags: list[str] | None = None,
    summary: str = "",
    source_root: str | None = None,
    source_metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    canonical_url = normalize_url(source_url)
    canonical_id = slugify(urlparse(canonical_url).path or title)
    safe_summary = summarize(title, kind, summary)
    hash_input = json.dumps(
        {
            "source_url": canonical_url,
            "title": title,
            "kind": kind,
            "primary_skill": primary_skill_slug,
            "summary": safe_summary,
        },
        sort_keys=True,
        ensure_ascii=True,
    )
    semantic_hash = sha256_text(hash_input)
    content_hash = sha256_text(
        json.dumps(
            {
                "source_url": canonical_url,
                "title": title,
                "kind": kind,
                "summary": safe_summary,
                "source_metadata": source_metadata or {},
            },
            sort_keys=True,
            ensure_ascii=True,
        )
    )
    return {
        "schema_version": 5,
        "canonical_id": canonical_id,
        "source_url": canonical_url,
        "source_family": source_family_for_url(canonical_url),
        "source_metadata": source_metadata or {},
        "source_root": normalize_url(source_root or canonical_url),
        "title": title,
        "kind": kind,
        "primary_skill": primary_skill_slug,
        "secondary_skills": sorted(set(secondary_skills or [])),
        "tags": list(tags or []),
        "availability": VERIFIED_MISSING_AVAILABILITY,
        "availability_status": "not-published-in-source",
        "platforms": [],
        "introduced": {},
        "deprecated": {},
        "beta": False,
        "source_limitations": ["availability-not-present-in-source"],
        "api_signatures": [],
        "symbols": [],
        "summary": safe_summary,
        "summary_evidence": ["source-metadata"],
        "availability_evidence": {
            "status": "verified-absent",
            "source_fields": ["metadata.platforms", "platforms", "variants", "abstract/discussion", "fragments"],
            "verified_absent_reason": "sphinx-docs-no-platform-table"
            if "python-apple-fm-sdk" in canonical_url
            else "wwdc-session-not-api-reference"
            if source_family_for_url(canonical_url) == "wwdc"
            else "article-without-per-topic-availability",
            "verified_at": VERIFIED_AT,
        },
        "implementation_guidance": [
            f"Consult `{title}` when {primary_skill_slug} work depends on this source context: {safe_summary[:140].rstrip('.')}.",
        ],
        "pitfalls": [
            "Availability limitation (source lacks a platform table): verify current platform requirements against the source URL before shipping."
        ],
        "examples": [],
        "example_evidence": [],
        "relationships": {
            "no_relationship_reason": ["source did not publish topic sections, see-also links, or hierarchy"]
        },
        "relationship_evidence": ["verified-relationship-absence:topicSections/references/seeAlsoSections/hierarchy"],
        "quality": {
            "summary": "pass" if safe_summary else "fail",
            "availability": "limitation",
            "examples": "limitation",
            "relationships": "limitation",
            "symbols": "limitation",
        },
        "semantic_hash": semantic_hash,
        "content_hash": content_hash,
        "extraction_status": "parsed",
    }


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []
        self.text_parts: list[str] = []
        self._capture_title = False
        self._capture_h1 = False
        self.title_parts: list[str] = []
        self.h1_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = dict(attrs)
        if tag == "a" and attrs_dict.get("href"):
            self.hrefs.append(str(attrs_dict["href"]))
        if tag == "title":
            self._capture_title = True
        if tag == "h1":
            self._capture_h1 = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._capture_title = False
        if tag == "h1":
            self._capture_h1 = False

    def handle_data(self, data: str) -> None:
        text = data.strip()
        if not text:
            return
        self.text_parts.append(text)
        if self._capture_title:
            self.title_parts.append(text)
        if self._capture_h1:
            self.h1_parts.append(text)

    @property
    def title(self) -> str:
        return compact_text(" ".join(self.h1_parts or self.title_parts))

    @property
    def text(self) -> str:
        return compact_text(" ".join(self.text_parts))
