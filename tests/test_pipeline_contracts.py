from __future__ import annotations

import importlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest


SCHEMA_FILES = {
    "apple-doc-seeds.schema.json": {"schema_version", "policy", "roots"},
    "topic-record.schema.json": {
        "schema_version",
        "canonical_id",
        "source_url",
        "source_family",
        "source_metadata",
        "source_root",
        "title",
        "kind",
        "primary_skill",
        "secondary_skills",
        "tags",
        "availability",
        "availability_status",
        "platforms",
        "introduced",
        "deprecated",
        "beta",
        "source_limitations",
        "api_signatures",
        "symbols",
        "summary",
        "summary_evidence",
        "availability_evidence",
        "implementation_guidance",
        "pitfalls",
        "examples",
        "example_evidence",
        "relationships",
        "relationship_evidence",
        "quality",
        "semantic_hash",
        "content_hash",
        "extraction_status",
    },
    "wwdc-sources.schema.json": {"corpus_path", "file_count", "files", "sessions", "source_path_env"},
    "coverage-report.schema.json": {
        "status",
        "generated_at",
        "expected_roots",
        "discovered_roots",
        "expected_topics",
        "covered_topics",
        "missing_roots",
        "missing_topics",
        "unassigned_topics",
    },
    "skill-manifest.schema.json": {
        "slug",
        "display_name",
        "description",
        "source_families",
        "source_topics",
        "reference_path",
        "semantic_hashes",
        "public_repo_safe",
    },
}


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def import_attr(module_name: str, attr_name: str) -> Any:
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        expected_missing = {module_name, module_name.split(".")[0]}
        if exc.name in expected_missing:
            pytest.fail(f"planned pipeline module is missing: {module_name} ({exc})")
        raise
    try:
        return getattr(module, attr_name)
    except AttributeError:
        pytest.fail(f"planned pipeline API is missing: {module_name}.{attr_name}")


def field(record: Any, name: str) -> Any:
    if isinstance(record, dict):
        return record[name]
    return getattr(record, name)


def test_schema_files_are_valid_json_schema_contracts() -> None:
    for filename, required in SCHEMA_FILES.items():
        path = repo_root() / "schemas" / filename
        schema = json.loads(path.read_text(encoding="utf-8"))
        assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        assert schema["title"]
        assert schema["type"] == "object"
        assert set(schema["required"]) == required
        assert set(schema["properties"]) >= required


def test_docc_discovery_parses_recursive_child_topics() -> None:
    discover_source_graph = import_attr("apple_ai_ml_plugin_pipeline.docc", "discover_source_graph")
    parse_topic_records = import_attr("apple_ai_ml_plugin_pipeline.docc", "parse_topic_records")

    root_url = "https://developer.apple.com/documentation/fakekit"
    endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit.json"
    child_url = "https://developer.apple.com/documentation/fakekit/fakesession"
    child_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit/fakesession.json"
    nested_url = "https://developer.apple.com/documentation/fakekit/fakesession/nestedtool"
    nested_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit/fakesession/nestedtool.json"
    fake_pages = {
        endpoint: {
            "identifier": "doc://example/FakeKit",
            "title": "FakeKit",
            "kind": "collection",
            "url": root_url,
            "topicSections": [{"title": "Symbols", "identifiers": ["doc://example/FakeKit/FakeSession"]}],
            "references": {
                "doc://example/FakeKit/FakeSession": {
                    "identifier": "doc://example/FakeKit/FakeSession",
                    "title": "FakeSession",
                    "kind": "symbol",
                    "url": "/documentation/fakekit/fakesession",
                },
            },
        },
        child_endpoint: {
            "identifier": "doc://example/FakeKit/FakeSession",
            "title": "FakeSession",
            "kind": "symbol",
            "url": child_url,
            "topicSections": [{"title": "Nested APIs", "identifiers": ["doc://example/FakeKit/FakeSession/NestedTool"]}],
            "references": {
                "doc://example/FakeKit/FakeSession/NestedTool": {
                    "identifier": "doc://example/FakeKit/FakeSession/NestedTool",
                    "title": "NestedTool",
                    "kind": "symbol",
                    "url": "/documentation/fakekit/fakesession/nestedtool",
                    "abstract": [{"type": "text", "text": "Creates a deterministic nested fake tool result."}],
                },
            },
        },
        nested_endpoint: {
            "identifier": "doc://example/FakeKit/FakeSession/NestedTool",
            "title": "NestedTool",
            "kind": "symbol",
            "url": nested_url,
            "abstract": [{"type": "text", "text": "Creates a deterministic nested fake tool result."}],
            "references": {},
        },
    }

    def fetch_json(url: str) -> dict[str, Any]:
        return fake_pages[url]

    seed = {
        "title": "FakeKit",
        "url": root_url,
        "endpoint": endpoint,
        "skills": ["foundation-models"],
        "tags": ["fakekit"],
    }
    graph = discover_source_graph(seed, fetch_json=fetch_json)
    records = parse_topic_records(graph, seed)

    urls = {field(record, "source_url") for record in records}
    assert child_url in urls
    assert nested_url in urls


