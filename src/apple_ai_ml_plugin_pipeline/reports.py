from __future__ import annotations

import json
import re
import subprocess
from collections import Counter, defaultdict
from typing import Any

from . import pipeline_state as state
from . import quality_gates
from .availability import availability_details
from .examples import generic_wwdc_example_count, is_template_example, optional_no_example_limitation, row_requires_example
from .final_review import write_final_review_report
from .io_utils import active_seeds_document, now_iso, read_json, sha256_text, source_root_key, write_json, write_text
from .normalization import refresh_row_hashes, row_crawl_endpoints
from .relationships import real_relationship_count
from .wwdc import load_or_build_wwdc_sources, wwdc_session_url

def write_topic_index(rows: list[dict[str, Any]]) -> None:
    path = state.REPO_ROOT / "generated" / "apple-ai-ml-topic-index.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            refresh_row_hashes(row)
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=True, separators=(",", ":")) + "\n")


def committable_files() -> list[str]:
    output = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=state.REPO_ROOT,
        text=True,
    )
    return [line for line in output.splitlines() if line.strip()]


def public_safety_audit() -> dict[str, Any]:
    findings: list[dict[str, str]] = []
    raw_apple_docs = False
    raw_wwdc = False
    apple_images = False
    large_samples = False
    secrets = False
    forbidden_prefixes = (".cache/apple-docs/raw/", ".cache/apple-docs/docc/", ".cache/wwdc/raw/", "raw/")
    secret_patterns = [
        re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
        re.compile(r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"][^'\"]{16,}['\"]"),
    ]
    large_generated_allowlist = {
        "generated/apple-ai-ml-topic-index.jsonl",
        "generated/apple-ai-ml-availability.jsonl",
        "generated/source-graph.json",
    }

    files = committable_files()
    for rel in files:
        path = state.REPO_ROOT / rel
        if any(rel == prefix.rstrip("/") or rel.startswith(prefix) for prefix in forbidden_prefixes):
            raw_apple_docs = True
            findings.append({"path": rel, "issue": "forbidden raw source path"})
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp"} and re.search(r"(?i)(apple-logo|sf-symbol|wwdc|screenshot)", rel):
            apple_images = True
            findings.append({"path": rel, "issue": "suspicious Apple asset name"})
        if not path.is_file() or (path.stat().st_size > 2_000_000 and rel not in large_generated_allowlist):
            if path.is_file() and path.stat().st_size > 2_000_000:
                large_samples = True
                findings.append({"path": rel, "issue": "file exceeds public-size guardrail"})
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if rel.endswith(".json") and '"schemaVersion"' in text and '"metadata"' in text and '"sections"' in text:
            raw_apple_docs = True
            findings.append({"path": rel, "issue": "raw DocC-like JSON committed"})
        lower_rel = rel.lower()
        lower_text = text.lower()
        if path.suffix.lower() != ".py" and (
            ("wwdc" in lower_rel and "transcript" in lower_rel)
            or ("original" + "transcript") in lower_text
            or ("transcript" in lower_rel and text.count("\n") > 800)
        ):
            raw_wwdc = True
            findings.append({"path": rel, "issue": "raw WWDC transcript-like file"})
        if path.suffix.lower() == ".md" and (text.count("```swift") + text.count("```python") > 12 or len(re.findall(r"(?m)^ {4,}\S", text)) > 120):
            large_samples = True
            findings.append({"path": rel, "issue": "large copied sample/code-block risk"})
        if any(pattern.search(text) for pattern in secret_patterns):
            secrets = True
            findings.append({"path": rel, "issue": "secret-like pattern"})

    return {
        "generated_at": now_iso(),
        "status": "pass" if not findings else "fail",
        "raw_apple_docs_committed": raw_apple_docs,
        "raw_wwdc_transcripts_committed": raw_wwdc,
        "apple_images_committed": apple_images,
        "large_copied_sample_blocks": large_samples,
        "secret_patterns_found": secrets,
        "scanned_file_count": len(files),
        "forbidden_findings": findings,
        "method": "Scans committable files for forbidden raw paths, raw DocC-like JSON, raw WWDC transcript-like files, suspicious Apple asset names, large copied code blocks, oversized files, and secret-like patterns.",
    }


