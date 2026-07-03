from __future__ import annotations

import json
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TOPIC_INDEX = ROOT / "generated" / "apple-ai-ml-topic-index.jsonl"
WWDC_INDEX = ROOT / "generated" / "wwdc-extraction-index.jsonl"
WWDC_SOURCES = ROOT / "sources" / "wwdc-sources.json"
SOURCE_QUALITY_REPORT = ROOT / "generated" / "source-quality-report.md"
SCHEMA = ROOT / "schemas" / "topic-record.schema.json"
SRC = ROOT / "src" / "apple_ai_ml_plugin_pipeline"
LEGACY_CORE = SRC / "_legacy_core.py"
REVIEW_MD = ROOT / "docs" / "reviews" / "phase-7-final-audit.md"
REVIEW_JSON = ROOT / "generated" / "phase-7-review-report.json"

EXAMPLE_KINDS = {
    "doc-workflow",
    "api-smoke-test",
    "sdk-script",
    "wwdc-distillation",
    "playbook-pattern",
    "sample-link-workflow",
}
DERIVED_FROM = {
    "docc-article-discussion",
    "docc-resource-link",
    "python-sdk-sphinx-page",
    "reviewed-python-sdk-playbook",
    "wwdc-public-safe-distillation",
    "reviewed-skill-playbook",
}
CURATION_LEVELS = {"manual", "framework-recipe", "wwdc-curated", "python-sdk-curated"}
MIN_REAL_EXAMPLES_BY_SKILL = {
    "foundation-models": 30,
    "core-ml": 25,
    "core-ai": 12,
    "python-apple-fm-sdk": 15,
    "app-intents-apple-intelligence": 20,
    "visual-intelligence": 10,
    "evaluations": 10,
    "app-intents-testing": 6,
    "music-understanding": 5,
    "apple-ai-media-vision": 8,
    "image-playground": 5,
    "core-spotlight-llm-search": 2,
    "apple-ai-safety-security": 10,
    "apple-ai-performance-debugging": 10,
}
GENERIC_WWDC_PHRASES = (
    "summarized as a workflow",
    "verify availability and expected failure paths before reuse",
    "Session notes for",
    "Review ",
    " cues around",
    "Turn ",
    " into tests",
)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def topic_rows() -> list[dict[str, Any]]:
    return read_jsonl(TOPIC_INDEX)


def row_skills(row: dict[str, Any]) -> set[str]:
    return {str(row.get("primary_skill"))} | {str(item) for item in row.get("secondary_skills", [])}


def examples(row: dict[str, Any]) -> list[dict[str, Any]]:
    return [item for item in row.get("examples", []) if isinstance(item, dict)]


def is_leaf_api_reference_without_workflow_source(row: dict[str, Any]) -> bool:
    metadata = row.get("source_metadata", {})
    relationships = row.get("relationships", {})
    return (
        row.get("kind") == "symbol"
        and metadata.get("has_discussion") is False
        and metadata.get("has_topics") is False
        and not relationships.get("topic_sections")
        and not relationships.get("see_also")
        and not row.get("source_metadata", {}).get("resource_links")
    )


def requires_real_example(row: dict[str, Any]) -> bool:
    metadata = row.get("source_metadata", {})
    relationships = row.get("relationships", {})
    if row.get("source_family") == "python-apple-fm-sdk":
        return True
    if row.get("kind") == "wwdc-session":
        return True
    if row.get("source_family") != "apple-docc":
        return False
    return (
        row.get("kind") in {"article", "tutorial", "sample", "guide", "collection", "sampleCode"}
        and (
            metadata.get("has_discussion")
            or metadata.get("has_topics")
            or relationships.get("see_also")
            or relationships.get("related_symbols")
            or relationships.get("topic_sections")
        )
    )