def test_sphinx_python_fm_sdk_parser_is_not_capped_to_first_twenty_four_pages() -> None:
    parse_sphinx_pages = import_attr("apple_ai_ml_plugin_pipeline.sphinx", "parse_sphinx_pages")

    root_url = "https://example.test/python-apple-fm-sdk/"
    links = [f"guide-{index}.html" for index in range(30)]
    index_html = "\n".join(f'<li class="toctree-l1"><a href="{link}">Guide {index}</a></li>' for index, link in enumerate(links))
    pages = {
        f"{root_url}{link}": (
            f"<html><h1>Guide {index}</h1>"
            f"<p>Original fake documentation for guide {index} with a unique parser token.</p></html>"
        )
        for index, link in enumerate(links)
    }

    def fetch_html(url: str) -> str:
        return pages[url]

    records = parse_sphinx_pages(
        root_url=root_url,
        index_html=index_html,
        fetch_html=fetch_html,
        skill="python-apple-fm-sdk",
        tags=["python-sdk"],
    )

    assert len(records) == 30
    assert {field(record, "source_url") for record in records} == set(pages)


def test_wwdc_summaries_are_derived_from_session_content() -> None:
    extract_wwdc_records = import_attr("apple_ai_ml_plugin_pipeline.wwdc", "extract_wwdc_records")

    records = extract_wwdc_records(
        [
            {
                "session_title": "Design fake guided generation flows",
                "relative_path": "Design fake guided generation flows/session.md",
                "kind": "transcript-summary",
                "language": "markdown",
                "text": (
                    "A presenter explains a schema mapper, a repair loop, and an evaluation table "
                    "for a fictional assistant that sorts recipe notes."
                ),
            }
        ],
        skill="foundation-models",
    )

    assert len(records) == 1
    summary = field(records[0], "summary").lower()
    assert "schema mapper" in summary
    assert "repair loop" in summary
    assert "use the linked source" not in summary
    assert "placeholder" not in summary


def test_skill_reference_omits_unrelated_secondary_dump_rows() -> None:
    render_skill_reference = import_attr("apple_ai_ml_plugin_pipeline.generate", "render_skill_reference")

    primary_records = [
        {
            "canonical_id": "fakekit-primary",
            "title": "Primary FakeKit Topic",
            "summary": "Primary source guidance for the target skill.",
            "primary_skill": "foundation-models",
            "secondary_skills": [],
            "source_url": "https://example.test/documentation/fakekit/primary",
            "source_family": "apple-docc",
            "semantic_hash": "a" * 64,
        }
    ]
    secondary_records = [
        {
            "canonical_id": "fakekit-related",
            "title": "Related FakeKit Topic",
            "summary": "Secondary source guidance that explicitly names the target skill.",
            "primary_skill": "core-ml",
            "secondary_skills": ["foundation-models"],
            "source_url": "https://example.test/documentation/fakekit/related",
            "source_family": "apple-docc",
            "semantic_hash": "b" * 64,
        },
        {
            "canonical_id": "unrelated-secondary-dump",
            "title": "Unrelated Secondary Dump Row",
            "summary": "This row belongs to another skill and must not leak into the target reference.",
            "primary_skill": "music-understanding",
            "secondary_skills": ["app-intents-testing"],
            "source_url": "https://example.test/documentation/other/unrelated",
            "source_family": "apple-docc",
            "semantic_hash": "c" * 64,
        },
    ]

    markdown = render_skill_reference(
        skill_slug="foundation-models",
        primary_records=primary_records,
        secondary_records=secondary_records,
    )

    assert "Primary FakeKit Topic" in markdown
    assert "Related FakeKit Topic" in markdown
    assert "Unrelated Secondary Dump Row" not in markdown
    assert "unrelated-secondary-dump" not in markdown


def test_coverage_report_fails_when_expected_roots_or_topics_are_missing() -> None:
    validate_coverage = import_attr("apple_ai_ml_plugin_pipeline.audit", "validate_coverage")

    report = validate_coverage(
        expected_roots={
            "https://example.test/documentation/fakekit",
            "https://example.test/documentation/missingkit",
        },
        expected_topics={"fakekit-present", "fakekit-missing"},
        records=[
            {
                "canonical_id": "fakekit-present",
                "source_url": "https://example.test/documentation/fakekit",
                "primary_skill": "foundation-models",
            }
        ],
    )

    assert field(report, "status") == "fail"
    assert "https://example.test/documentation/missingkit" in field(report, "missing_roots")
    assert "fakekit-missing" in field(report, "missing_topics")


def test_direct_runner_and_pytest_entrypoint_both_work(tmp_path: Path) -> None:
    smoke_test = tmp_path / "test_pipeline_pytest_smoke.py"
    smoke_test.write_text(
        "\n".join(
            [
                "from apple_ai_ml_plugin_pipeline.runner import collect_contract_smoke",
                "",
                "def test_pipeline_contract_smoke():",
                "    assert collect_contract_smoke()['ok'] is True",
            ]
        ),
        encoding="utf-8",
    )

    direct = subprocess.run(
        [sys.executable, "-m", "apple_ai_ml_plugin_pipeline", "--contract-smoke"],
        cwd=repo_root(),
        text=True,
        capture_output=True,
        check=False,
    )
    pytest_run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", str(smoke_test)],
        cwd=repo_root(),
        text=True,
        capture_output=True,
        check=False,
    )

    assert direct.returncode == 0 and pytest_run.returncode == 0, (
        "direct runner stderr:\n"
        f"{direct.stderr}\n"
        "pytest smoke stdout:\n"
        f"{pytest_run.stdout}\n"
        "pytest smoke stderr:\n"
        f"{pytest_run.stderr}"
    )


def test_script_cli_is_thin_wrapper_around_importable_pipeline() -> None:
    script = repo_root() / "scripts" / "apple_doc_pipeline.py"
    source = script.read_text(encoding="utf-8")

    assert "from apple_ai_ml_plugin_pipeline.runner import" in source
    assert "def main(" not in source
    assert "def normalize(" not in source
    assert "def topic_row(" not in source
    assert "def make_summary(" not in source
    assert len(source.splitlines()) <= 80