def generate_reports(rows: list[dict[str, Any]], crawl_result: dict[str, Any]) -> None:
    seeds = active_seeds_document(read_json(state.SEEDS_PATH))
    wwdc = load_or_build_wwdc_sources()
    skill_counts: dict[str, int] = defaultdict(int)
    for row in rows:
        skill_counts[row["primary_skill"]] += 1
        for secondary in row.get("secondary_skills", []):
            skill_counts[secondary] += 1
    duplicate_ids = sorted(find_duplicates(row["canonical_id"] for row in rows))
    write_json(
        state.REPO_ROOT / "generated" / "apple-doc-crawl-manifest.json",
        {
            "generated_at": now_iso(),
            "status": "generated" if not crawl_result.get("errors") else "partial",
            "seed_count": len(seeds["roots"]),
            "crawl_url_count": int(crawl_result.get("crawl_url_count", len(crawl_result.get("fetched", [])) + len(crawl_result.get("errors", [])))),
            "fetched_count": len(crawl_result.get("fetched", [])),
            "skipped_count": int(crawl_result.get("skipped_count", 0)),
            "error_count": len(crawl_result.get("errors", [])),
            "raw_cache_committed": False,
            "raw_cache_path": ".cache/apple-docs/raw",
            "errors": crawl_result.get("errors", [])[:20],
        },
    )
    write_json(
        state.REPO_ROOT / "generated" / "dedupe-report.json",
        {
            "generated_at": now_iso(),
            "topic_count": len(rows),
            "duplicate_canonical_ids": duplicate_ids,
            "suppressed_duplicate_source_urls": state.LAST_DEDUPE_SUPPRESSED,
        },
    )
    write_json(state.REPO_ROOT / "generated" / "summary-copyright-audit.json", public_safety_audit())
    coverage_lines = [
        "# Coverage Report",
        "",
        f"Generated: {now_iso()}",
        "",
        "## Topic Counts By Skill",
        "",
    ]
    for skill in state.SKILLS:
        coverage_lines.append(f"- `{skill['slug']}`: {skill_counts.get(skill['slug'], 0)} topics")
    coverage_lines.extend(["", "## Quality Scorecard By Skill", ""])
    coverage_lines.extend(quality_scorecard_table(rows, wwdc))
    coverage_lines.extend(
        [
            "",
            "## Source Roots",
            "",
            *[f"- {root['title']}: {root['url']} -> {', '.join(root['skills'])}" for root in seeds["roots"]],
            "",
            "All in-scope seed roots are assigned to at least one skill. New adjacent candidates should be added to `sources/apple-doc-seeds.json` before refresh.",
        ]
    )
    write_text(state.REPO_ROOT / "generated" / "coverage-report.md", "\n".join(coverage_lines))
    freshness_lines = [
        "# Freshness Diff",
        "",
        f"Generated: {now_iso()}",
        "",
        "- Baseline: current generated artifact set in this repository.",
        "- Current crawl errors: " + str(len(crawl_result.get("errors", []))),
        "- Changed semantic hashes: review with version control diff after rerunning the pipeline.",
        "- New or removed topic candidates: review `generated/apple-ai-ml-topic-index.jsonl` diff.",
    ]
    write_text(state.REPO_ROOT / "generated" / "freshness-diff.md", "\n".join(freshness_lines))
    write_fact_surfaces(rows, crawl_result, seeds, wwdc)


