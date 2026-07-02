from __future__ import annotations

import json
import re
import subprocess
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


def test_root_agent_metadata_exists() -> None:
    text = (repo_root() / "agents/openai.yaml").read_text(encoding="utf-8")
    assert 'display_name: "Apple Intelligence ML"' in text
    assert 'default_prompt: "Use @apple-intelligence-ml' in text
    assert "allow_implicit_invocation: true" in text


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
    for slug in REQUIRED_SKILLS:
        text = (repo_root() / "skills" / slug / "references" / "index.md").read_text(encoding="utf-8")
        assert "## Implementation Playbook" in text
        assert "## Verification Matrix" in text
        assert "## Anti-Patterns" in text
        assert "## Source Families" in text
        assert "## Source Topics" in text
        assert len(text.splitlines()) >= 65, f"{slug} reference is too shallow"


def test_source_seed_roots_and_wwdc_manifest() -> None:
    seeds = load_json("sources/apple-doc-seeds.json")
    roots = {entry["url"] for entry in seeds["roots"]}
    assert APPLE_DOC_ROOTS <= roots
    assert any(any(skill.startswith("core-spotlight") for skill in entry["skills"]) for entry in seeds["roots"])
    assert any("apple-ai-media-vision" in entry["skills"] for entry in seeds["roots"])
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
    from scripts.apple_doc_pipeline import public_safety_audit

    current_audit = public_safety_audit()
    assert current_audit["status"] == "pass"
    assert current_audit["forbidden_findings"] == []


def test_validate_recomputes_public_safety_scan() -> None:
    marker = repo_root() / "temporary-secret-scan.txt"
    marker.write_text("api_" + 'key = "' + "12345678901234567890" + '"\n', encoding="utf-8")
    try:
        result = subprocess.run(
            ["python3", "scripts/apple_doc_pipeline.py", "validate"],
            cwd=repo_root(),
            text=True,
            capture_output=True,
            check=False,
        )
        assert result.returncode != 0
        assert "Copyright audit did not pass" in result.stderr
    finally:
        marker.unlink(missing_ok=True)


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
        assert row["skill"] in REQUIRED_SKILLS
        assert re.fullmatch(r"[0-9a-f]{64}", row["semantic_hash"])
        assert 20 <= len(row["summary"]) <= 520
        assert "\n\n" not in row["summary"]
    families = {row["source_family"] for row in rows}
    assert "coreai-torch" in families
    assert "coreai-optimization" in families
    assert not any(row["source_family"] == "python-apple-fm-sdk" and "coreai" in row["source_url"] for row in rows)
    skill_coverage = {slug: 0 for slug in REQUIRED_SKILLS}
    for row in rows:
        skill_coverage[row["skill"]] += 1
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
    for rel in committable:
        path = repo_root() / rel
        if path.is_file():
            assert path.stat().st_size < 2_000_000, f"unexpected large tracked file: {path}"


if __name__ == "__main__":
    failures: list[str] = []
    for name, value in sorted(globals().items()):
        if name.startswith("test_") and callable(value):
            try:
                value()
            except Exception as exc:  # noqa: BLE001 - compact dependency-free runner.
                failures.append(f"{name}: {exc}")
    if failures:
        raise SystemExit("\n".join(failures))
