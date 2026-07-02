from __future__ import annotations

import re
from typing import Any

from ._records import compact_text, record_for_source, slugify


_STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "for",
    "in",
    "is",
    "of",
    "on",
    "or",
    "that",
    "the",
    "to",
    "with",
}


def _phrase_cues(text: str) -> list[str]:
    phrases: list[str] = []
    seen: set[str] = set()
    for chunk in re.split(r"[,.;:()\n]+", text.lower()):
        words = re.findall(r"[a-z][a-z0-9-]*", chunk)
        terms = [word for word in words if word not in _STOPWORDS and len(word) > 2]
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