def write_fact_surfaces(rows: list[dict[str, Any]], crawl_result: dict[str, Any], seeds: dict[str, Any], wwdc: dict[str, Any]) -> None:
    discovered = read_json(state.DISCOVERED_PATH) if state.DISCOVERED_PATH.exists() else {"roots": [], "errors": []}
    write_source_graph(discovered, crawl_result, seeds)
    write_availability_surface(rows)
    write_wwdc_extraction_index(wwdc)
    coverage = extraction_coverage(rows, crawl_result, seeds, discovered)
    write_json(state.REPO_ROOT / "generated" / "extraction-coverage.json", coverage)
    write_source_quality_report(rows, crawl_result, coverage)


def write_source_graph(discovered: dict[str, Any], crawl_result: dict[str, Any], seeds: dict[str, Any]) -> None:
    fetched_urls = {item.get("url") for item in crawl_result.get("fetched", []) if isinstance(item, dict)}
    error_urls = {item.get("url") for item in crawl_result.get("errors", []) if isinstance(item, dict)}
    roots: list[dict[str, Any]] = []
    for root in discovered.get("roots", []):
        seed = root.get("seed", {})
        crawl_urls = list(root.get("crawl_urls", []))
        root_errors = [error for error in crawl_result.get("errors", []) if error.get("url") in crawl_urls]
        roots.append(
            {
                "title": seed.get("title"),
                "source_root": seed.get("url"),
                "endpoint": seed.get("endpoint"),
                "skills": seed.get("skills", []),
                "tags": seed.get("tags", []),
                "crawl_urls": crawl_urls,
                "topic_url_count": len(root.get("topic_urls", [])),
                "fetched_count": sum(1 for url in crawl_urls if url in fetched_urls),
                "error_count": len(root_errors),
                "status": "error" if root_errors else "fetched",
            }
        )
    if not roots:
        roots = [
            {
                "title": seed.get("title"),
                "source_root": seed.get("url"),
                "endpoint": seed.get("endpoint"),
                "skills": seed.get("skills", []),
                "tags": seed.get("tags", []),
                "crawl_urls": [seed.get("endpoint")],
                "topic_url_count": 0,
                "fetched_count": 1 if seed.get("endpoint") in fetched_urls else 0,
                "error_count": 1 if seed.get("endpoint") in error_urls else 0,
                "status": "error" if seed.get("endpoint") in error_urls else "seeded",
            }
            for seed in seeds.get("roots", [])
        ]
    status_counts = Counter(root["status"] for root in roots)
    for status in ["fetched", "seeded", "error"]:
        status_counts.setdefault(status, 0)
    write_json(
        state.REPO_ROOT / "generated" / "source-graph.json",
        {
            "generated_at": now_iso(),
            "status": "generated" if not crawl_result.get("errors") else "partial",
            "root_count": len(roots),
            "crawl_url_count": int(crawl_result.get("crawl_url_count", 0)),
            "fetched_count": len(crawl_result.get("fetched", [])),
            "error_count": len(crawl_result.get("errors", [])),
            "status_counts": dict(status_counts),
            "roots": roots,
            "errors": [
                {"source_url": item.get("url", ""), "error": item.get("error", "")}
                for item in crawl_result.get("errors", [])[:50]
            ],
            "exclusions": [
                {
                    "path": ".cache/apple-docs/raw",
                    "reason": "raw downloaded source material is intentionally ignored and not public-repo-safe",
                }
            ],
            "raw_cache_committed": False,
        },
    )


def write_availability_surface(rows: list[dict[str, Any]]) -> None:
    path = state.REPO_ROOT / "generated" / "apple-ai-ml-availability.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(availability_surface_row(row), sort_keys=True, ensure_ascii=True, separators=(",", ":")) + "\n")


def availability_surface_row(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "canonical_id": row["canonical_id"],
        "title": row["title"],
        "source_url": row["source_url"],
        "source_family": row["source_family"],
        "primary_skill": row["primary_skill"],
        "secondary_skills": row.get("secondary_skills", []),
        "availability": row["availability"],
        "availability_status": row["availability_status"],
        "platforms": row.get("platforms", []),
        "introduced": row.get("introduced", {}),
        "deprecated": row.get("deprecated", {}),
        "beta": row.get("beta", False),
        "source_limitations": row.get("source_limitations", []),
        "availability_evidence": row.get("availability_evidence", {}),
        "semantic_hash": row["semantic_hash"],
        "content_hash": row["content_hash"],
        "public_safe": True,
    }


