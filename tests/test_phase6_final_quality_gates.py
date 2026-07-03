from __future__ import annotations

import json
import keyword
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOPIC_INDEX = ROOT / "generated" / "apple-ai-ml-topic-index.jsonl"
AVAILABILITY_INDEX = ROOT / "generated" / "apple-ai-ml-availability.jsonl"
SOURCE_QUALITY_REPORT = ROOT / "generated" / "source-quality-report.md"
SCHEMA = ROOT / "schemas" / "topic-record.schema.json"
CORE = ROOT / "src" / "apple_ai_ml_plugin_pipeline" / "_core.py"

QUALITY_FIELDS = {"summary", "availability", "examples", "relationships", "symbols"}
QUALITY_VALUES = {"pass", "limitation", "fail"}
LIMITATION_REASONS = {
    "article-without-per-topic-availability",
    "sphinx-docs-no-platform-table",
    "wwdc-session-not-api-reference",
    "github-repo-not-platform-reference",
    "no-platform-table-in-docc",
}
PHASE5_SYNTHETIC_PHRASES = (
    "Build a focused workflow around",
    "Build the smallest SDK workflow",
    "Prototype the smallest feature path around",
    "supports Foundation Models implementation decisions involving",
    "supports Python Apple FM SDK implementation decisions involving",
    "supports Core ML implementation decisions involving",
    "Treat platform availability as unknown until Apple publishes platform metadata or prose for this topic.",
    "Treat platform availability as unknown unless the source publishes platform metadata.",
)
INVALID_PYTHON_SIGNATURES = {
    "evaluate(fixtures)",
    "fm async",
    "fm class",
    "fm from",
    "fm import",
}


def read_jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def rows() -> list[dict[str, object]]:
    return read_jsonl(TOPIC_INDEX)


def real_relationship_count(row: dict[str, object]) -> int:
    relationships = row.get("relationships", {})
    if not isinstance(relationships, dict):
        return 0
    return sum(
        len(values)
        for key, values in relationships.items()
        if key != "no_relationship_reason" and isinstance(values, list)
    )


def test_phase6_schema_v5_uses_explicit_limitation_not_partial() -> None:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))

    assert schema["properties"]["schema_version"]["const"] == 5
    assert schema["$defs"]["qualityStatus"]["enum"] == ["pass", "limitation", "fail"]

    topic_rows = rows()
    assert {row.get("schema_version") for row in topic_rows} == {5}
    for row in topic_rows:
        quality = row.get("quality")
        assert isinstance(quality, dict), row.get("canonical_id")
        assert set(quality) == QUALITY_FIELDS, row.get("canonical_id")
        assert set(quality.values()) <= QUALITY_VALUES, row.get("canonical_id")
        assert "partial" not in quality.values(), row.get("canonical_id")


def test_phase6_verified_absences_are_limitations_with_evidence_not_coverage() -> None:
    topic_rows = rows()
    missing_availability = [row for row in topic_rows if row.get("availability_status") == "not-published-in-source"]
    relationship_limitations = [row for row in topic_rows if real_relationship_count(row) == 0]
    example_limitations = [
        row
        for row in topic_rows
        if row.get("quality", {}).get("examples") == "limitation"
    ]

    assert missing_availability, "fixture should include source-verified missing availability"
    assert relationship_limitations, "fixture should include rows without source-published relationships"
    assert example_limitations, "fixture should include rows without source-backed examples"

    for row in missing_availability:
        evidence = row.get("availability_evidence", {})
        assert row.get("quality", {}).get("availability") == "limitation", row.get("canonical_id")
        assert isinstance(evidence, dict), row.get("canonical_id")
        assert evidence.get("status") == "verified-absent", row.get("canonical_id")
        assert evidence.get("verified_absent_reason") in LIMITATION_REASONS, row.get("canonical_id")
        assert evidence.get("verified_at"), row.get("canonical_id")

    for row in relationship_limitations:
        assert row.get("quality", {}).get("relationships") == "limitation", row.get("canonical_id")
        assert row.get("relationships", {}).get("no_relationship_reason"), row.get("canonical_id")
        assert row.get("relationship_evidence"), row.get("canonical_id")

    for row in example_limitations:
        assert row.get("examples") == [], row.get("canonical_id")
        assert row.get("example_evidence") == [], row.get("canonical_id")


def test_phase6_reports_pass_with_limits_and_required_counters() -> None:
    report = SOURCE_QUALITY_REPORT.read_text(encoding="utf-8")
    required_labels = [
        "Overall quality status: pass-with-limits",
        "Synthetic/template examples count:",
        "Generic pitfalls count:",
        "Generic content count: 0",
        "Invalid symbol/signature count:",
        "Hidden partial rows count: 0",
        "Verified limitation rows count:",
        "Unresolved limitation rows count: 0",
        "Verified missing availability count:",
        "No-relationship limitation rows count:",
        "Example limitation rows count:",
    ]
    for label in required_labels:
        assert label in report

    assert "Overall quality status: pass\n" not in report
    assert "Fallback/template examples count:" not in report
    assert "Missing-data count" not in report


