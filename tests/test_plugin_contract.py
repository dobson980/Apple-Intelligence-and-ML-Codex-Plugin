from __future__ import annotations

import json
import inspect
import re
import shutil
import subprocess
import tempfile
import tomllib
from collections import Counter
from pathlib import Path


REQUIRED_SKILLS = [
    "foundation-models",
    "core-ai",
    "core-ml",
    "python-apple-fm-sdk",
    "app-intents-apple-intelligence",
    "visual-intelligence",
    "evaluations",
    "app-intents-testing",
    "music-understanding",
    "apple-ai-media-vision",
    "image-playground",
    "core-spotlight-llm-search",
    "apple-ai-safety-security",
    "apple-ai-performance-debugging",
    "apple-doc-refresh",
]

GENERATED_FILES = [
    "generated/apple-doc-crawl-manifest.json",
    "generated/apple-ai-ml-topic-index.jsonl",
    "generated/freshness-diff.md",
    "generated/coverage-report.md",
    "generated/dedupe-report.json",
    "generated/summary-copyright-audit.json",
    "generated/source-graph.json",
    "generated/apple-ai-ml-availability.jsonl",
    "generated/wwdc-extraction-index.jsonl",
    "generated/extraction-coverage.json",
    "generated/source-quality-report.md",
]

APPLE_DOC_ROOTS = {
    "https://developer.apple.com/documentation/coreml/",
    "https://developer.apple.com/documentation/foundationmodels",
    "https://developer.apple.com/documentation/visualintelligence",
    "https://developer.apple.com/documentation/CoreAI",
    "https://apple.github.io/python-apple-fm-sdk/",
    "https://developer.apple.com/documentation/appintents",
    "https://developer.apple.com/documentation/evaluations",
    "https://developer.apple.com/documentation/AppIntentsTesting",
    "https://developer.apple.com/documentation/MusicUnderstanding",
}

PLAYBOOK_REQUIRED_LISTS = {
    "use_when": 3,
    "required_source_reading": 3,
    "workflow": 5,
    "implementation_patterns": 5,
    "verification": 4,
    "anti_patterns": 4,
}


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def read_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"{path} missing YAML frontmatter"
    end = text.find("\n---\n", 4)
    assert end != -1, f"{path} missing closing YAML frontmatter"
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip('"')
    return fields


def load_json(path: str) -> object:
    return json.loads((repo_root() / path).read_text(encoding="utf-8"))