def write_wwdc_extraction_index(wwdc: dict[str, Any]) -> None:
    path = state.REPO_ROOT / "generated" / "wwdc-extraction-index.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for session in wwdc.get("sessions", []):
            handle.write(json.dumps(wwdc_extraction_row(session), sort_keys=True, ensure_ascii=True, separators=(",", ":")) + "\n")


def wwdc_extraction_digest_fields(source: dict[str, Any]) -> dict[str, Any]:
    return {
        "title": source.get("title"),
        "owning_skill": source.get("owning_skill"),
        "secondary_skills": source.get("secondary_skills", []),
        "tags": source.get("tags", []),
        "resource_urls": source.get("resource_urls", [])[:8],
        "resource_links": source.get("resource_links", [])[:8],
        "video_url": wwdc_session_url(source),
        "content_cues": source.get("content_cues", [])[:8],
        "apis_or_symbols": source.get("apis_or_symbols", [])[:8],
        "concepts": source.get("concepts", [])[:8],
        "takeaways": source.get("takeaways", [])[:4],
        "public_safe_workflows": source.get("public_safe_workflows", [])[:4],
        "public_safe_code_examples": source.get("public_safe_code_examples", [])[:4],
        "workflow_fixture": source.get("workflow_fixture", ""),
        "expected_result": source.get("expected_result", ""),
        "fallback_assertion": source.get("fallback_assertion", ""),
        "regression_target": source.get("regression_target", ""),
        "weak_cue_reviewed": source.get("weak_cue_reviewed") is True,
        "os_relevance": source.get("os_relevance", ""),
        "example_language": source.get("example_language", "none"),
        "file_count": source.get("file_count", 0),
        "source_family": "wwdc",
    }


def wwdc_extraction_row(session: dict[str, Any]) -> dict[str, Any]:
    row = wwdc_extraction_digest_fields(session)
    row["digest_hash"] = source_digest = sha256_text(json.dumps(row, sort_keys=True, ensure_ascii=True))
    row["public_safe_digest_hash"] = session.get("public_safe_digest_hash", source_digest)
    row["public_safe"] = True
    return row


