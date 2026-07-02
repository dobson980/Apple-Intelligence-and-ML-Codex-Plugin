from __future__ import annotations

from typing import Any, Iterable

from ._records import now_iso, normalize_url


def _record_get(record: Any, key: str, default: Any = None) -> Any:
    if isinstance(record, dict):
        return record.get(key, default)
    return getattr(record, key, default)


def validate_coverage(
    expected_roots: Iterable[str],
    expected_topics: Iterable[str],
    records: Iterable[Any],
) -> dict[str, Any]:
    record_list = list(records)
    expected_root_set = {normalize_url(str(root)).rstrip("/") for root in expected_roots}
    expected_topic_set = {str(topic) for topic in expected_topics}

    discovered_roots: set[str] = set()
    covered_topics: set[str] = set()
    unassigned_topics: set[str] = set()
    for record in record_list:
        source_url = normalize_url(str(_record_get(record, "source_url", ""))).rstrip("/")
        source_root = normalize_url(str(_record_get(record, "source_root", source_url))).rstrip("/")
        if source_root:
            discovered_roots.add(source_root)
        for root in expected_root_set:
            if source_url == root or source_url.startswith(root + "/"):
                discovered_roots.add(root)
        canonical_id = _record_get(record, "canonical_id")
        if canonical_id:
            covered_topics.add(str(canonical_id))
            primary_skill = str(_record_get(record, "primary_skill") or "").strip()
            if not primary_skill or primary_skill == "unassigned":
                unassigned_topics.add(str(canonical_id))

    missing_roots = sorted(root for root in expected_root_set if root not in discovered_roots)
    missing_topics = sorted(topic for topic in expected_topic_set if topic not in covered_topics)
    status = "fail" if missing_roots or missing_topics or unassigned_topics else "pass"
    return {
        "status": status,
        "generated_at": now_iso(),
        "expected_roots": sorted(expected_root_set),
        "discovered_roots": sorted(discovered_roots),
        "expected_topics": sorted(expected_topic_set),
        "covered_topics": sorted(covered_topics),
        "missing_roots": missing_roots,
        "missing_topics": missing_topics,
        "unassigned_topics": sorted(unassigned_topics),
    }
