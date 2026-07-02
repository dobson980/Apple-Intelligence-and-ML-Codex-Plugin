from __future__ import annotations

from typing import Any


def _record_value(record: dict[str, Any], key: str, default: Any = "") -> Any:
    return record.get(key, default)


def _belongs_to_skill(record: dict[str, Any], skill_slug: str) -> bool:
    return _record_value(record, "primary_skill") == skill_slug or skill_slug in _record_value(record, "secondary_skills", [])


def _topic_line(record: dict[str, Any]) -> str:
    title = _record_value(record, "title", "Untitled")
    url = _record_value(record, "source_url", "")
    summary = _record_value(record, "summary", "")
    semantic_hash = str(_record_value(record, "semantic_hash", ""))[:12]
    hash_text = f" Hash: `{semantic_hash}`." if semantic_hash else ""
    return f"- [{title}]({url}) - {summary}{hash_text}"


def render_skill_reference(
    skill_slug: str,
    primary_records: list[dict[str, Any]],
    secondary_records: list[dict[str, Any]],
) -> str:
    primary = [record for record in primary_records if _belongs_to_skill(record, skill_slug)]
    related = [record for record in secondary_records if _belongs_to_skill(record, skill_slug)]
    lines = [
        f"# {skill_slug} Reference",
        "",
        "Generated from public-safe source metadata, links, hashes, and original summaries.",
        "",
        "## Primary Topics",
        "",
    ]
    lines.extend(_topic_line(record) for record in primary)
    if not primary:
        lines.append("- No primary topics are assigned.")
    lines.extend(["", "## Related Topics", ""])
    lines.extend(_topic_line(record) for record in related)
    if not related:
        lines.append("- No related topics are assigned.")
    lines.append("")
    return "\n".join(lines)