def extraction_coverage(
    rows: list[dict[str, Any]],
    crawl_result: dict[str, Any],
    seeds: dict[str, Any],
    discovered: dict[str, Any],
) -> dict[str, Any]:
    rows_by_root: dict[str, list[dict[str, Any]]] = defaultdict(list)
    seed_pairs = sorted(
        [(seed, source_root_key(seed["url"])) for seed in seeds.get("roots", [])],
        key=lambda pair: len(pair[1]),
        reverse=True,
    )
    for row in rows:
        row_key = source_root_key(row["source_url"])
        for seed, seed_key in seed_pairs:
            if row_key == seed_key or row_key.startswith(seed_key + "/"):
                rows_by_root[seed["url"]].append(row)
                break
    crawl_errors = {item.get("url"): item.get("error", "") for item in crawl_result.get("errors", []) if isinstance(item, dict)}
    discovered_by_root = {
        root.get("seed", {}).get("url"): root
        for root in discovered.get("roots", [])
        if isinstance(root, dict)
    }
    source_roots: list[dict[str, Any]] = []
    missing_roots: list[str] = []
    error_roots: list[dict[str, str]] = []
    partial_roots: list[dict[str, Any]] = []
    for seed in seeds.get("roots", []):
        seed_url = seed["url"]
        root = discovered_by_root.get(seed_url, {})
        crawl_urls = [str(url) for url in root.get("crawl_urls", [seed.get("endpoint")]) if url]
        crawl_url_set = set(crawl_urls)
        errors = [{"source_url": url, "error": crawl_errors[url]} for url in crawl_urls if url in crawl_errors]
        root_rows = rows_by_root.get(seed_url, [])
        parsed_topic_rows = len(root_rows)
        parsed_crawl_urls = set()
        for row in root_rows:
            parsed_crawl_urls.update(row_crawl_endpoints(row, crawl_url_set))
        if not parsed_crawl_urls and parsed_topic_rows > 0 and len(crawl_urls) == 1:
            parsed_crawl_urls.add(crawl_urls[0])
        parsed_count = len(parsed_crawl_urls)
        discovered_count = len(crawl_urls)
        if parsed_topic_rows == 0:
            missing_roots.append(seed_url)
        if errors:
            error_roots.extend(errors)
        if parsed_count < discovered_count:
            missing_crawl_urls = sorted(crawl_url_set - parsed_crawl_urls)
            partial_roots.append(
                {
                    "title": seed["title"],
                    "source_root": seed_url,
                    "discovered": discovered_count,
                    "parsed": parsed_count,
                    "parsed_topic_rows": parsed_topic_rows,
                    "missing_count": discovered_count - parsed_count,
                    "missing_crawl_url_count": len(missing_crawl_urls),
                    "missing_crawl_urls": missing_crawl_urls[:20],
                    "reason": "discovered crawl URLs exceed parsed public-safe crawl URLs",
                }
            )
        source_roots.append(
            {
                "title": seed["title"],
                "source_root": seed_url,
                "expected": 1,
                "discovered": discovered_count,
                "parsed": parsed_count,
                "parsed_topic_rows": parsed_topic_rows,
                "missing": parsed_topic_rows == 0,
                "partial": parsed_count < discovered_count,
                "errors": errors,
                "skills": seed.get("skills", []),
            }
        )
    known_limitations = [
        (
            f"{root['title']} has {root['discovered']} discovered crawl URLs but "
            f"{root['parsed']} parsed crawl URLs in this extraction pass."
        )
        for root in partial_roots
    ]
    return {
        "generated_at": now_iso(),
        "status": "pass" if not missing_roots and not error_roots and not partial_roots else "partial",
        "expected_root_count": len(seeds.get("roots", [])),
        "discovered_root_count": len(discovered.get("roots", [])) or len(seeds.get("roots", [])),
        "parsed_topic_count": len(rows),
        "missing_roots": missing_roots,
        "error_roots": error_roots,
        "partial_roots": partial_roots,
        "known_limitations": known_limitations,
        "source_roots": source_roots,
    }


def accepted_limitations_ledger_lines(summary: dict[str, Any], overall_status: str) -> list[str]:
    if overall_status != "pass-with-limits":
        return []

    def bucket_lines(bucket: dict[str, Any]) -> list[str]:
        return [
            f"- `{key}`: {value}"
            for key, value in sorted(bucket.items())
        ] or ["- None."]

    return [
        "## Accepted Limitations Ledger",
        "",
        "- `pass-with-limits` is acceptable only because remaining limitations are backed by verified upstream-source absence evidence.",
        "- These are verified upstream-source absences, not completed availability coverage.",
        f"- Total accepted limitation rows: {summary['total_rows']}",
        f"- Unresolved accepted limitation rows: {summary['unresolved_rows']}",
        f"- Missing-availability rows: {summary['missing_availability_rows']}",
        "",
        "### By Source Limitation Reason",
        "",
        *bucket_lines(summary.get("counts_by_source_limitation_reason", {})),
        "",
        "### By Primary Skill",
        "",
        *bucket_lines(summary.get("counts_by_primary_skill", {})),
        "",
        "### By Source Family",
        "",
        *bucket_lines(summary.get("counts_by_source_family", {})),
        "",
    ]


