from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

from . import pipeline_state as state
from . import quality_gates
from .docs_audit import PORTABLE_DOCS_AUDIT_COMMAND
from .pipeline_state import load_playbooks
from .examples import generic_wwdc_example_count, is_template_example, optional_no_example_limitation, row_requires_example
from .io_utils import active_seeds_document, read_json, sha256_text
from .normalization import source_root_key
from .relationships import real_relationship_count
from .reports import (
    availability_surface_row,
    find_duplicates,
    public_safety_audit,
    quality_scorecard_table,
    wwdc_extraction_digest_fields,
    wwdc_extraction_row,
)

FINAL_REVIEW_COMMAND_ALLOWLIST = {
    ".venv/bin/python scripts/apple_doc_pipeline.py validate",
    ".venv/bin/python -m pytest -q",
    "PYTHONWARNINGS=error::DeprecationWarning .venv/bin/python -m pytest -q",
    "PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py",
    ".venv/bin/python -m apple_ai_ml_plugin_pipeline --contract-smoke",
    ".venv/bin/python validate_plugin.py .",
    'for d in skills/*; do .venv/bin/python scripts/quick_validate.py "$d"; done',
    PORTABLE_DOCS_AUDIT_COMMAND,
    "git status --short --ignored",
    "git diff --check",
}

def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path.relative_to(state.REPO_ROOT)}:{line_number}: invalid JSONL: {exc}") from exc
        if not isinstance(value, dict):
            raise ValueError(f"{path.relative_to(state.REPO_ROOT)}:{line_number}: JSONL row must be an object")
        rows.append(value)
    return rows


def _schema_error_label(row: dict[str, Any], index: int) -> str:
    return str(row.get("canonical_id") or f"row {index + 1}")


def _recipe_index() -> dict[str, dict[str, Any]]:
    try:
        data = read_json(state.REPO_ROOT / "sources" / "example-recipes.json")
    except (OSError, json.JSONDecodeError):
        return {}
    return {
        str(recipe.get("key")): recipe
        for recipe in data.get("recipes", [])
        if isinstance(recipe, dict) and isinstance(recipe.get("key"), str)
    }