def test_schema_v6_requires_source_backed_example_metadata() -> None:
    schema = read_json(SCHEMA)
    assert schema["properties"]["schema_version"]["const"] == 6
    example = schema["$defs"]["example"]
    assert example["required"] == [
        "title",
        "summary",
        "source_url",
        "derived_from",
        "example_kind",
        "owning_skill",
        "curation_level",
        "specificity_terms",
        "verification_focus",
        "recipe_key",
        "recipe_skills",
        "recipe_source_families",
        "domain_match_reason",
        "public_safe",
    ]
    assert set(example["properties"]["example_kind"]["enum"]) == EXAMPLE_KINDS
    assert set(example["properties"]["derived_from"]["enum"]) == DERIVED_FROM
    assert set(example["properties"]["curation_level"]["enum"]) == CURATION_LEVELS
    assert example["properties"]["specificity_terms"]["minItems"] == 3
    assert example["properties"]["specificity_terms"]["maxItems"] == 8
    assert example["properties"]["verification_focus"]["minLength"] == 1

    rows = topic_rows()
    assert rows
    assert {row.get("schema_version") for row in rows} == {6}
    for row in rows:
        for example_row in examples(row):
            assert set(example_row) >= set(example["required"]), row["canonical_id"]
            assert example_row["example_kind"] in EXAMPLE_KINDS, row["canonical_id"]
            assert example_row["derived_from"] in DERIVED_FROM, row["canonical_id"]
            assert example_row["owning_skill"] in row_skills(row), row["canonical_id"]
            assert example_row["curation_level"] in CURATION_LEVELS, row["canonical_id"]
            assert 3 <= len(example_row["specificity_terms"]) <= 8, row["canonical_id"]
            assert example_row["verification_focus"].strip(), row["canonical_id"]
            assert example_row["domain_match_reason"] in {
                "primary-skill",
                "secondary-skill",
                "explicit-cross-skill",
                "manual-curation",
            }, row["canonical_id"]
            assert example_row["public_safe"] is True, row["canonical_id"]


def test_phase7_real_example_gates_and_limitation_semantics() -> None:
    rows = topic_rows()
    real_examples = [(row, item) for row in rows for item in examples(row)]
    assert real_examples, "Phase 7 must not pass with zero real examples"

    missing_required = []
    optional_limitations = []
    for row in rows:
        row_examples = examples(row)
        if row_examples:
            continue
        if row.get("quality", {}).get("examples") == "limitation" and not requires_real_example(row):
            optional_limitations.append(row["canonical_id"])
        else:
            missing_required.append(row["canonical_id"])
    assert missing_required == []

    counts = Counter()
    for row, _example in real_examples:
        for skill in row_skills(row):
            counts[skill] += 1
    blockers = {
        skill: {"actual": counts[skill], "minimum": minimum}
        for skill, minimum in MIN_REAL_EXAMPLES_BY_SKILL.items()
        if counts[skill] < minimum
    }
    assert blockers == {}
    assert isinstance(optional_limitations, list)


def test_source_driven_example_requirements_are_enforced() -> None:
    missing_python = []
    missing_wwdc = []
    missing_wwdc_code = []
    missing_docc_workflow = []
    for row in topic_rows():
        kinds = {item.get("example_kind") for item in examples(row)}
        derivations = {item.get("derived_from") for item in examples(row)}
        metadata = row.get("source_metadata", {})
        if row.get("source_family") == "python-apple-fm-sdk" and "sdk-script" not in kinds:
            missing_python.append(row["canonical_id"])
        if row.get("kind") == "wwdc-session":
            if "wwdc-distillation" not in kinds:
                missing_wwdc.append(row["canonical_id"])
            if metadata.get("example_language") not in {None, "", "none"} and "api-smoke-test" not in kinds:
                missing_wwdc_code.append(row["canonical_id"])
        if (
            row.get("source_family") == "apple-docc"
            and row.get("kind") in {"article", "tutorial", "sample", "guide", "collection"}
            and (metadata.get("has_discussion") or metadata.get("has_topics") or row.get("relationships", {}).get("see_also"))
            and not {"docc-article-discussion", "docc-resource-link"}.intersection(derivations)
        ):
            missing_docc_workflow.append(row["canonical_id"])

    assert missing_python == []
    assert missing_wwdc == []
    assert missing_wwdc_code == []
    assert missing_docc_workflow == []