def write_source_quality_report(rows: list[dict[str, Any]], crawl_result: dict[str, Any], coverage: dict[str, Any]) -> None:
    audit = public_safety_audit()
    wwdc = load_or_build_wwdc_sources()
    missing_availability = [
        row for row in rows
        if row.get("availability_status") == "not-published-in-source"
    ]
    verified_missing_availability = [
        row for row in missing_availability
        if row.get("availability_evidence", {}).get("status") == "verified-absent"
        and row.get("availability_evidence", {}).get("verified_absent_reason")
    ]
    unresolved_missing_availability = len(missing_availability) - len(verified_missing_availability)
    synthetic_examples = sum(
        1
        for row in rows
        for example in row.get("examples", [])
        if is_template_example(example)
    )
    real_examples = sum(
        1
        for row in rows
        for example in row.get("examples", [])
        if not is_template_example(example)
    )
    expected_example_rows = [row for row in rows if row_requires_example(row)]
    rows_missing_required_examples = [row for row in expected_example_rows if not row.get("examples")]
    optional_no_example_rows = [row for row in rows if optional_no_example_limitation(row)]
    real_examples_by_skill: Counter[str] = Counter()
    real_examples_by_source_family: Counter[str] = Counter()
    for row in rows:
        row_real_examples = [example for example in row.get("examples", []) if not is_template_example(example)]
        if not row_real_examples:
            continue
        skills = [row.get("primary_skill"), *row.get("secondary_skills", [])]
        for skill in skills:
            if skill:
                real_examples_by_skill[str(skill)] += len(row_real_examples)
        real_examples_by_source_family[str(row.get("source_family", "unknown"))] += len(row_real_examples)
    real_relationships = sum(1 for row in rows if real_relationship_count(row.get("relationships", {})) > 0)
    no_relationship_rows = sum(1 for row in rows if real_relationship_count(row.get("relationships", {})) == 0)
    example_limitation_rows = sum(1 for row in rows if row.get("quality", {}).get("examples") == "limitation")
    verified_limitation_rows = quality_gates.verified_limitation_row_count(rows)
    unresolved_limitation_rows = quality_gates.unresolved_limitation_row_count(rows)
    hidden_partial_rows = quality_gates.hidden_partial_row_count(rows)
    generic_pitfalls = sum(quality_gates.generic_pitfall_count(row) for row in rows)
    generic_content = sum(quality_gates.generic_content_count(row) for row in rows)
    invalid_symbol_signatures = sum(quality_gates.invalid_symbol_signature_count(row) for row in rows)
    symbol_extraction_count = sum(1 for row in rows if row.get("symbols") or row.get("api_signatures"))
    parser_limitation_count = sum(
        1
        for row in rows
        if row.get("source_metadata", {}).get("parser_limitation")
        or row.get("source_metadata", {}).get("verified_no_symbol_reason")
    )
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
    generic_wwdc_examples = generic_wwdc_example_count(wwdc)
    failing_quality_rows = [row for row in rows if quality_gates.row_has_failure(row)]
    generic_rows = [row for row in rows if generic_content_count(row)]
    final_content_counters = quality_gates.final_generated_content_counters(rows, wwdc)
    overall_status = quality_gates.overall_quality_status(
        rows=rows,
        audit_status=str(audit["status"]),
        coverage_status=str(coverage["status"]),
        wwdc_quality_count=wwdc_quality_count,
        wwdc_session_count=len(wwdc.get("sessions", [])),
        crawl_error_count=len(crawl_result.get("errors", [])),
        final_content_counters=final_content_counters,
    )
    if (
        real_examples == 0
        or rows_missing_required_examples
        or generic_wwdc_examples
    ) and overall_status != "fail":
        overall_status = "fail"
    accepted_limitations = quality_gates.accepted_limitations_summary(rows)
    availability_counts = Counter(str(row.get("availability_status", "unknown")) for row in rows)
    platform_counts: Counter[str] = Counter()
    for row in rows:
        platform_counts.update(str(platform) for platform in row.get("platforms", []))
    platform_lines = [
        f"- `{platform}`: {count}"
        for platform, count in sorted(platform_counts.items())
    ] if platform_counts else ["- No platform metadata was extracted."]
    lines = [
        "# Source Quality Report",
        "",
        f"Generated: {now_iso()}",
        "",
        f"Public-safety status: {audit['status']}",
        f"Overall quality status: {overall_status}",
        f"Topic rows: {len(rows)}",
        f"Crawl errors: {len(crawl_result.get('errors', []))}",
        f"Coverage status: {coverage['status']}",
        f"Expected example rows count: {len(expected_example_rows)}",
        f"Real examples count: {real_examples}",
        f"Rows missing required examples count: {len(rows_missing_required_examples)}",
        f"Optional no-example limitation rows count: {len(optional_no_example_rows)}",
        f"Synthetic/template examples count: {synthetic_examples}",
        f"Generic WWDC example count: {generic_wwdc_examples}",
        f"Generic pitfalls count: {generic_pitfalls}",
        f"Generic content count: {generic_content}",
        f"Invalid symbol/signature count: {invalid_symbol_signatures}",
        f"Hidden partial rows count: {hidden_partial_rows}",
        f"Verified limitation rows count: {verified_limitation_rows}",
        f"Unresolved limitation rows count: {unresolved_limitation_rows}",
        f"Real relationships count: {real_relationships}",
        f"No-relationship limitation rows count: {no_relationship_rows}",
        f"Example limitation rows count: {example_limitation_rows}",
        f"Verified missing availability count: {len(verified_missing_availability)}",
        f"Unresolved missing availability count: {unresolved_missing_availability}",
        f"Symbol extraction count: {symbol_extraction_count}",
        f"Parser limitation count: {parser_limitation_count}",
        *[
            f"{label}: {value}"
            for label, value in final_content_counters.items()
        ],
        f"WWDC quality count: {wwdc_quality_count}/{len(wwdc.get('sessions', []))}",
        "",
        "## OS26+/OS27 Focus",
        "",
        f"- OS26+/OS27 availability rows: {sum(1 for row in rows if '26' in json.dumps(row.get('introduced', {})) or '27' in json.dumps(row.get('introduced', {})))}",
        "- Missing availability is reported as a verified limitation, not as passing coverage.",
        "",
        *accepted_limitations_ledger_lines(accepted_limitations, overall_status),
        "## Quality Scorecard By Skill",
        "",
        *quality_scorecard_table(rows, wwdc),
        "",
        "## Real examples by skill",
        "",
        *(
            [f"- `{skill}`: {count}" for skill, count in sorted(real_examples_by_skill.items())]
            or ["- No real examples were generated."]
        ),
        "",
        "## Real examples by source family",
        "",
        *(
            [f"- `{family}`: {count}" for family, count in sorted(real_examples_by_source_family.items())]
            or ["- No real examples were generated."]
        ),
        "",
        "## Availability Status Counts",
        "",
        *[
            f"- `{status}`: {count}"
            for status, count in sorted(availability_counts.items())
        ],
        "",
        "## Platform Counts",
        "",
        *platform_lines,
        "",
        "## Missing Availability",
        "",
        f"- Verified missing availability rows: {len(verified_missing_availability)}",
        f"- Unresolved missing availability rows: {unresolved_missing_availability}",
        *[
            f"- [{row['title']}]({row['source_url']}) -> `{row['primary_skill']}`"
            for row in missing_availability[:12]
        ],
        "",
        "## Per-skill blockers",
        "",
        *per_skill_blocker_lines(rows),
        "",
        "## Top rows needing human audit",
        "",
        *[
            f"- `{row['canonical_id']}` {row['title']}: quality={row.get('quality', {})}"
            for row in (failing_quality_rows or generic_rows or [row for row in rows if quality_gates.limitation_fields(row)])[:12]
        ],
        "",
        "## Stale Or Partial Coverage",
        "",
        f"- Missing roots: {len(coverage.get('missing_roots', []))}",
        f"- Error roots: {len(coverage.get('error_roots', []))}",
        f"- Partial roots: {len(coverage.get('partial_roots', []))}",
        *[
            f"- Partial: {root['title']} parsed {root['parsed']} of {root['discovered']} discovered crawl URLs."
            for root in coverage.get("partial_roots", [])[:12]
        ],
        "",
        "## Known Limitations",
        "",
        *[
            f"- {item}"
            for item in coverage.get("known_limitations", ["No known extraction limitations recorded."])
        ],
        "",
        "- Freshness remains a review prompt; rerun the stable pipeline before relying on beta API names.",
        "",
        "## Public-Safety Status",
        "",
        "- Public-safety audit scans committable files for forbidden raw source paths, raw DocC-like JSON, WWDC transcript-like files, suspicious Apple asset names, large copied code blocks, oversized files, and secret-like patterns.",
        "- Generated fact surfaces contain URLs, hashes, counts, ownership, availability notes, and original summaries only.",
    ]
    write_text(state.REPO_ROOT / "generated" / "source-quality-report.md", "\n".join(lines))
    write_final_review_report(rows, coverage, audit, wwdc, final_content_counters, overall_status)