def test_phase6_generated_rows_do_not_contain_phase5_synthetic_phrases() -> None:
    combined = "\n".join(
        [
            TOPIC_INDEX.read_text(encoding="utf-8"),
            AVAILABILITY_INDEX.read_text(encoding="utf-8"),
            SOURCE_QUALITY_REPORT.read_text(encoding="utf-8"),
            "\n".join(
                path.read_text(encoding="utf-8")
                for path in sorted((ROOT / "skills").glob("*/references/index.md"))
            ),
        ]
    )
    for phrase in PHASE5_SYNTHETIC_PHRASES:
        assert phrase not in combined


def test_phase6_beta_without_versions_are_limitations_not_availability_passes() -> None:
    offenders = [
        row.get("canonical_id")
        for row in rows()
        if row.get("availability_status") == "beta-mentioned"
        and row.get("source_limitations")
        and row.get("quality", {}).get("availability") == "pass"
    ]
    assert offenders == []


def test_phase6_generated_python_sdk_rows_do_not_expose_invalid_signatures() -> None:
    offenders = []
    for row in rows():
        if row.get("source_family") != "python-apple-fm-sdk":
            continue
        signatures = set(row.get("api_signatures", []))
        bad = sorted(signature for signature in signatures if signature in INVALID_PYTHON_SIGNATURES)
        bad.extend(
            signature
            for signature in signatures
            if signature.startswith("async for ")
            or signature == "evaluate(fixtures)"
            or "stream_response(prompt, generating=" in signature
            or signature.startswith("respond(\"")
        )
        if bad:
            offenders.append((row.get("canonical_id"), bad))
    assert offenders == []


def test_phase6_python_sdk_extraction_rejects_invalid_symbols_and_signatures() -> None:
    from apple_ai_ml_plugin_pipeline.source_normalization import sphinx_api_metadata

    html = """
    <html>
      <body>
        <h1>Fake SDK page</h1>
        <p>class in()</p>
        <p>class Cat()</p>
        <p>class apple_fm_sdk()</p>
        <p>respond("Return a meal plan")</p>
        <dl class="py class"><dt>class apple_fm_sdk.LanguageModelSession(model=None)</dt></dl>
        <dl class="py function"><dt>apple_fm_sdk.guided_generation(prompt, schema)</dt></dl>
        <pre>fm run --model local --prompt "hello"</pre>
      </body>
    </html>
    """
    metadata = sphinx_api_metadata("https://apple.github.io/python-apple-fm-sdk/api/session.html", "Session", html)
    symbols = set(metadata["sphinx_symbols"])
    signatures = set(metadata["sphinx_signatures"])

    assert not symbols.intersection(set(keyword.kwlist))
    assert "Cat" not in symbols
    assert "apple_fm_sdk" not in symbols
    assert "class in()" not in signatures
    assert "class Cat()" not in signatures
    assert "class apple_fm_sdk()" not in signatures
    assert 'respond("Return a meal plan")' not in signatures
    assert not any(signature.startswith("async for ") for signature in signatures)
    assert not any("stream_response" in signature and "generating=" in signature for signature in signatures)
    assert "LanguageModelSession" in symbols
    assert any("LanguageModelSession" in signature for signature in signatures)
    assert "guided_generation" in symbols
    assert any("guided_generation" in signature for signature in signatures)
    assert "fm run" in signatures


def test_phase6_invalid_symbol_signature_gate_rejects_plausible_garbage() -> None:
    from apple_ai_ml_plugin_pipeline.quality_gates import invalid_symbol_signature_count
    from apple_ai_ml_plugin_pipeline.source_normalization import is_valid_python_signature, is_valid_python_symbol

    assert invalid_symbol_signature_count(
        {"source_family": "apple-docc", "symbols": ["Not@Swift#Symbol", "123"], "api_signatures": ["func )"]}
    ) == 3
    assert not is_valid_python_symbol("TotallyFakePythonSymbol")
    assert not is_valid_python_signature("TotallyFakePythonSymbol(")
    assert not is_valid_python_signature("evaluate(fixtures)")


def test_phase6_summary_limitations_are_unresolved_blockers() -> None:
    from apple_ai_ml_plugin_pipeline.quality_gates import unresolved_limitation_fields

    row = {"quality": {"summary": "limitation"}}
    assert unresolved_limitation_fields(row) == ["summary"]


def test_phase6_core_is_only_a_compatibility_wrapper() -> None:
    source = CORE.read_text(encoding="utf-8")
    assert len(source.splitlines()) <= 260
    assert "def quality_for_row_parts" not in source
    assert "def availability_details" not in source
    assert "def examples_for" not in source
    assert "def write_source_quality_report" not in source
