from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TOPIC_INDEX = ROOT / "generated" / "apple-ai-ml-topic-index.jsonl"
WWDC_INDEX = ROOT / "generated" / "wwdc-extraction-index.jsonl"
WWDC_SOURCES = ROOT / "sources" / "wwdc-sources.json"
SOURCE_QUALITY_REPORT = ROOT / "generated" / "source-quality-report.md"

REQUIRED_QUALITY_KEYS = {"summary", "availability", "examples", "relationships", "symbols"}
ALLOWED_QUALITY = {"pass", "limitation", "fail"}
ALLOWED_AVAILABILITY_REASONS = {
    "no-platform-table-in-docc",
    "article-without-per-topic-availability",
    "sphinx-docs-no-platform-table",
    "wwdc-session-not-api-reference",
    "github-repo-not-platform-reference",
}
PHASE5_SYNTHETIC_PHRASES = (
    "Build a focused workflow around",
    "Build the smallest SDK workflow",
    "Prototype the smallest feature path around",
    "Treat platform availability as unknown until Apple publishes platform metadata or prose for this topic.",
)
LOW_VALUE_WWDC_PATTERNS = [
    "good morning",
    "welcome",
    "my name",
    "matt work",
    "prompt prompt",
    "translate the session",
    "session cue",
    "evangelist",
]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def topic_rows() -> list[dict[str, Any]]:
    return read_jsonl(TOPIC_INDEX)


def real_relationship_count(row: dict[str, Any]) -> int:
    return sum(
        len(values)
        for key, values in row.get("relationships", {}).items()
        if key != "no_relationship_reason" and isinstance(values, list)
    )


def rows_for_skill(rows: list[dict[str, Any]], slug: str) -> list[dict[str, Any]]:
    return [
        row
        for row in rows
        if row.get("primary_skill") == slug or slug in row.get("secondary_skills", [])
    ]


def test_phase6_rows_carry_source_evidence_and_limitation_quality_status() -> None:
    rows = topic_rows()

    assert {row.get("schema_version") for row in rows} == {4}
    for row in rows:
        assert row.get("summary_evidence"), f"{row['canonical_id']} missing summary evidence"
        availability_evidence = row.get("availability_evidence")
        assert isinstance(availability_evidence, dict), f"{row['canonical_id']} missing availability evidence"
        assert availability_evidence.get("status") in {
            "metadata-present",
            "inherited",
            "verified-absent",
            "beta-mentioned",
            "deprecated",
        }
        assert isinstance(row.get("relationship_evidence"), list), f"{row['canonical_id']} missing relationship evidence"
        quality = row.get("quality")
        assert isinstance(quality, dict), f"{row['canonical_id']} missing quality block"
        assert set(quality) == REQUIRED_QUALITY_KEYS
        assert set(quality.values()) <= ALLOWED_QUALITY
        assert "partial" not in quality.values()


def test_phase6_verified_missing_availability_is_limitations_not_coverage() -> None:
    rows = topic_rows()
    missing = [row for row in rows if row.get("availability_status") == "not-published-in-source"]

    assert missing, "test fixture should include verified missing availability rows"
    for row in missing:
        evidence = row.get("availability_evidence", {})
        assert evidence.get("status") == "verified-absent"
        assert set(evidence.get("source_fields", [])), f"{row['canonical_id']} missing source fields"
        assert evidence.get("verified_absent_reason") in ALLOWED_AVAILABILITY_REASONS
        assert evidence.get("verified_at"), f"{row['canonical_id']} missing verification timestamp"
        assert row.get("quality", {}).get("availability") == "limitation"


def test_phase6_examples_are_source_backed_or_explicit_limitations() -> None:
    rows = topic_rows()
    examples = [example for row in rows for example in row.get("examples", [])]
    limitation_rows = [row for row in rows if row.get("quality", {}).get("examples") == "limitation"]

    assert limitation_rows, "fixture should expose rows without source-backed examples as limitations"
    for row in rows:
        for example in row.get("examples", []):
            body = f"{example.get('title', '')} {example.get('summary', '')}"
            assert not any(phrase in body for phrase in PHASE5_SYNTHETIC_PHRASES)
        if row.get("quality", {}).get("examples") == "pass":
            assert row.get("example_evidence"), row["canonical_id"]
            for item in row["example_evidence"]:
                assert item.get("public_safe") is True
                assert item.get("derived_from") in {
                    "docc-article-discussion",
                    "docc-resource-link",
                    "python-sdk-sphinx-page",
                    "reviewed-python-sdk-playbook",
                    "wwdc-public-safe-distillation",
                    "reviewed-skill-playbook",
                }
        else:
            assert row.get("examples") == []
            assert row.get("example_evidence") == []
    if not examples:
        assert all(row.get("quality", {}).get("examples") == "limitation" for row in rows)