def validate_topic_record_schema(rows: list[dict[str, Any]]) -> list[str]:
    schema = read_json(state.REPO_ROOT / "schemas" / "topic-record.schema.json")
    required = set(schema.get("required", []))
    allowed = set(schema.get("properties", {}))
    schema_version = schema.get("properties", {}).get("schema_version", {}).get("const")
    slug_re = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    hash_re = re.compile(r"^[a-f0-9]{64}$")
    skill_re = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    availability_status_values = set(schema.get("properties", {}).get("availability_status", {}).get("enum", []))
    extraction_status_values = set(schema.get("properties", {}).get("extraction_status", {}).get("enum", []))
    quality_values = set(schema.get("$defs", {}).get("qualityStatus", {}).get("enum", []))
    quality_schema = schema.get("properties", {}).get("quality", {})
    quality_required = set(quality_schema.get("required", []))
    quality_allowed = set(quality_schema.get("properties", {}))
    availability_schema = schema.get("properties", {}).get("availability_evidence", {})
    availability_required = set(availability_schema.get("required", []))
    availability_allowed = set(availability_schema.get("properties", {}))
    availability_statuses = set(availability_schema.get("properties", {}).get("status", {}).get("enum", []))
    example_schema = schema.get("$defs", {}).get("example", {})
    example_required = set(example_schema.get("required", []))
    example_allowed = set(example_schema.get("properties", {}))
    curation_levels = set(example_schema.get("properties", {}).get("curation_level", {}).get("enum", []))
    derived_from_values = set(example_schema.get("properties", {}).get("derived_from", {}).get("enum", []))
    example_kind_values = set(example_schema.get("properties", {}).get("example_kind", {}).get("enum", []))
    domain_match_values = set(example_schema.get("properties", {}).get("domain_match_reason", {}).get("enum", []))
    evidence_schema = schema.get("$defs", {}).get("exampleEvidence", {})
    evidence_required = set(evidence_schema.get("required", []))
    evidence_allowed = set(evidence_schema.get("properties", {}))
    recipe_index = _recipe_index()
    errors: list[str] = []

    for index, row in enumerate(rows):
        label = _schema_error_label(row, index)
        missing = sorted(required - set(row))
        extra = sorted(set(row) - allowed)
        if missing:
            errors.append(f"{label} missing schema fields: {', '.join(missing)}")
        if extra:
            errors.append(f"{label} has non-schema fields: {', '.join(extra)}")
        if row.get("schema_version") != schema_version:
            errors.append(f"{label} schema_version must be {schema_version}")
        if not isinstance(row.get("canonical_id"), str) or not slug_re.fullmatch(row["canonical_id"]):
            errors.append(f"{label} canonical_id has invalid slug format")
        for field in ("source_url", "source_root"):
            if not isinstance(row.get(field), str) or not row[field].startswith("https://"):
                errors.append(f"{label} {field} must be an https URL")
        if row.get("availability_status") not in availability_status_values:
            errors.append(f"{label} availability_status has invalid value")
        if row.get("extraction_status") not in extraction_status_values:
            errors.append(f"{label} extraction_status has invalid value")
        if not isinstance(row.get("primary_skill"), str) or not skill_re.fullmatch(row["primary_skill"]):
            errors.append(f"{label} primary_skill has invalid format")
        for field in ("secondary_skills", "tags"):
            values = row.get(field)
            if not isinstance(values, list):
                errors.append(f"{label} {field} must be a list")
            elif len(values) != len(set(values)) or any(not isinstance(item, str) or not skill_re.fullmatch(item) for item in values):
                errors.append(f"{label} {field} has invalid values")
        for field in ("semantic_hash", "content_hash"):
            if not isinstance(row.get(field), str) or not hash_re.fullmatch(row[field]):
                errors.append(f"{label} {field} must be a 64-character lowercase hex digest")
        if not isinstance(row.get("beta"), bool):
            errors.append(f"{label} beta must be a boolean")
        availability_evidence = row.get("availability_evidence")
        if not isinstance(availability_evidence, dict):
            errors.append(f"{label} availability_evidence must be an object")
        else:
            availability_missing = sorted(availability_required - set(availability_evidence))
            availability_extra = sorted(set(availability_evidence) - availability_allowed)
            if availability_missing:
                errors.append(f"{label} availability_evidence missing fields: {', '.join(availability_missing)}")
            if availability_extra:
                errors.append(f"{label} availability_evidence has non-schema fields: {', '.join(availability_extra)}")
            if availability_evidence.get("status") not in availability_statuses:
                errors.append(f"{label} availability_evidence.status has invalid value")
            source_fields = availability_evidence.get("source_fields")
            if not isinstance(source_fields, list) or any(not isinstance(item, str) or not item.strip() for item in source_fields):
                errors.append(f"{label} availability_evidence.source_fields must be a string list")
            if not isinstance(availability_evidence.get("verified_absent_reason"), str):
                errors.append(f"{label} availability_evidence.verified_absent_reason must be a string")
            if not isinstance(availability_evidence.get("verified_at"), str) or not availability_evidence["verified_at"].strip():
                errors.append(f"{label} availability_evidence.verified_at must be a nonempty string")
        quality = row.get("quality")
        if not isinstance(quality, dict):
            errors.append(f"{label} quality must be an object")
        else:
            quality_missing = sorted(quality_required - set(quality))
            quality_extra = sorted(set(quality) - quality_allowed)
            if quality_missing:
                errors.append(f"{label} quality missing fields: {', '.join(quality_missing)}")
            if quality_extra:
                errors.append(f"{label} quality has non-schema fields: {', '.join(quality_extra)}")
            for field, value in quality.items():
                if value not in quality_values:
                    errors.append(f"{label} quality.{field} has invalid status {value!r}")
        for example_index, example in enumerate(row.get("examples", []) or []):
            if not isinstance(example, dict):
                errors.append(f"{label} examples[{example_index}] must be an object")
                continue
            example_missing = sorted(example_required - set(example))
            example_extra = sorted(set(example) - example_allowed)
            if example_missing:
                errors.append(f"{label} examples[{example_index}] missing fields: {', '.join(example_missing)}")
            if example_extra:
                errors.append(f"{label} examples[{example_index}] has non-schema fields: {', '.join(example_extra)}")
            if not str(example.get("source_url", "")).startswith("https://"):
                errors.append(f"{label} examples[{example_index}] has invalid source_url")
            if example.get("derived_from") not in derived_from_values:
                errors.append(f"{label} examples[{example_index}] has invalid derived_from")
            if example.get("example_kind") not in example_kind_values:
                errors.append(f"{label} examples[{example_index}] has invalid example_kind")
            if example.get("curation_level") not in curation_levels:
                errors.append(f"{label} examples[{example_index}] has invalid curation_level")
            terms = example.get("specificity_terms")
            if not isinstance(terms, list) or not 3 <= len(terms) <= 8 or any(not isinstance(term, str) or not term.strip() for term in terms):
                errors.append(f"{label} examples[{example_index}] has invalid specificity_terms")
            if not isinstance(example.get("verification_focus"), str) or not example["verification_focus"].strip():
                errors.append(f"{label} examples[{example_index}] missing verification_focus")
            recipe_key = example.get("recipe_key")
            recipe = recipe_index.get(str(recipe_key or ""))
            if not recipe:
                errors.append(f"{label} examples[{example_index}] has unknown recipe_key {recipe_key!r}")
            else:
                if example.get("recipe_skills") != recipe.get("skills", []):
                    errors.append(f"{label} examples[{example_index}] recipe_skills do not match {recipe_key}")
                if example.get("recipe_source_families") != recipe.get("source_families", []):
                    errors.append(f"{label} examples[{example_index}] recipe_source_families do not match {recipe_key}")
            if example.get("domain_match_reason") not in domain_match_values:
                errors.append(f"{label} examples[{example_index}] has invalid domain_match_reason")
            elif example.get("domain_match_reason") == "manual-curation" and not (
                row.get("example_curation_note")
                or row.get("curation_note")
                or row.get("source_metadata", {}).get("example_curation_note")
            ):
                errors.append(f"{label} examples[{example_index}] manual-curation needs example_curation_note")
            if example.get("public_safe") is not True:
                errors.append(f"{label} examples[{example_index}] must be public_safe")
        for evidence_index, evidence in enumerate(row.get("example_evidence", []) or []):
            if not isinstance(evidence, dict):
                errors.append(f"{label} example_evidence[{evidence_index}] must be an object")
                continue
            evidence_missing = sorted(evidence_required - set(evidence))
            evidence_extra = sorted(set(evidence) - evidence_allowed)
            if evidence_missing:
                errors.append(f"{label} example_evidence[{evidence_index}] missing fields: {', '.join(evidence_missing)}")
            if evidence_extra:
                errors.append(f"{label} example_evidence[{evidence_index}] has non-schema fields: {', '.join(evidence_extra)}")
            if not evidence.get("source_url") and not evidence.get("source_file"):
                errors.append(f"{label} example_evidence[{evidence_index}] needs source_url or source_file")
            if evidence.get("source_url") and not str(evidence.get("source_url")).startswith("https://"):
                errors.append(f"{label} example_evidence[{evidence_index}] has invalid source_url")
            if not isinstance(evidence.get("source_kind"), str) or not evidence["source_kind"].strip():
                errors.append(f"{label} example_evidence[{evidence_index}] missing source_kind")
            if not isinstance(evidence.get("derived_from"), str) or not evidence["derived_from"].strip():
                errors.append(f"{label} example_evidence[{evidence_index}] missing derived_from")
            if evidence.get("public_safe") is not True:
                errors.append(f"{label} example_evidence[{evidence_index}] must be public_safe")
    return errors


