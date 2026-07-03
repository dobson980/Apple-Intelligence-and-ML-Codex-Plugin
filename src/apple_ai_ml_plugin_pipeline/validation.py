from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from typing import Any

from . import pipeline_state as state
from . import quality_gates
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
        if f"{label}: {value}" not in report:
            errors.append(f"{label} does not match recomputed value {value}")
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
        state.REPO_ROOT / "docs" / "reviews" / "phase-7-final-audit.md",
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
        availability_errors = validate_availability_surface(topic_rows)
    except ValueError as exc:
        availability_errors = [str(exc)]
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