def read_jsonl(path: str) -> list[dict[str, object]]:
    return [
        json.loads(line)
        for line in (repo_root() / path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def schema_required_and_allowed(path: str) -> tuple[set[str], set[str]]:
    schema = load_json(path)
    assert isinstance(schema, dict)
    required = set(schema["required"])
    allowed = set(schema["properties"])
    return required, allowed


def run_validate(cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["python3", "scripts/apple_doc_pipeline.py", "validate"],
        cwd=cwd or repo_root(),
        text=True,
        capture_output=True,
        check=False,
    )


def copy_validation_repo(tmp_path: Path) -> Path:
    target = tmp_path / "repo"
    shutil.copytree(
        repo_root(),
        target,
        ignore=shutil.ignore_patterns(".git", ".venv", ".cache", "__pycache__", ".pytest_cache"),
    )
    subprocess.run(["git", "init"], cwd=target, check=True, text=True, capture_output=True)
    subprocess.run(["git", "add", "."], cwd=target, check=True, text=True, capture_output=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.email=tests@example.invalid",
            "-c",
            "user.name=Test Fixture",
            "commit",
            "-m",
            "fixture",
        ],
        cwd=target,
        check=True,
        text=True,
        capture_output=True,
    )
    return target


def test_plugin_manifest_contract() -> None:
    manifest = load_json(".codex-plugin/plugin.json")
    assert manifest["name"] == "apple-intelligence-ml"
    assert re.fullmatch(r"\d+\.\d+\.\d+(?:[+-][A-Za-z0-9.-]+)?", manifest["version"])
    assert manifest["license"] == "MIT"
    assert manifest["skills"] == "./skills/"
    assert manifest["interface"]["displayName"] == "Apple Intelligence ML"
    assert 1 <= len(manifest["interface"]["defaultPrompt"]) <= 3
    assert manifest["interface"]["logo"] == "./assets/logo.png"
    assert (repo_root() / "assets/logo.png").exists()
    assert (repo_root() / "assets/plugin-card.png").exists()


def test_root_marketplace_installs_this_plugin() -> None:
    marketplace = load_json(".agents/plugins/marketplace.json")
    assert isinstance(marketplace, dict)
    assert marketplace["name"] == "apple-ai-ml"
    assert marketplace["interface"]["displayName"] == "Apple AI ML"
    assert len(marketplace["plugins"]) == 1
    plugin = marketplace["plugins"][0]
    assert plugin["name"] == "apple-intelligence-ml"
    assert plugin["category"] == "Developer Tools"
    assert plugin["policy"] == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
    assert plugin["source"] == {"source": "local", "path": "./"}
    assert (repo_root() / plugin["source"]["path"] / ".codex-plugin" / "plugin.json").resolve() == (
        repo_root() / ".codex-plugin" / "plugin.json"
    ).resolve()


def test_root_agent_metadata_exists() -> None:
    text = (repo_root() / "agents/openai.yaml").read_text(encoding="utf-8")
    assert 'display_name: "Apple Intelligence ML"' in text
    assert 'default_prompt: "Use @apple-intelligence-ml' in text
    assert "allow_implicit_invocation: true" in text


def test_project_build_metadata_uses_explicit_package_discovery() -> None:
    pyproject = tomllib.loads((repo_root() / "pyproject.toml").read_text(encoding="utf-8"))
    assert pyproject["build-system"]["build-backend"] == "setuptools.build_meta"
    setuptools_config = pyproject["tool"]["setuptools"]
    packages_config = setuptools_config.get("packages")
    has_package_list = isinstance(packages_config, list) and bool(packages_config)
    has_module_list = isinstance(setuptools_config.get("py-modules"), list) and bool(setuptools_config.get("py-modules"))
    has_src_finder = (
        isinstance(packages_config, dict)
        and isinstance(packages_config.get("find"), dict)
        and packages_config["find"].get("where") == ["src"]
    )
    src_package_exists = (repo_root() / "src" / "apple_ai_ml_plugin_pipeline").exists()
    has_script_only_package_opt_out = isinstance(packages_config, list) and packages_config == [] and not src_package_exists
    assert has_package_list or has_module_list or has_src_finder or has_script_only_package_opt_out


def test_required_skills_are_valid_and_have_metadata() -> None:
    for slug in REQUIRED_SKILLS:
        skill_dir = repo_root() / "skills" / slug
        frontmatter = read_frontmatter(skill_dir / "SKILL.md")
        assert frontmatter == {
            "name": slug,
            "description": frontmatter["description"],
        }
        assert slug.replace("-", " ")[:12].split()[0] in frontmatter["description"].lower()
        body = (skill_dir / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
        assert "public-repo-safe" in body
        assert "references/index.md" in body
        agent_yaml = (skill_dir / "agents/openai.yaml").read_text(encoding="utf-8")
        assert f"$${slug}" not in agent_yaml
        assert f"${slug}" in agent_yaml
        assert "allow_implicit_invocation: true" in agent_yaml
        assert (skill_dir / "references/index.md").exists()
        assert (repo_root() / "assets" / "skills" / f"{slug}.png").exists()


def test_skill_playbooks_are_deep_and_task_oriented() -> None:
    playbook_dir = repo_root() / "sources" / "skill-playbooks"
    for slug in REQUIRED_SKILLS:
        path = playbook_dir / f"{slug}.json"
        assert path.exists(), f"missing playbook: {path.relative_to(repo_root())}"
        playbook = json.loads(path.read_text(encoding="utf-8"))
        assert playbook["slug"] == slug
        for key, minimum in PLAYBOOK_REQUIRED_LISTS.items():
            items = playbook.get(key)
            assert isinstance(items, list), f"{slug}.{key} must be a list"
            assert len(items) >= minimum, f"{slug}.{key} needs at least {minimum} entries"
            for item in items:
                if isinstance(item, dict):
                    text = " ".join(str(value) for value in item.values())
                else:
                    text = str(item)
                assert 35 <= len(text) <= 900, f"{slug}.{key} entry is too thin or too large"
        for pattern in playbook["implementation_patterns"]:
            assert {"title", "guidance"} <= set(pattern), f"{slug} pattern missing title/guidance"
        assert "references/index.md" not in json.dumps(playbook), f"{slug} playbook should not point at itself as source evidence"


def test_generated_skills_include_playbook_workflow_sections() -> None:
    for slug in REQUIRED_SKILLS:
        body = (repo_root() / "skills" / slug / "SKILL.md").read_text(encoding="utf-8")
        assert "## When To Use" in body
        assert "## Required Source Reading" in body
        assert "## Workflow" in body
        assert "## Verification" in body
        assert "## Anti-Patterns" in body
        assert len(body.splitlines()) <= 95, f"{slug} SKILL.md should stay compact"


def test_generated_references_include_deep_playbook_sections() -> None:
    topic_rows = read_jsonl("generated/apple-ai-ml-topic-index.jsonl")
    wwdc = load_json("sources/wwdc-sources.json")
    wwdc_owner_skills = {session["owning_skill"] for session in wwdc["sessions"]}
    for slug in REQUIRED_SKILLS:
        text = (repo_root() / "skills" / slug / "references" / "index.md").read_text(encoding="utf-8")
        assert "## Implementation Playbook" in text
        assert "## Verification Matrix" in text
        assert "## Anti-Patterns" in text
        assert "## Source Families" in text
        assert "## Source Topics" in text
        assert len(text.splitlines()) >= 65, f"{slug} reference is too shallow"
        assigned_rows = [
            row for row in topic_rows
            if row["primary_skill"] == slug or slug in row.get("secondary_skills", [])
        ]
        if assigned_rows:
            assert "Availability:" in text, f"{slug} reference should expose availability notes"
            assert "generated/apple-ai-ml-availability.jsonl" in text, f"{slug} reference should route to full availability surface"
        if len(assigned_rows) > 18:
            assert f"Showing 18 of {len(assigned_rows)} assigned topic rows" in text
            assert "generated/apple-ai-ml-topic-index.jsonl" in text
        if slug in wwdc_owner_skills:
            assert "Source family: `wwdc`" in text
            assert "Digest: `" in text
        if slug == "apple-doc-refresh":
            assert "## Refresh Source Surfaces" in text
            assert "sources/apple-doc-seeds.json" in text
            assert "generated/source-graph.json" in text


def test_source_seed_roots_and_wwdc_manifest() -> None:
    seeds = load_json("sources/apple-doc-seeds.json")
    roots = {entry["url"] for entry in seeds["roots"]}
    assert APPLE_DOC_ROOTS <= roots
    assert any(any(skill.startswith("core-spotlight") for skill in entry["skills"]) for entry in seeds["roots"])
    assert any("apple-ai-media-vision" in entry["skills"] for entry in seeds["roots"])
    image_playground = next(entry for entry in seeds["roots"] if entry["title"] == "Image Playground")
    assert image_playground["skills"][:2] == ["image-playground", "apple-ai-media-vision"]
    wwdc = load_json("sources/wwdc-sources.json")
    assert wwdc["corpus_path"] == "Foundation Models and CoreML"
    assert wwdc["source_path_env"] == "APPLE_WWDC_CORPUS"
    assert "/Users/" not in json.dumps(wwdc)
    assert len(wwdc["sessions"]) >= 20
    assert wwdc["file_count"] >= 70
    assert len(wwdc["files"]) == wwdc["file_count"]
    assert not any(Path(item["path"]).name.startswith(".") for item in wwdc["files"])
    assert any(
        item["original_name"] != item["normalized_name"] and item["normalized_name"] == "Code Examples.swift"
        for item in wwdc["files"]
    )


def test_documentation_and_ci_surfaces_route_to_validation_workflow() -> None:
    readme = (repo_root() / "README.md").read_text(encoding="utf-8")
    docs_index = repo_root() / "docs" / "index.md"
    refresh_runbook = repo_root() / "docs" / "runbooks" / "source-refresh.md"
    completion_plan = repo_root() / "docs" / "superpowers" / "plans" / "2026-07-02-apple-ai-ml-plugin-completion.md"
    ci_workflow = repo_root() / ".github" / "workflows" / "ci.yml"

    for path in [docs_index, refresh_runbook, completion_plan, ci_workflow]:
        assert path.exists(), f"missing documentation or CI surface: {path.relative_to(repo_root())}"

    assert "not affiliated with Apple" in readme
    assert "generated/extraction-coverage.json" in readme
    assert "scripts/apple_doc_pipeline.py all" in refresh_runbook.read_text(encoding="utf-8")
    assert "Coverage status: pass" in completion_plan.read_text(encoding="utf-8")
    workflow = ci_workflow.read_text(encoding="utf-8")
    assert "scripts/apple_doc_pipeline.py validate" in workflow
    assert "pytest -q" in workflow


def test_generated_artifacts_are_complete_and_public_safe() -> None:
    for generated in GENERATED_FILES:
        assert (repo_root() / generated).exists(), f"missing {generated}"
    manifest = load_json("generated/apple-doc-crawl-manifest.json")
    assert manifest["status"] == "generated"
    assert manifest["error_count"] == 0
    assert manifest["skipped_count"] == 0
    assert manifest["fetched_count"] == manifest["crawl_url_count"]
    assert manifest["raw_cache_committed"] is False
    dedupe = load_json("generated/dedupe-report.json")
    assert dedupe["duplicate_canonical_ids"] == []
    audit = load_json("generated/summary-copyright-audit.json")
    assert audit["status"] == "pass"
    assert audit["raw_apple_docs_committed"] is False
    assert audit["apple_images_committed"] is False
    assert audit["large_copied_sample_blocks"] is False
    assert audit["raw_wwdc_transcripts_committed"] is False
    assert audit["secret_patterns_found"] is False
    assert audit["scanned_file_count"] >= 50
    assert audit["forbidden_findings"] == []
    from apple_ai_ml_plugin_pipeline.reports import public_safety_audit

    current_audit = public_safety_audit()
    assert current_audit["status"] == "pass"
    assert current_audit["forbidden_findings"] == []


def test_generated_fact_surfaces_are_structured_and_public_safe() -> None:
    source_graph = load_json("generated/source-graph.json")
    assert source_graph["status_counts"]["error"] == 0
    assert source_graph["root_count"] >= len(APPLE_DOC_ROOTS)
    assert source_graph["crawl_url_count"] >= source_graph["root_count"]
    assert source_graph["raw_cache_committed"] is False
    assert source_graph["roots"]
    assert all("source_url" not in error or error["source_url"].startswith("https://") for error in source_graph["errors"])
    image_playground_graph = next(root for root in source_graph["roots"] if root["title"] == "Image Playground")
    assert image_playground_graph["skills"][:2] == ["image-playground", "apple-ai-media-vision"]

    availability_rows = read_jsonl("generated/apple-ai-ml-availability.jsonl")
    topic_rows = read_jsonl("generated/apple-ai-ml-topic-index.jsonl")
    assert len(availability_rows) == len(topic_rows)
    assert {row["canonical_id"] for row in availability_rows} == {row["canonical_id"] for row in topic_rows}
    assert all(row["public_safe"] is True for row in availability_rows)
    assert all(row["availability"] for row in availability_rows)

    wwdc_rows = read_jsonl("generated/wwdc-extraction-index.jsonl")
    wwdc = load_json("sources/wwdc-sources.json")
    assert len(wwdc_rows) == len(wwdc["sessions"])
    assert all("transcript" not in json.dumps(row).lower() for row in wwdc_rows)
    assert all(row["public_safe"] is True and re.fullmatch(r"[0-9a-f]{64}", row["digest_hash"]) for row in wwdc_rows)

    coverage = load_json("generated/extraction-coverage.json")
    assert coverage["status"] in {"pass", "partial"}
    assert coverage["expected_root_count"] >= len(APPLE_DOC_ROOTS)
    assert coverage["missing_roots"] == []
    assert coverage["error_roots"] == []
    assert coverage["source_roots"]
    if coverage["status"] == "partial":
        assert coverage["partial_roots"]
        assert coverage["known_limitations"]

    report = (repo_root() / "generated/source-quality-report.md").read_text(encoding="utf-8")
    coverage_report = (repo_root() / "generated/coverage-report.md").read_text(encoding="utf-8")
    assert "# Source Quality Report" in report
    assert "Public-safety status: pass" in report
    assert f"Coverage status: {coverage['status']}" in report
    assert "Missing Availability" in report
    assert "## Quality Scorecard By Skill" in report
    assert "Rows with availability" in report
    assert "Rows with symbols" in report
    assert "Rows with examples" in report
    assert "Rows with relationships" in report
    assert "Generic-content count" in report
    assert "## Availability Status Counts" in report
    assert "## Platform Counts" in report
    assert "## Quality Scorecard By Skill" in coverage_report


def test_topic_index_rows_match_topic_record_schema_contract() -> None:
    required, allowed = schema_required_and_allowed("schemas/topic-record.schema.json")
    rows = read_jsonl("generated/apple-ai-ml-topic-index.jsonl")

    assert rows
    for row in rows:
        missing = required - set(row)
        extra = set(row) - allowed
        assert not missing, f"{row.get('canonical_id', '<unknown>')} missing schema fields: {sorted(missing)}"
        assert not extra, f"{row.get('canonical_id', '<unknown>')} has non-schema fields: {sorted(extra)}"
        assert row["primary_skill"] in REQUIRED_SKILLS
        assert isinstance(row["source_metadata"], dict) and row["source_metadata"]
        assert isinstance(row["source_root"], str) and row["source_root"].startswith("https://")
        assert isinstance(row["content_hash"], str) and re.fullmatch(r"[0-9a-f]{64}", row["content_hash"])
        assert row["extraction_status"] in {"parsed", "partial", "excluded", "failed"}
        assert isinstance(row["implementation_guidance"], list) and row["implementation_guidance"]
        assert isinstance(row["pitfalls"], list) and row["pitfalls"]
        assert isinstance(row["examples"], list)
        assert isinstance(row["relationships"], dict)


def test_phase6_topic_record_schema_v6_requires_evidence_and_quality_fields() -> None:
    schema = load_json("schemas/topic-record.schema.json")
    required = set(schema["required"])
    properties = set(schema["properties"])
    phase6_fields = {
        "summary_evidence",
        "availability_evidence",
        "example_evidence",
        "relationship_evidence",
        "quality",
    }

    assert schema["properties"]["schema_version"]["const"] == 6
    assert schema["$defs"]["qualityStatus"]["enum"] == ["pass", "limitation", "fail"]
    assert phase6_fields <= required
    assert phase6_fields <= properties
    example_required = set(schema["$defs"]["example"]["required"])
    assert {
        "recipe_key",
        "recipe_skills",
        "recipe_source_families",
        "domain_match_reason",
    } <= example_required


def test_generated_rows_and_references_have_no_placeholder_guidance() -> None:
    placeholder_patterns = [
        " is tracked as a ",
        "Use the linked source to verify",
        "Verify platform and OS availability in the linked source",
        "Distilled local WWDC corpus note",
    ]
    generated_texts: list[tuple[str, str]] = []
    for row in read_jsonl("generated/apple-ai-ml-topic-index.jsonl"):
        generated_texts.append((str(row["canonical_id"]), json.dumps(row, sort_keys=True)))
    for path in sorted((repo_root() / "skills").glob("*/references/index.md")):
        generated_texts.append((str(path.relative_to(repo_root())), path.read_text(encoding="utf-8")))
    generated_texts.append(("references/wwdc-index.md", (repo_root() / "references/wwdc-index.md").read_text(encoding="utf-8")))

    for label, text in generated_texts:
        for pattern in placeholder_patterns:
            assert pattern not in text, f"{label} contains placeholder pattern: {pattern}"


def test_generated_topic_rows_meet_phase6_quality_gates() -> None:
    rows = read_jsonl("generated/apple-ai-ml-topic-index.jsonl")

    assert rows
    assert not any("metadata for" in row["summary"].lower() for row in rows)
    assert not any("metadata for" in json.dumps(row, sort_keys=True).lower() for row in rows)
    assert not any(
        re.search(r"\b(documents|maps|covers)\s+[A-Za-z0-9_`., -]+$", row["summary"], re.IGNORECASE)
        for row in rows
    )
    assert not any(
        any(str(item).startswith("Use for ") for item in row["implementation_guidance"])
        for row in rows
    )
    assert not any(row["pitfalls"] == ["Do not infer missing availability."] for row in rows)
    assert not any(
        "Build a focused workflow around" in json.dumps(row.get("examples", []), sort_keys=True)
        or "Build the smallest SDK workflow" in json.dumps(row.get("examples", []), sort_keys=True)
        for row in rows
    )
    assert all(
        row["examples"] or row["quality"]["examples"] == "limitation"
        for row in rows
    )
    assert all(row["relationships"] for row in rows)
    assert all(
        row["quality"]["relationships"] == "pass" or row["relationship_evidence"]
        for row in rows
    )
    assert all(
        row["symbols"] or row["source_metadata"].get("symbol_limitation")
        for row in rows
    )

    missing_availability = [
        row for row in rows
        if row["availability_status"] == "not-published-in-source"
    ]
    assert len(missing_availability) < 1000
    assert len(rows) - len(missing_availability) >= 600
    allowed_limitations = {
        "availability-not-present-in-source",
        "availability-mentioned-only-in-prose",
        "beta-without-version",
        "platform-present-without-version",
        "sdk-docs-no-platform-table",
    }
    assert all(row["source_limitations"] for row in missing_availability)
    assert all(
        set(row["source_limitations"]) <= allowed_limitations
        for row in rows
    )


def test_availability_rows_use_structured_status_and_source_limitations() -> None:
    rows = read_jsonl("generated/apple-ai-ml-availability.jsonl")

    assert rows
    for row in rows:
        assert row["availability_status"] in {"metadata-present", "not-published-in-source", "beta-mentioned", "deprecated"}
        assert row["availability_status"] != "verify-source"
        assert "Verify platform and OS availability" not in str(row["availability"])
        assert "Use the linked source to verify" not in str(row["availability"])
        assert "platforms" in row and isinstance(row["platforms"], list)
        assert "source_limitations" in row and isinstance(row["source_limitations"], list)
        if row["availability_status"] == "not-published-in-source":
            assert row["source_limitations"], f"{row['canonical_id']} needs a missing-metadata reason"


def test_wwdc_manifest_summaries_are_content_derived_and_public_safe() -> None:
    manifest = load_json("sources/wwdc-sources.json")
    all_takeaways: list[str] = []

    assert manifest["sessions"]
    for session in manifest["sessions"]:
        summary = session["transcript_summary"]
        assert "Distilled local WWDC corpus note" not in summary
        assert "transcript" not in summary.lower()
        assert "content_cues" in session and len(session["content_cues"]) >= 3
        assert not any("session cue" in cue for cue in session["content_cues"])
        assert not any(
            any(low_value in cue for low_value in ["good morning", "welcome", "my name", "engineer", "evangelist"])
            for cue in session["content_cues"]
        )
        assert "takeaways" in session and len(session["takeaways"]) >= 3
        assert all(20 <= len(item) <= 180 for item in session["takeaways"])
        all_takeaways.extend(session["takeaways"])
    repeated = [item for item, count in Counter(all_takeaways).items() if count > 3]
    assert repeated == []


def test_validate_fails_when_availability_surface_is_stale(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "apple-ai-ml-availability.jsonl"
    original = path.read_text(encoding="utf-8")
    lines = [line for line in original.splitlines() if line.strip()]
    path.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "Availability surface is stale" in result.stderr


def test_validate_fails_when_availability_row_content_is_stale(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "apple-ai-ml-availability.jsonl"
    original = path.read_text(encoding="utf-8")
    rows = [json.loads(line) for line in original.splitlines() if line.strip()]
    rows[0]["title"] = "Plausible But Stale Availability Title"
    rows[0]["source_url"] = "https://developer.apple.com/documentation/stale-but-plausible"
    rows[0]["semantic_hash"] = "a" * 64
    path.write_text("\n".join(json.dumps(row, sort_keys=True) for row in rows) + "\n", encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "Availability surface is stale" in result.stderr


def test_validate_fails_when_wwdc_extraction_index_is_stale(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "wwdc-extraction-index.jsonl"
    original = path.read_text(encoding="utf-8")
    lines = [line for line in original.splitlines() if line.strip()]
    path.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "WWDC extraction index is stale" in result.stderr


def test_validate_fails_when_wwdc_extraction_row_content_is_stale(tmp_path: Path) -> None:
    from apple_ai_ml_plugin_pipeline.validation import wwdc_digest_for_row

    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "wwdc-extraction-index.jsonl"
    original = path.read_text(encoding="utf-8")
    rows = [json.loads(line) for line in original.splitlines() if line.strip()]
    rows[0]["title"] = "Plausible But Stale WWDC Session"
    rows[0]["owning_skill"] = "foundation-models"
    rows[0]["digest_hash"] = wwdc_digest_for_row(rows[0])
    path.write_text("\n".join(json.dumps(row, sort_keys=True) for row in rows) + "\n", encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "WWDC extraction index is stale" in result.stderr


def test_extraction_coverage_reports_partial_when_discovered_topics_exceed_parsed_topics() -> None:
    from apple_ai_ml_plugin_pipeline.reports import extraction_coverage

    seeds = {
        "roots": [
            {
                "title": "Fake Root",
                "url": "https://developer.apple.com/documentation/fakeroot",
                "endpoint": "https://developer.apple.com/tutorials/data/documentation/fakeroot.json",
                "skills": ["foundation-models"],
            }
        ]
    }
    discovered = {
        "roots": [
            {
                "seed": seeds["roots"][0],
                "crawl_urls": [
                    "https://developer.apple.com/tutorials/data/documentation/fakeroot.json",
                    "https://developer.apple.com/tutorials/data/documentation/fakeroot/one.json",
                    "https://developer.apple.com/tutorials/data/documentation/fakeroot/two.json",
                ],
            }
        ]
    }
    rows = [
        {
            "source_url": "https://developer.apple.com/documentation/fakeroot",
            "canonical_id": "documentation-fakeroot",
        }
    ]

    coverage = extraction_coverage(rows, {"errors": []}, seeds, discovered)

    assert coverage["status"] == "partial"
    assert coverage["partial_roots"]
    assert coverage["partial_roots"][0]["discovered"] == 3
    assert coverage["partial_roots"][0]["parsed"] == 1


def test_extraction_coverage_counts_parsed_crawl_endpoints_not_topic_rows() -> None:
    from apple_ai_ml_plugin_pipeline.reports import extraction_coverage

    root_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakeroot.json"
    child_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakeroot/one.json"
    missing_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakeroot/two.json"
    seeds = {
        "roots": [
            {
                "title": "Fake Root",
                "url": "https://developer.apple.com/documentation/fakeroot",
                "endpoint": root_endpoint,
                "skills": ["foundation-models"],
            }
        ]
    }
    discovered = {
        "roots": [
            {
                "seed": seeds["roots"][0],
                "crawl_urls": [root_endpoint, child_endpoint, missing_endpoint],
            }
        ]
    }
    rows = [
        {
            "source_url": f"https://developer.apple.com/documentation/fakeroot/item-{index}",
            "canonical_id": f"documentation-fakeroot-item-{index}",
            "crawl_endpoints": [root_endpoint],
        }
        for index in range(6)
    ]

    coverage = extraction_coverage(rows, {"errors": []}, seeds, discovered)

    assert coverage["status"] == "partial"
    assert coverage["source_roots"][0]["parsed"] == 1
    assert coverage["source_roots"][0]["parsed_topic_rows"] == 6
    assert coverage["partial_roots"][0]["missing_count"] == 2


def test_extraction_coverage_matches_docc_roots_case_insensitively() -> None:
    from apple_ai_ml_plugin_pipeline.reports import extraction_coverage

    seeds = {
        "roots": [
            {
                "title": "FakeKit",
                "url": "https://developer.apple.com/documentation/FakeKit",
                "endpoint": "https://developer.apple.com/tutorials/data/documentation/fakekit.json",
                "skills": ["foundation-models"],
            }
        ]
    }
    discovered = {
        "roots": [
            {
                "seed": seeds["roots"][0],
                "crawl_urls": [
                    "https://developer.apple.com/tutorials/data/documentation/fakekit.json",
                    "https://developer.apple.com/tutorials/data/documentation/fakekit/fakesession.json",
                ],
            }
        ]
    }
    rows = [
        {
            "source_url": "https://developer.apple.com/documentation/fakekit",
            "canonical_id": "documentation-fakekit",
        },
        {
            "source_url": "https://developer.apple.com/documentation/fakekit/fakesession",
            "canonical_id": "documentation-fakekit-fakesession",
        },
    ]

    coverage = extraction_coverage(rows, {"errors": []}, seeds, discovered)

    assert coverage["status"] == "pass"
    assert coverage["source_roots"][0]["parsed"] == 2
    assert coverage["partial_roots"] == []


def test_extraction_coverage_uses_longest_source_root_match() -> None:
    from apple_ai_ml_plugin_pipeline.reports import extraction_coverage

    parent_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit.json"
    child_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit/feature.json"
    seeds = {
        "roots": [
            {
                "title": "FakeKit",
                "url": "https://developer.apple.com/documentation/fakekit",
                "endpoint": parent_endpoint,
                "skills": ["foundation-models"],
            },
            {
                "title": "FakeKit Feature",
                "url": "https://developer.apple.com/documentation/fakekit/feature",
                "endpoint": child_endpoint,
                "skills": ["core-ml"],
            },
        ]
    }
    discovered = {
        "roots": [
            {"seed": seeds["roots"][0], "crawl_urls": [parent_endpoint]},
            {"seed": seeds["roots"][1], "crawl_urls": [child_endpoint]},
        ]
    }
    rows = [
        {
            "source_url": "https://developer.apple.com/documentation/fakekit/feature/tool",
            "canonical_id": "documentation-fakekit-feature-tool",
            "crawl_endpoints": [child_endpoint],
        }
    ]

    coverage = extraction_coverage(rows, {"errors": []}, seeds, discovered)
    by_root = {root["source_root"]: root for root in coverage["source_roots"]}

    assert by_root["https://developer.apple.com/documentation/fakekit"]["parsed"] == 0
    assert by_root["https://developer.apple.com/documentation/fakekit/feature"]["parsed"] == 1


def test_validate_fails_when_source_graph_seed_ownership_is_stale(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "source-graph.json"
    original = path.read_text(encoding="utf-8")
    graph = json.loads(original)
    image_playground = next(root for root in graph["roots"] if root["title"] == "Image Playground")
    image_playground["skills"] = ["apple-ai-media-vision"]
    path.write_text(json.dumps(graph, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "Source graph is stale" in result.stderr


def test_validate_recomputes_public_safety_scan(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    marker = repo / "temporary-secret-scan.txt"
    marker.write_text("api_" + 'key = "' + "12345678901234567890" + '"\n', encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "Copyright audit did not pass" in result.stderr


def test_validate_requires_generated_fact_surfaces(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "source-quality-report.md"
    path.unlink()
    result = run_validate(repo)
    assert result.returncode != 0
    assert "source-quality-report.md" in result.stderr


def test_validate_fails_when_coverage_report_is_stale(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "coverage-report.md"
    original = path.read_text(encoding="utf-8")
    path.write_text(original.replace("topics", "stale-topics", 1), encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "Coverage report is stale" in result.stderr


def test_validate_fails_when_source_quality_headline_counter_is_stale(tmp_path: Path) -> None:
    repo = copy_validation_repo(tmp_path)
    path = repo / "generated" / "source-quality-report.md"
    original = path.read_text(encoding="utf-8")
    path.write_text(original.replace("Real relationships count:", "Real relationships count: 999999 #", 1), encoding="utf-8")
    result = run_validate(repo)
    assert result.returncode != 0
    assert "Real relationships count" in result.stderr


def test_script_source_family_keeps_wwdc_videos_distinct() -> None:
    from apple_ai_ml_plugin_pipeline.io_utils import source_family_for_url

    assert source_family_for_url("https://developer.apple.com/videos/play/wwdc2024/10123/") == "wwdc"


def test_topic_index_rows_have_provenance_and_assignments() -> None:
    index_path = repo_root() / "generated/apple-ai-ml-topic-index.jsonl"
    rows = [
        json.loads(line)
        for line in index_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(rows) >= 30
    seen_ids: set[str] = set()
    seen_urls: set[str] = set()
    for row in rows:
        assert row["canonical_id"] not in seen_ids
        seen_ids.add(row["canonical_id"])
        assert row["source_url"] not in seen_urls
        seen_urls.add(row["source_url"])
        assert row["title"]
        assert row["source_url"].startswith(("https://developer.apple.com/", "https://apple.github.io/", "https://github.com/apple/", "https://github.com/ml-explore/"))
        assert row["primary_skill"] in REQUIRED_SKILLS
        assert re.fullmatch(r"[0-9a-f]{64}", row["semantic_hash"])
        assert 20 <= len(row["summary"]) <= 520
        assert "\n\n" not in row["summary"]
    families = {row["source_family"] for row in rows}
    assert "coreai-torch" in families
    assert "coreai-optimization" in families
    assert not any(row["source_family"] == "python-apple-fm-sdk" and "coreai" in row["source_url"] for row in rows)
    skill_coverage = {slug: 0 for slug in REQUIRED_SKILLS}
    for row in rows:
        skill_coverage[row["primary_skill"]] += 1
        for secondary in row.get("secondary_skills", []):
            skill_coverage[secondary] += 1
    for slug, count in skill_coverage.items():
        if slug != "apple-doc-refresh":
            assert count > 0, f"{slug} should have primary or secondary source coverage"


def test_public_content_does_not_commit_raw_source_cache() -> None:
    forbidden_dirs = [
        ".cache/apple-docs/raw",
        ".cache/apple-docs/docc",
        ".cache/wwdc/raw",
        "raw",
    ]
    committable = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=repo_root(),
        text=True,
    ).splitlines()
    for rel in forbidden_dirs:
        assert not any(path == rel or path.startswith(rel + "/") for path in committable), f"raw cache path would be committed: {rel}"
    large_generated_allowlist = {
        "generated/apple-ai-ml-topic-index.jsonl",
        "generated/apple-ai-ml-availability.jsonl",
        "generated/source-graph.json",
    }
    for rel in committable:
        path = repo_root() / rel
        if path.is_file() and rel not in large_generated_allowlist:
            assert path.stat().st_size < 2_000_000, f"unexpected large tracked file: {path}"


if __name__ == "__main__":
    failures: list[str] = []
    for name, value in sorted(globals().items()):
        if name.startswith("test_") and callable(value):
            try:
                signature = inspect.signature(value)
                if "tmp_path" in signature.parameters:
                    with tempfile.TemporaryDirectory(prefix=f"{name}-") as tmp_dir:
                        value(tmp_path=Path(tmp_dir))
                else:
                    value()
            except Exception as exc:  # noqa: BLE001 - compact dependency-free runner.
                failures.append(f"{name}: {exc}")
    if failures:
        raise SystemExit("\n".join(failures))