def test_phase6_wwdc_rows_use_play_urls_and_non_generic_summaries() -> None:
    wwdc_rows = [row for row in topic_rows() if row.get("kind") == "wwdc-session"]

    assert wwdc_rows
    for row in wwdc_rows:
        assert row["source_url"].startswith("https://developer.apple.com/videos/play/wwdc2026/"), row["source_url"]
        assert "/videos/play/wwdc2026/" in row["source_url"], row["canonical_id"]
        summary = row.get("summary", "")
        assert " to connect " not in summary.lower(), row["canonical_id"]
        assert " implementation decisions " not in summary.lower(), row["canonical_id"]


def test_phase6_relationship_limitations_are_evidenced() -> None:
    rows = topic_rows()
    placeholder_only = [
        row
        for row in rows
        if row.get("relationships")
        and real_relationship_count(row) == 0
        and row.get("relationships", {}).get("no_relationship_reason")
    ]

    assert placeholder_only, "fixture should include verified relationship limitations"
    for row in placeholder_only:
        assert row.get("quality", {}).get("relationships") == "limitation", row["canonical_id"]
        assert row.get("relationship_evidence"), row["canonical_id"]


def test_phase6_python_sdk_rows_expose_reviewed_api_symbols_or_verified_limits() -> None:
    rows = rows_for_skill(topic_rows(), "python-apple-fm-sdk")
    assert rows, "Python SDK source rows are required"

    combined = " ".join(
        " ".join(row.get("symbols", []) + row.get("api_signatures", []) + [row.get("summary", "")]).lower()
        for row in rows
    )
    for term in ["session", "stream", "guided", "tool", "attachment", "evaluation", "cli"]:
        assert term in combined

    invalid_patterns = [r"\bclass in\(", r"\bclass Cat\(", r"\bclass apple_fm_sdk\(", r"respond\(\""]
    for row in rows:
        payload = json.dumps(row.get("symbols", []) + row.get("api_signatures", []))
        assert not any(re.search(pattern, payload) for pattern in invalid_patterns), row["canonical_id"]
        limitation = row.get("source_metadata", {}).get("symbol_limitation") or row.get("quality", {}).get("symbols") == "limitation"
        assert row.get("symbols") or row.get("api_signatures") or limitation, row["canonical_id"]


def test_phase6_wwdc_sessions_are_curated_public_safe_distillations() -> None:
    manifest = read_json(WWDC_SOURCES)
    rows = read_jsonl(WWDC_INDEX)

    assert len(manifest["sessions"]) == 28
    assert len(rows) == len(manifest["sessions"])
    effective_owners = Counter()
    for session in manifest["sessions"]:
        effective_owners[session.get("owning_skill")] += 1
        for secondary in session.get("secondary_skills", []):
            effective_owners[secondary] += 1
    assert effective_owners["foundation-models"] >= 1
    assert effective_owners["core-ml"] >= 1
    for session in manifest["sessions"]:
        body = json.dumps(session, sort_keys=True).lower()
        assert not any(pattern in body for pattern in LOW_VALUE_WWDC_PATTERNS), session.get("session_title")
        assert session.get("owning_skill")
        assert isinstance(session.get("secondary_skills"), list)
        assert session.get("resource_links"), session.get("session_title")
        assert session.get("apis_or_symbols"), session.get("session_title")
        assert session.get("concepts"), session.get("session_title")
        assert 3 <= len(session.get("takeaways", [])) <= 8, session.get("session_title")
        assert session.get("public_safe_workflows"), session.get("session_title")
        if session.get("example_language") not in {None, "", "none"}:
            assert session.get("public_safe_code_examples"), session.get("session_title")
        assert "digest_hash" in session or "public_safe_digest_hash" in session
        assert "os_relevance" in session
        assert "transcript" not in session.get("transcript_summary", "").lower()


def test_phase6_reports_pass_with_limits_and_public_safety_passes() -> None:
    from apple_ai_ml_plugin_pipeline.reports import public_safety_audit

    report = SOURCE_QUALITY_REPORT.read_text(encoding="utf-8")
    for label in [
        "Overall quality status: pass-with-limits",
        "Real examples count:",
        "Synthetic/template examples count: 0",
        "Generic pitfalls count: 0",
        "Invalid symbol/signature count: 0",
        "Hidden partial rows count: 0",
        "Verified limitation rows count:",
        "Unresolved limitation rows count: 0",
        "Per-skill blockers",
        "Top rows needing human audit",
    ]:
        assert label in report
    assert "Missing-data count" not in report

    audit = public_safety_audit()
    assert audit["status"] == "pass"
    assert audit["raw_apple_docs_committed"] is False
    assert audit["raw_wwdc_transcripts_committed"] is False
    assert audit["apple_images_committed"] is False
    assert audit["large_copied_sample_blocks"] is False
    assert audit["secret_patterns_found"] is False
    assert audit["forbidden_findings"] == []