def quality_scorecard_table(rows: list[dict[str, Any]], wwdc: dict[str, Any]) -> list[str]:
    rows_by_skill: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        rows_by_skill[row["primary_skill"]].append(row)
        for secondary in row.get("secondary_skills", []):
            rows_by_skill[secondary].append(row)
    wwdc_counts: Counter[str] = Counter()
    for session in wwdc.get("sessions", []):
        owner = session.get("owning_skill")
        if owner:
            wwdc_counts[str(owner)] += 1
        for secondary in session.get("secondary_skills", []):
            wwdc_counts[str(secondary)] += 1
    lines = [
        "| Skill | Source roots covered | Topic rows | Rows with availability | Rows with symbols | Rows with examples (real) | Rows with relationships (real) | WWDC sessions mapped | Generic-content count | Limitation count |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for skill in state.SKILLS:
        slug = skill["slug"]
        assigned = rows_by_skill.get(slug, [])
        roots = {row.get("source_root") for row in assigned if row.get("source_root")}
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{slug}`",
                    str(len(roots)),
                    str(len(assigned)),
                    str(sum(1 for row in assigned if row.get("quality", {}).get("availability") == "pass")),
                    str(sum(1 for row in assigned if row.get("symbols"))),
                    str(sum(1 for row in assigned if any(not is_template_example(example) for example in row.get("examples", [])))),
                    str(sum(1 for row in assigned if real_relationship_count(row.get("relationships", {})) > 0)),
                    str(wwdc_counts.get(slug, 0)),
                    str(sum(generic_content_count(row) for row in assigned)),
                    str(sum(len(quality_gates.limitation_fields(row)) for row in assigned)),
                ]
            )
            + " |"
        )
    return lines


def generic_content_count(row: dict[str, Any]) -> int:
    return quality_gates.generic_content_count(row)


def missing_data_count(row: dict[str, Any]) -> int:
    return len(quality_gates.limitation_fields(row)) + len(quality_gates.unresolved_limitation_fields(row))


def per_skill_blocker_lines(rows: list[dict[str, Any]]) -> list[str]:
    lines: list[str] = []
    for skill in state.SKILLS:
        slug = skill["slug"]
        assigned = [
            row
            for row in rows
            if row["primary_skill"] == slug or slug in row.get("secondary_skills", [])
        ]
        blockers = sum(1 for row in assigned if quality_gates.row_has_failure(row))
        unresolved_availability = sum(
            1
            for row in assigned
            if row.get("availability_status") == "not-published-in-source"
            and not row.get("availability_evidence", {}).get("verified_absent_reason")
        )
        lines.append(f"- `{slug}`: {blockers} quality blockers, {unresolved_availability} unresolved availability rows")
    return lines


def find_duplicates(values: Any) -> set[str]:
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return duplicates