def test_wwdc_distillations_are_actionable_and_not_generic() -> None:
    manifest = read_json(WWDC_SOURCES)
    index_rows = read_jsonl(WWDC_INDEX)
    assert len(index_rows) == len(manifest["sessions"])

    for session in manifest["sessions"]:
        body = json.dumps(session, sort_keys=True)
        for phrase in GENERIC_WWDC_PHRASES:
            assert phrase not in body, session.get("title")
        assert 3 <= len(session.get("takeaways", [])) <= 8, session.get("title")
        assert session.get("public_safe_workflows"), session.get("title")
        if session.get("example_language") not in {None, "", "none"}:
            assert session.get("public_safe_code_examples"), session.get("title")
        assert session.get("apis_or_symbols"), session.get("title")
        assert session.get("concepts"), session.get("title")
        assert session.get("owning_skill"), session.get("title")
        assert "digest_hash" in session and "public_safe_digest_hash" in session
        assert "OS26+" in session.get("os_relevance", "") or "OS27" in session.get("os_relevance", "")


def test_source_quality_report_has_phase7_example_counters() -> None:
    report = SOURCE_QUALITY_REPORT.read_text(encoding="utf-8")
    for label in [
        "Expected example rows count:",
        "Real examples count:",
        "Rows missing required examples count: 0",
        "Optional no-example limitation rows count:",
        "Synthetic/template examples count: 0",
        "Generic WWDC example count: 0",
        "Unresolved limitation rows count: 0",
        "Real examples by skill",
        "Real examples by source family",
    ]:
        assert label in report


def test_pipeline_is_decomposed_and_not_dependent_on_legacy_core() -> None:
    if LEGACY_CORE.exists():
        source = LEGACY_CORE.read_text(encoding="utf-8")
        assert len(source.splitlines()) < 150
        assert "def " not in source or "_core" in source

    oversized = {
        path.name: len(path.read_text(encoding="utf-8").splitlines())
        for path in SRC.glob("*.py")
        if len(path.read_text(encoding="utf-8").splitlines()) > 900
    }
    assert oversized == {}

    for module in [
        "pipeline_state",
        "io_utils",
        "discovery",
        "crawl",
        "normalization",
        "availability",
        "examples",
        "relationships",
        "reports",
        "skill_generation",
        "quality_gates",
    ]:
        __import__(f"apple_ai_ml_plugin_pipeline.{module}")

    offenders = []
    for path in SRC.glob("*.py"):
        if path.name == "_legacy_core.py":
            continue
        if "_legacy_core" in path.read_text(encoding="utf-8"):
            offenders.append(path.name)
    assert offenders == []


def test_docs_and_ci_commands_match_local_runtime_contract() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    runbook = (ROOT / "docs" / "runbooks" / "source-refresh.md").read_text(encoding="utf-8")
    combined = readme + "\n" + runbook
    for command in [
        ".venv/bin/python scripts/apple_doc_pipeline.py validate",
        ".venv/bin/python -m pytest -q",
        "PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py",
    ]:
        assert command in combined
    assert "uv " not in combined

    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "python scripts/apple_doc_pipeline.py validate" in ci
    assert "python -m pytest -q" in ci


def test_phase7_review_artifacts_are_present_and_close_findings() -> None:
    assert REVIEW_MD.exists()
    assert REVIEW_JSON.exists()
    review = read_json(REVIEW_JSON)
    scopes = {item.get("scope") for item in review.get("reviews", [])}
    assert scopes >= {
        "quality-gate-red-team",
        "source-backed-examples-audit",
        "wwdc-audit",
        "pipeline-architecture-audit",
        "skill-forward-tests",
    }
    unresolved = [
        finding
        for item in review.get("reviews", [])
        for finding in item.get("findings", [])
        if finding.get("severity") in {"P1", "P2"} and finding.get("status") != "resolved"
    ]
    assert unresolved == []


def test_final_handoff_has_no_accidental_untracked_required_files() -> None:
    result = subprocess.run(["git", "status", "--short"], cwd=ROOT, check=True, text=True, capture_output=True)
    untracked = [line[3:] for line in result.stdout.splitlines() if line.startswith("?? ")]
    required_prefixes = ("src/", "tests/", "scripts/", "schemas/", "generated/", "docs/", "skills/", "sources/")
    accidental = [path for path in untracked if path.startswith(required_prefixes) or path in {"validate_plugin.py", "uv.lock"}]
    assert accidental == []