def report_label_values(report: str) -> dict[str, list[str]]:
    values: dict[str, list[str]] = defaultdict(list)
    for line in report.splitlines():
        match = re.fullmatch(r"([A-Za-z][A-Za-z0-9+/ -]*):\s*(.+)", line.strip())
        if match:
            values[match.group(1)].append(match.group(2).strip())
    return values


def validate_source_graph_surface(seeds: dict[str, Any], manifest: dict[str, Any]) -> list[str]:
    graph = read_json(state.REPO_ROOT / "generated" / "source-graph.json")
    errors: list[str] = []
    seed_roots = {root["url"]: root for root in seeds.get("roots", [])}
    graph_roots = {root.get("source_root"): root for root in graph.get("roots", []) if isinstance(root, dict)}
    if graph.get("root_count") != len(seed_roots) or set(graph_roots) != set(seed_roots):
        errors.append("root set/count does not match current seed roots")
    for seed_url, seed in seed_roots.items():
        graph_root = graph_roots.get(seed_url)
        if not graph_root:
            continue
        if graph_root.get("skills") != seed.get("skills", []):
            errors.append(f"{seed.get('title', seed_url)} ownership does not match current seeds")
        if seed.get("title") == "Image Playground" and graph_root.get("skills", [])[:2] != ["image-playground", "apple-ai-media-vision"]:
            errors.append("Image Playground ownership is stale")
    if graph.get("crawl_url_count") != manifest.get("crawl_url_count"):
        errors.append("crawl_url_count does not match crawl manifest")
    if graph.get("fetched_count") != manifest.get("fetched_count"):
        errors.append("fetched_count does not match crawl manifest")
    if graph.get("error_count") != manifest.get("error_count"):
        errors.append("error_count does not match crawl manifest")
    if graph.get("raw_cache_committed") is not False:
        errors.append("raw_cache_committed must be false")
    return errors


def validate_availability_surface(topic_rows: list[dict[str, Any]]) -> list[str]:
    availability_rows = read_jsonl(state.REPO_ROOT / "generated" / "apple-ai-ml-availability.jsonl")
    expected_rows = [availability_surface_row(row) for row in topic_rows]
    expected_by_id = {row["canonical_id"]: row for row in expected_rows}
    actual_by_id = {row.get("canonical_id"): row for row in availability_rows}
    topic_ids = [row.get("canonical_id") for row in expected_rows]
    availability_ids = [row.get("canonical_id") for row in availability_rows]
    errors: list[str] = []
    if len(availability_rows) != len(expected_rows) or set(availability_ids) != set(topic_ids):
        errors.append("canonical IDs/count do not match topic index")
    for row in availability_rows:
        canonical_id = str(row.get("canonical_id", "<unknown>"))
        expected = expected_by_id.get(row.get("canonical_id"))
        if not expected:
            continue
        if row != expected:
            changed = sorted(key for key in set(row) | set(expected) if row.get(key) != expected.get(key))
            errors.append(f"{canonical_id} does not match topic index fields: {', '.join(changed)}")
    for canonical_id, row in actual_by_id.items():
        if row.get("public_safe") is not True:
            errors.append(f"{canonical_id or '<unknown>'} is not marked public_safe")
        if not row.get("availability"):
            errors.append(f"{canonical_id or '<unknown>'} is missing availability")
        if not row.get("semantic_hash") or not re.fullmatch(r"[0-9a-f]{64}", str(row.get("semantic_hash"))):
            errors.append(f"{canonical_id or '<unknown>'} has invalid semantic_hash")
    return errors


def wwdc_digest_for_row(row: dict[str, Any]) -> str:
    digest = wwdc_extraction_digest_fields(row)
    return sha256_text(json.dumps(digest, sort_keys=True, ensure_ascii=True))


def validate_wwdc_extraction_surface(wwdc: dict[str, Any]) -> list[str]:
    rows = read_jsonl(state.REPO_ROOT / "generated" / "wwdc-extraction-index.jsonl")
    expected_rows = [wwdc_extraction_row(session) for session in wwdc.get("sessions", [])]
    errors: list[str] = []
    if len(rows) != len(expected_rows):
        errors.append("row count does not match WWDC sessions")
    for index, row in enumerate(rows):
        title = str(row.get("title", "<unknown>"))
        expected = expected_rows[index] if index < len(expected_rows) else None
        if expected and row != expected:
            changed = sorted(key for key in set(row) | set(expected) if row.get(key) != expected.get(key))
            errors.append(f"row {index} does not match WWDC manifest fields: {', '.join(changed)}")
        if row.get("public_safe") is not True:
            errors.append(f"{title} is not marked public_safe")
        digest_hash = str(row.get("digest_hash", ""))
        if not re.fullmatch(r"[0-9a-f]{64}", digest_hash) or digest_hash != wwdc_digest_for_row(row):
            errors.append(f"{title} has invalid digest_hash")
        if "transcript" in json.dumps(row, sort_keys=True).lower():
            errors.append(f"{title} includes transcript-like content")
    return errors


def validate_extraction_coverage_surface(coverage: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    low_coverage = [
        root for root in coverage.get("source_roots", [])
        if int(root.get("discovered", 0)) > 1 and int(root.get("parsed", 0)) < int(root.get("discovered", 0))
    ]
    partial_roots = coverage.get("partial_roots", [])
    known_limitations = coverage.get("known_limitations", [])
    if coverage.get("status") == "pass" and low_coverage:
        errors.append("status pass hides low-coverage roots")
    elif coverage.get("status") == "partial":
        if not partial_roots or not known_limitations:
            errors.append("partial coverage must record partial_roots and known_limitations")
        if state.FAIL_ON_PARTIAL:
            errors.append("partial coverage is not allowed with --fail-on-partial")
    elif coverage.get("status") != "pass":
        errors.append("coverage status must be pass or documented partial")
    if coverage.get("missing_roots") or coverage.get("error_roots"):
        errors.append("missing or error roots require a refresh before validation can pass")
    return errors


def validate_source_quality_report(coverage: dict[str, Any]) -> list[str]:
    report = (state.REPO_ROOT / "generated" / "source-quality-report.md").read_text(encoding="utf-8")
    report_values = report_label_values(report)
    errors: list[str] = []
    topic_rows = read_jsonl(state.REPO_ROOT / "generated" / "apple-ai-ml-topic-index.jsonl")
    manifest = read_json(state.REPO_ROOT / "generated" / "apple-doc-crawl-manifest.json")
    audit = public_safety_audit()
    wwdc = read_json(state.REPO_ROOT / "sources" / "wwdc-sources.json")
    wwdc_quality_count = sum(
        1
        for session in wwdc.get("sessions", [])
        if session.get("apis_or_symbols")
        and session.get("concepts")
        and session.get("takeaways")
        and session.get("public_safe_workflows")
        and (
            session.get("example_language") in {None, "", "none"}
            or session.get("public_safe_code_examples")
        )
    )
    final_content_counters = quality_gates.final_generated_content_counters(topic_rows, wwdc)
    accepted_limitations = quality_gates.accepted_limitations_summary(topic_rows)
    expected_overall = quality_gates.overall_quality_status(
        rows=topic_rows,
        audit_status=str(audit["status"]),
        coverage_status=str(coverage.get("status")),
        wwdc_quality_count=wwdc_quality_count,
        wwdc_session_count=len(wwdc.get("sessions", [])),
        crawl_error_count=int(manifest.get("error_count", 0)),
        final_content_counters=final_content_counters,
    )
    missing_availability = [
        row for row in topic_rows
        if row.get("availability_status") == "not-published-in-source"
    ]
    verified_missing_availability = [
        row for row in missing_availability
        if row.get("availability_evidence", {}).get("status") == "verified-absent"
        and row.get("availability_evidence", {}).get("verified_absent_reason")
    ]
    real_examples = sum(
        1
        for row in topic_rows
        for example in row.get("examples", [])
        if not is_template_example(example)
    )
    expected_example_rows = [row for row in topic_rows if row_requires_example(row)]
    missing_required_examples = [row for row in expected_example_rows if not row.get("examples")]
    optional_no_example_rows = [row for row in topic_rows if optional_no_example_limitation(row)]
    generic_wwdc_examples = generic_wwdc_example_count(wwdc)
    if (
        real_examples == 0
        or missing_required_examples
        or generic_wwdc_examples
    ) and expected_overall != "fail":
        expected_overall = "fail"
    real_relationships = sum(1 for row in topic_rows if real_relationship_count(row.get("relationships", {})) > 0)
    no_relationship_rows = sum(1 for row in topic_rows if real_relationship_count(row.get("relationships", {})) == 0)
    example_limitation_rows = sum(1 for row in topic_rows if row.get("quality", {}).get("examples") == "limitation")
    symbol_extraction_count = sum(1 for row in topic_rows if row.get("symbols") or row.get("api_signatures"))
    parser_limitation_count = sum(
        1
        for row in topic_rows
        if row.get("source_metadata", {}).get("parser_limitation")
        or row.get("source_metadata", {}).get("verified_no_symbol_reason")
    )
    expected_counters = {
        "Public-safety status": str(audit["status"]),
        "Overall quality status": expected_overall,
        "Topic rows": str(len(topic_rows)),
        "Crawl errors": str(int(manifest.get("error_count", 0))),
        "Coverage status": str(coverage.get("status")),
        "Expected example rows count": str(len(expected_example_rows)),
        "Real examples count": str(real_examples),
        "Rows missing required examples count": str(len(missing_required_examples)),
        "Optional no-example limitation rows count": str(len(optional_no_example_rows)),
        "Synthetic/template examples count": str(sum(quality_gates.synthetic_example_count(row) for row in topic_rows)),
        "Generic WWDC example count": str(generic_wwdc_examples),
        "Generic pitfalls count": str(sum(quality_gates.generic_pitfall_count(row) for row in topic_rows)),
        "Generic content count": str(sum(quality_gates.generic_content_count(row) for row in topic_rows)),
        "Invalid symbol/signature count": str(sum(quality_gates.invalid_symbol_signature_count(row) for row in topic_rows)),
        "Hidden partial rows count": str(quality_gates.hidden_partial_row_count(topic_rows)),
        "Verified limitation rows count": str(quality_gates.verified_limitation_row_count(topic_rows)),
        "Unresolved limitation rows count": str(quality_gates.unresolved_limitation_row_count(topic_rows)),
        "Real relationships count": str(real_relationships),
        "No-relationship limitation rows count": str(no_relationship_rows),
        "Example limitation rows count": str(example_limitation_rows),
        "Verified missing availability count": str(len(verified_missing_availability)),
        "Unresolved missing availability count": str(len(missing_availability) - len(verified_missing_availability)),
        "Symbol extraction count": str(symbol_extraction_count),
        "Parser limitation count": str(parser_limitation_count),
        **{label: str(value) for label, value in final_content_counters.items()},
        "WWDC quality count": f"{wwdc_quality_count}/{len(wwdc.get('sessions', []))}",
    }
    expected_status = f"Coverage status: {coverage.get('status')}"
    if "Public-safety status: pass" not in report or "## Missing Availability" not in report:
        errors.append("public-safety or availability sections are missing")
    if expected_status not in report:
        errors.append("coverage status does not match extraction-coverage.json")
    for label, value in expected_counters.items():
        actual_values = report_values.get(label, [])
        if actual_values != [value]:
            found = ", ".join(actual_values) if actual_values else "<missing>"
            errors.append(f"{label} does not match recomputed value {value}; found {found}")
    for label, value in final_content_counters.items():
        if value != 0:
            errors.append(f"{label} is nonzero ({value})")
    if "Overall quality status: fail" in report:
        errors.append("source quality report failed")
    for label in [
        "Expected example rows count:",
        "Rows missing required examples count:",
        "Optional no-example limitation rows count:",
        "Synthetic/template examples count:",
        "Generic WWDC example count:",
        "Generic pitfalls count:",
        "Generic content count:",
        "Invalid symbol/signature count:",
        "Hidden partial rows count:",
        "Verified limitation rows count:",
        "Unresolved limitation rows count:",
        *[f"{label}:" for label in quality_gates.FINAL_GENERATED_CONTENT_COUNTER_LABELS],
    ]:
        if label not in report:
            errors.append(f"{label.rstrip(':')} is missing")
    if "Overall quality status: pass\n" in report and "Verified limitation rows count: 0" not in report:
        errors.append("overall pass hides verified limitations")
    if "Hidden partial rows count: 0" not in report:
        errors.append("hidden partial rows must be zero")
    if "Unresolved limitation rows count: 0" not in report:
        errors.append("unresolved limitation rows must be zero")
    errors.extend(quality_gates.accepted_limitations_report_errors(report, accepted_limitations, expected_overall))
    if coverage.get("status") == "partial":
        for root in coverage.get("partial_roots", [])[:12]:
            if str(root.get("title")) not in report:
                errors.append(f"{root.get('title')} partial coverage is not reported")
                break
        if "## Known Limitations" not in report:
            errors.append("known limitations section is missing")
    return errors


def validate_coverage_report(rows: list[dict[str, Any]]) -> list[str]:
    report = (state.REPO_ROOT / "generated" / "coverage-report.md").read_text(encoding="utf-8")
    errors: list[str] = []
    seeds = active_seeds_document(read_json(state.SEEDS_PATH))
    wwdc = read_json(state.REPO_ROOT / "sources" / "wwdc-sources.json")
    skill_counts: dict[str, int] = defaultdict(int)
    for row in rows:
        skill_counts[row["primary_skill"]] += 1
        for secondary in row.get("secondary_skills", []):
            skill_counts[secondary] += 1
    for skill in state.SKILLS:
        expected = f"- `{skill['slug']}`: {skill_counts.get(skill['slug'], 0)} topics"
        if expected not in report:
            errors.append(f"coverage-report.md topic count is stale for {skill['slug']}")
            break
    for line in quality_scorecard_table(rows, wwdc):
        if line not in report:
            errors.append("coverage-report.md quality scorecard is stale")
            break
    for root in seeds["roots"]:
        expected = f"- {root['title']}: {root['url']} -> {', '.join(root['skills'])}"
        if expected not in report:
            errors.append(f"coverage-report.md source root is stale for {root['title']}")
            break
    return errors


def validate_dedupe_report(rows: list[dict[str, Any]]) -> list[str]:
    report = read_json(state.REPO_ROOT / "generated" / "dedupe-report.json")
    errors: list[str] = []
    if report.get("topic_count") != len(rows):
        errors.append("dedupe-report.json topic_count does not match topic index")
    expected_duplicates = sorted(find_duplicates(row["canonical_id"] for row in rows))
    if report.get("duplicate_canonical_ids") != expected_duplicates:
        errors.append("dedupe-report.json duplicate ids do not match topic index")
    return errors


def validate_freshness_diff(manifest: dict[str, Any]) -> list[str]:
    report = (state.REPO_ROOT / "generated" / "freshness-diff.md").read_text(encoding="utf-8")
    expected = "- Current crawl errors: " + str(int(manifest.get("error_count", 0)))
    if expected not in report:
        return ["freshness-diff.md crawl error count is stale"]
    return []


def validate_public_safety_surface(current_audit: dict[str, Any]) -> list[str]:
    path = state.REPO_ROOT / "generated" / "summary-copyright-audit.json"
    errors: list[str] = []
    try:
        generated = read_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        return [f"summary-copyright-audit.json is unreadable: {exc}"]
    comparable_keys = sorted((set(current_audit) | set(generated)) - {"generated_at"})
    changed = [
        key
        for key in comparable_keys
        if current_audit.get(key) != generated.get(key)
    ]
    if changed:
        errors.append("summary-copyright-audit.json is stale: " + ", ".join(changed))
    return errors


def _final_counter_key(label: str) -> str:
    if label == "Rows missing required curation metadata count":
        return "missing_example_curation_metadata_count"
    return label.lower().replace(" ", "_")


def validate_final_review_report(
    coverage: dict[str, Any],
    topic_rows: list[dict[str, Any]],
    audit: dict[str, Any],
    final_content_counters: dict[str, int],
    source_quality_status: str,
) -> list[str]:
    path = state.REPO_ROOT / "generated" / "final-review-report.json"
    errors: list[str] = []
    try:
        report = read_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        return [f"final-review-report.json is unreadable: {exc}"]

    wwdc = read_json(state.REPO_ROOT / "sources" / "wwdc-sources.json")
    limitation_count = sum(len(row.get("source_limitations", [])) for row in topic_rows)
    missing_availability = [
        row for row in topic_rows
        if row.get("availability_status") == "not-published-in-source"
    ]
    verified_missing_availability = [
        row for row in missing_availability
        if row.get("availability_evidence", {}).get("status") == "verified-absent"
        and row.get("availability_evidence", {}).get("verified_absent_reason")
    ]
    parser_limitation_count = sum(
        1
        for row in topic_rows
        if row.get("source_metadata", {}).get("parser_limitation")
        or row.get("source_metadata", {}).get("verified_no_symbol_reason")
    )
    schema_versions = {row.get("schema_version") for row in topic_rows}
    accepted_limitations = quality_gates.accepted_limitations_summary(topic_rows)
    expected_scalars: dict[str, Any] = {
        "schema_version": 3,
        "status": "pass",
        "source_quality_status": source_quality_status,
        "public_safety_status": audit.get("status"),
        "coverage_status": coverage.get("status"),
        "topic_count": len(topic_rows),
        "topic_schema_version": 6 if schema_versions == {6} else None,
        "wwdc_session_count": len(wwdc.get("sessions", [])),
        "example_count": sum(len(row.get("examples", [])) for row in topic_rows),
        "limitation_count": limitation_count,
        "verified_limitation_rows": quality_gates.verified_limitation_row_count(topic_rows),
        "unresolved_limitation_rows": quality_gates.unresolved_limitation_row_count(topic_rows),
        "verified_missing_availability_count": len(verified_missing_availability),
        "unresolved_missing_availability_count": len(missing_availability) - len(verified_missing_availability),
        "parser_limitation_count": parser_limitation_count,
    }
    for key, expected in expected_scalars.items():
        if report.get(key) != expected:
            errors.append(f"final-review-report.json {key} does not match recomputed value {expected!r}")

    if report.get("accepted_limitations") != accepted_limitations:
        errors.append("final-review-report.json accepted_limitations does not match recomputed value")
    if source_quality_status == "pass-with-limits" and accepted_limitations["unresolved_rows"] != 0:
        errors.append("final-review-report.json pass-with-limits cannot have unresolved accepted limitation rows")
    if source_quality_status == "pass" and accepted_limitations["total_rows"] != 0:
        errors.append("final-review-report.json pass hides verified limitations")

    counters = report.get("final_content_counters")
    if not isinstance(counters, dict):
        errors.append("final-review-report.json final_content_counters must be an object")
    else:
        for label, value in final_content_counters.items():
            key = _final_counter_key(label)
            if counters.get(key) != value:
                errors.append(f"final-review-report.json {key} does not match recomputed value {value}")

    safety = report.get("public_safety_findings")
    if not isinstance(safety, dict):
        errors.append("final-review-report.json public_safety_findings must be an object")
    else:
        for key in [
            "raw_apple_docs_committed",
            "raw_wwdc_transcripts_committed",
            "apple_images_committed",
            "large_copied_sample_blocks",
            "secret_patterns_found",
        ]:
            if safety.get(key) != audit.get(key):
                errors.append(f"final-review-report.json public_safety_findings.{key} is stale")

    tracks = report.get("independent_review_tracks")
    if not isinstance(tracks, list) or not tracks:
        errors.append("final-review-report.json independent_review_tracks must be nonempty")
    else:
        topic_ids = {
            str(row.get("canonical_id"))
            for row in topic_rows
            if isinstance(row.get("canonical_id"), str) and row.get("canonical_id")
        }
        repo_root = state.REPO_ROOT.resolve()
        for track in tracks:
            if not isinstance(track, dict):
                errors.append("final-review-report.json has invalid review track")
                continue
            name = str(track.get("track") or track.get("name") or "<unnamed>")
            if track.get("status") != "pass":
                errors.append(f"final-review-report.json review track {name} is not pass")
            for required_key in (
                "track", "status", "reviewer", "reviewed_at", "commands", "sampled_rows", "sampled_files",
                "findings", "remediations", "residual_risk", "unresolved_p1", "unresolved_p2", "unresolved_p3",
            ):
                if required_key not in track:
                    errors.append(f"final-review-report.json review track {name} missing {required_key}")
            commands = track.get("commands")
            if not isinstance(commands, list) or not commands or any(not isinstance(command, str) or not command.strip() for command in commands):
                errors.append(f"final-review-report.json review track {name} has no runnable commands")
            else:
                for command in commands:
                    if command not in FINAL_REVIEW_COMMAND_ALLOWLIST:
                        errors.append(f"final-review-report.json review track {name} has unknown command {command!r}")
            sampled_rows = track.get("sampled_rows")
            sampled_files = track.get("sampled_files")
            real_sample_count = 0
            if not isinstance(sampled_rows, list):
                errors.append(f"final-review-report.json review track {name} sampled_rows must be a list")
            else:
                for row_id in sampled_rows:
                    if not isinstance(row_id, str) or not row_id.strip():
                        errors.append(f"final-review-report.json review track {name} has invalid sampled row {row_id!r}")
                        continue
                    if row_id not in topic_ids:
                        errors.append(f"final-review-report.json review track {name} sampled row {row_id} does not exist in topic index")
                        continue
                    real_sample_count += 1
            if not isinstance(sampled_files, list):
                errors.append(f"final-review-report.json review track {name} sampled_files must be a list")
            else:
                for sampled_file in sampled_files:
                    if not isinstance(sampled_file, str) or not sampled_file.strip():
                        errors.append(f"final-review-report.json review track {name} has invalid sampled file {sampled_file!r}")
                        continue
                    sample_path = Path(sampled_file)
                    resolved = (sample_path if sample_path.is_absolute() else repo_root / sample_path).resolve(strict=False)
                    if not resolved.is_relative_to(repo_root):
                        errors.append(f"final-review-report.json review track {name} sampled file {sampled_file} is outside repo")
                        continue
                    if not resolved.is_file():
                        errors.append(f"final-review-report.json review track {name} sampled file {sampled_file} does not exist")
                        continue
                    real_sample_count += 1
            sample_count = (
                len(sampled_rows) if isinstance(sampled_rows, list) else 0
            ) + (
                len(sampled_files) if isinstance(sampled_files, list) else 0
            )
            if real_sample_count == 0:
                errors.append(f"final-review-report.json review track {name} has no real sampled row or file")
            if track.get("row_based") is not False and sample_count < 5:
                errors.append(f"final-review-report.json review track {name} has insufficient samples")
            if not isinstance(track.get("residual_risk"), str) or not track["residual_risk"].strip():
                errors.append(f"final-review-report.json review track {name} missing residual_risk")
            findings = track.get("findings")
            if not isinstance(findings, list):
                errors.append(f"final-review-report.json review track {name} findings must be a list")
            else:
                for finding_index, finding in enumerate(findings):
                    if not isinstance(finding, dict):
                        errors.append(f"final-review-report.json review track {name} finding {finding_index} is invalid")
                        continue
                    disposition = finding.get("disposition")
                    if disposition not in {"fixed", "accepted-limit", "not-reproducible"}:
                        errors.append(f"final-review-report.json review track {name} finding {finding_index} has invalid disposition")
                    if disposition == "accepted-limit" and "upstream Apple source" not in str(finding.get("reason", "")):
                        errors.append(f"final-review-report.json review track {name} finding {finding_index} accepted-limit lacks upstream Apple source reason")
            remediations = track.get("remediations")
            if not isinstance(remediations, list):
                errors.append(f"final-review-report.json review track {name} remediations must be a list")
            for key in ("unresolved_p1", "unresolved_p2", "unresolved_p3"):
                if track.get(key) != 0:
                    errors.append(f"final-review-report.json review track {name} has {key}={track.get(key)}")
    return errors


def validate_final_handoff_surface() -> list[str]:
    required_prefixes = ("src/", "tests/", "scripts/", "schemas/", "generated/", "docs/", "skills/", "sources/")
    required_names = {"validate_plugin.py", "uv.lock"}
    try:
        result = subprocess.run(
            ["git", "status", "--short"],
            cwd=state.REPO_ROOT,
            check=True,
            text=True,
            capture_output=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        return [f"git status --short failed: {exc}"]
    untracked = [line[3:] for line in result.stdout.splitlines() if line.startswith("?? ")]
    accidental = [
        path
        for path in untracked
        if path.startswith(required_prefixes) or path in required_names
    ]
    return [f"untracked required finalization file remains: {path}" for path in accidental]


def validate() -> int:
    required = [
        state.REPO_ROOT / ".codex-plugin" / "plugin.json",
        state.REPO_ROOT / "agents" / "openai.yaml",
        state.REPO_ROOT / "sources" / "apple-doc-seeds.json",
        state.REPO_ROOT / "sources" / "wwdc-sources.json",
        state.REPO_ROOT / "generated" / "apple-ai-ml-topic-index.jsonl",
        state.REPO_ROOT / "generated" / "summary-copyright-audit.json",
        state.REPO_ROOT / "generated" / "source-graph.json",
        state.REPO_ROOT / "generated" / "apple-ai-ml-availability.jsonl",
        state.REPO_ROOT / "generated" / "wwdc-extraction-index.jsonl",
        state.REPO_ROOT / "generated" / "extraction-coverage.json",
        state.REPO_ROOT / "generated" / "coverage-report.md",
        state.REPO_ROOT / "generated" / "dedupe-report.json",
        state.REPO_ROOT / "generated" / "freshness-diff.md",
        state.REPO_ROOT / "generated" / "source-quality-report.md",
        state.REPO_ROOT / "generated" / "phase-7-review-report.json",
        state.REPO_ROOT / "generated" / "final-review-report.json",
        state.REPO_ROOT / "docs" / "reviews" / "phase-7-final-audit.md",
        state.REPO_ROOT / "docs" / "reviews" / "final-release-audit.md",
    ]
    missing = [str(path.relative_to(state.REPO_ROOT)) for path in required if not path.exists()]
    for skill in state.SKILLS:
        playbook_path = state.PLAYBOOKS_DIR / f"{skill['slug']}.json"
        if not playbook_path.exists():
            missing.append(str(playbook_path.relative_to(state.REPO_ROOT)))
        for rel in ["SKILL.md", "agents/openai.yaml", "references/index.md"]:
            path = state.REPO_ROOT / "skills" / skill["slug"] / rel
            if not path.exists():
                missing.append(str(path.relative_to(state.REPO_ROOT)))
    if missing:
        print("Missing required files:", *missing, sep="\n- ", file=sys.stderr)
        return 1
    playbook_errors = validate_playbooks(load_playbooks())
    if playbook_errors:
        print("Invalid skill playbooks:", *playbook_errors, sep="\n- ", file=sys.stderr)
        return 1
    wwdc = read_json(state.REPO_ROOT / "sources" / "wwdc-sources.json")
    if int(wwdc.get("file_count", 0)) < 70 or len(wwdc.get("files", [])) != int(wwdc.get("file_count", 0)):
        print("WWDC manifest is missing complete file-level indexing", file=sys.stderr)
        return 1
    manifest = read_json(state.REPO_ROOT / "generated" / "apple-doc-crawl-manifest.json")
    if manifest.get("status") != "generated" or manifest.get("error_count") != 0:
        print("Crawl manifest has required source errors", file=sys.stderr)
        return 1
    seeds = read_json(state.SEEDS_PATH)
    source_graph_errors = validate_source_graph_surface(seeds, manifest)
    if source_graph_errors:
        print("Source graph is stale:", *source_graph_errors, sep="\n- ", file=sys.stderr)
        return 1
    try:
        topic_rows = read_jsonl(state.REPO_ROOT / "generated" / "apple-ai-ml-topic-index.jsonl")
        topic_schema_errors = validate_topic_record_schema(topic_rows)
        availability_errors = [] if topic_schema_errors else validate_availability_surface(topic_rows)
    except ValueError as exc:
        topic_schema_errors = [str(exc)]
        availability_errors = []
    if topic_schema_errors:
        print("Topic index schema is invalid:", *topic_schema_errors, sep="\n- ", file=sys.stderr)
        return 1
    if availability_errors:
        print("Availability surface is stale:", *availability_errors, sep="\n- ", file=sys.stderr)
        return 1
    coverage_report_errors = validate_coverage_report(topic_rows)
    if coverage_report_errors:
        print("Coverage report is stale:", *coverage_report_errors, sep="\n- ", file=sys.stderr)
        return 1
    dedupe_errors = validate_dedupe_report(topic_rows)
    if dedupe_errors:
        print("Dedupe report is stale:", *dedupe_errors, sep="\n- ", file=sys.stderr)
        return 1
    freshness_errors = validate_freshness_diff(manifest)
    if freshness_errors:
        print("Freshness diff is stale:", *freshness_errors, sep="\n- ", file=sys.stderr)
        return 1
    try:
        wwdc_errors = validate_wwdc_extraction_surface(wwdc)
    except ValueError as exc:
        wwdc_errors = [str(exc)]
    if wwdc_errors:
        print("WWDC extraction index is stale:", *wwdc_errors, sep="\n- ", file=sys.stderr)
        return 1
    coverage = read_json(state.REPO_ROOT / "generated" / "extraction-coverage.json")
    coverage_errors = validate_extraction_coverage_surface(coverage)
    if coverage_errors:
        print("Extraction coverage is incomplete:", *coverage_errors, sep="\n- ", file=sys.stderr)
        return 1
    audit = public_safety_audit()
    audit_surface_errors = validate_public_safety_surface(audit)
    if audit.get("status") != "pass" or audit.get("forbidden_findings"):
        print("Copyright audit did not pass", file=sys.stderr)
        return 1
    if audit_surface_errors:
        print("Copyright audit surface is stale:", *audit_surface_errors, sep="\n- ", file=sys.stderr)
        return 1
    report_errors = validate_source_quality_report(coverage)
    if report_errors:
        print("Source quality report is incomplete:", *report_errors, sep="\n- ", file=sys.stderr)
        return 1
    source_quality_report = (state.REPO_ROOT / "generated" / "source-quality-report.md").read_text(encoding="utf-8")
    source_quality_status_values = report_label_values(source_quality_report).get("Overall quality status", [])
    source_quality_status = source_quality_status_values[0] if len(source_quality_status_values) == 1 else ""
    final_report_errors = validate_final_review_report(
        coverage,
        topic_rows,
        audit,
        quality_gates.final_generated_content_counters(topic_rows, wwdc),
        source_quality_status,
    )
    if final_report_errors:
        print("Final review report is stale:", *final_report_errors, sep="\n- ", file=sys.stderr)
        return 1
    handoff_errors = validate_final_handoff_surface()
    if handoff_errors:
        print("Final handoff has untracked required files:", *handoff_errors, sep="\n- ", file=sys.stderr)
        return 1
    return 0


def validate_playbooks(playbooks: dict[str, dict[str, Any]]) -> list[str]:
    required = {
        "use_when": 3,
        "required_source_reading": 3,
        "workflow": 5,
        "implementation_patterns": 5,
        "verification": 4,
        "anti_patterns": 4,
    }
    errors: list[str] = []
    for skill in state.SKILLS:
        slug = skill["slug"]
        playbook = playbooks.get(slug, {})
        if playbook.get("slug") != slug:
            errors.append(f"{slug}: slug mismatch")
        for key, minimum in required.items():
            items = playbook.get(key)
            if not isinstance(items, list) or len(items) < minimum:
                errors.append(f"{slug}: {key} needs at least {minimum} entries")
    return errors
