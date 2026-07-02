from __future__ import annotations

import json
from typing import Any


def field(record: Any, name: str) -> Any:
    if isinstance(record, dict):
        return record[name]
    return getattr(record, name)


def test_wwdc_summary_uses_cues_without_copying_source_sentence() -> None:
    from apple_ai_ml_plugin_pipeline.wwdc import extract_wwdc_records

    source_sentence = (
        "A presenter explains a schema mapper, a repair loop, and an evaluation table "
        "for a fictional assistant that sorts recipe notes."
    )
    records = extract_wwdc_records(
        [
            {
                "session_title": "Design fake guided generation flows",
                "relative_path": "session.md",
                "kind": "transcript-summary",
                "language": "markdown",
                "text": source_sentence,
            }
        ],
        skill="foundation-models",
    )

    summary = field(records[0], "summary").lower()
    assert "schema mapper" in summary
    assert "repair loop" in summary
    assert source_sentence.lower() not in summary


def test_wwdc_records_use_wwdc_source_family() -> None:
    from apple_ai_ml_plugin_pipeline.wwdc import extract_wwdc_records

    records = extract_wwdc_records(
        [
            {
                "session_title": "Design fake guided generation flows",
                "relative_path": "session.md",
                "kind": "transcript-summary",
                "language": "markdown",
                "text": "A presenter explains a schema mapper and repair loop.",
            }
        ],
        skill="foundation-models",
    )

    assert field(records[0], "source_family") == "wwdc"


def test_short_source_text_gets_schema_safe_summary_length() -> None:
    from apple_ai_ml_plugin_pipeline.wwdc import extract_wwdc_records

    records = extract_wwdc_records(
        [
            {
                "session_title": "Tiny fake session",
                "relative_path": "tiny.md",
                "kind": "transcript-summary",
                "language": "markdown",
                "text": "Tiny.",
            }
        ],
        skill="foundation-models",
    )

    assert len(field(records[0], "summary")) >= 30


def test_content_hash_changes_when_source_content_changes() -> None:
    from apple_ai_ml_plugin_pipeline._records import record_for_source

    first = record_for_source(
        source_url="https://example.test/topic",
        title="Topic",
        kind="page",
        primary_skill_slug="foundation-models",
        summary="First distinct source cue for this topic.",
        source_metadata={"path": "/topic"},
    )
    second = record_for_source(
        source_url="https://example.test/topic",
        title="Topic",
        kind="page",
        primary_skill_slug="foundation-models",
        summary="Second distinct source cue for this topic.",
        source_metadata={"path": "/topic"},
    )

    assert field(first, "content_hash") != field(second, "content_hash")


def test_sphinx_parser_ignores_standard_utility_pages() -> None:
    from apple_ai_ml_plugin_pipeline.sphinx import parse_sphinx_pages

    root_url = "https://example.test/python-apple-fm-sdk/"
    index_html = "\n".join(
        [
            '<a href="guide.html">Guide</a>',
            '<a href="genindex.html">Index</a>',
            '<a href="search.html">Search</a>',
            '<a href="_sources/guide.html">Source</a>',
            '<a href="_static/theme.html">Static</a>',
        ]
    )
    pages = {
        f"{root_url}guide.html": "<html><h1>Guide</h1><p>Real topic page body.</p></html>",
        f"{root_url}genindex.html": "<html><h1>Index</h1></html>",
        f"{root_url}search.html": "<html><h1>Search</h1></html>",
        f"{root_url}_sources/guide.html": "<html><h1>Source</h1></html>",
        f"{root_url}_static/theme.html": "<html><h1>Static</h1></html>",
    }

    records = parse_sphinx_pages(
        root_url=root_url,
        index_html=index_html,
        fetch_html=lambda url: pages[url],
        skill="python-apple-fm-sdk",
        tags=["python-sdk"],
    )

    assert {field(record, "source_url") for record in records} == {f"{root_url}guide.html"}


def test_docc_child_endpoint_is_lowercase_for_mixed_case_urls() -> None:
    from apple_ai_ml_plugin_pipeline.docc import discover_source_graph

    root_url = "https://developer.apple.com/documentation/fakekit"
    endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit.json"
    child_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit/fakesession.json"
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
                    "url": "/documentation/FakeKit/FakeSession",
                },
            },
        },
        child_endpoint: {
            "identifier": "doc://example/FakeKit/FakeSession",
            "title": "FakeSession",
            "kind": "symbol",
            "url": "https://developer.apple.com/documentation/fakekit/fakesession",
            "references": {},
        },
    }
    fetched: list[str] = []

    def fetch_json(url: str) -> dict[str, Any]:
        fetched.append(url)
        return fake_pages[url]

    discover_source_graph(
        {
            "title": "FakeKit",
            "url": root_url,
            "endpoint": endpoint,
            "skills": ["foundation-models"],
            "tags": ["fakekit"],
        },
        fetch_json=fetch_json,
    )

    assert child_endpoint in fetched


def test_script_normalize_parses_discovered_child_docc_caches(tmp_path, monkeypatch) -> None:
    import scripts.apple_doc_pipeline as pipeline

    root_url = "https://developer.apple.com/documentation/fakekit"
    endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit.json"
    child_url = "https://developer.apple.com/documentation/fakekit/fakesession"
    child_endpoint = "https://developer.apple.com/tutorials/data/documentation/fakekit/fakesession.json"
    nested_url = "https://developer.apple.com/documentation/fakekit/fakesession/nestedtool"

    raw_cache = tmp_path / "raw"
    raw_cache.mkdir()
    seeds_path = tmp_path / "seeds.json"
    discovered_path = tmp_path / "discovered.json"
    seed = {
        "title": "FakeKit",
        "url": root_url,
        "endpoint": endpoint,
        "skills": ["foundation-models"],
        "tags": ["fakekit"],
    }
    seeds_path.write_text(json.dumps({"roots": [seed]}, sort_keys=True), encoding="utf-8")
    discovered_path.write_text(
        json.dumps(
            {
                "roots": [
                    {
                        "seed": seed,
                        "crawl_urls": [endpoint, child_endpoint],
                    }
                ]
            },
            sort_keys=True,
        ),
        encoding="utf-8",
    )
    (raw_cache / pipeline.cache_name(endpoint)).write_text(
        json.dumps(
            {
                "metadata": {"title": "FakeKit", "role": "collection"},
                "url": root_url,
                "references": {
                    "doc://example/FakeKit/FakeSession": {
                        "title": "FakeSession",
                        "kind": "symbol",
                        "url": "/documentation/fakekit/fakesession",
                    }
                },
            },
            sort_keys=True,
        ),
        encoding="utf-8",
    )
    (raw_cache / pipeline.cache_name(child_endpoint)).write_text(
        json.dumps(
            {
                "metadata": {"title": "FakeSession", "role": "symbol"},
                "url": child_url,
                "references": {
                    "doc://example/FakeKit/FakeSession/NestedTool": {
                        "title": "NestedTool",
                        "kind": "symbol",
                        "url": "/documentation/fakekit/fakesession/nestedtool",
                    }
                },
            },
            sort_keys=True,
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(pipeline, "SEEDS_PATH", seeds_path)
    monkeypatch.setattr(pipeline, "DISCOVERED_PATH", discovered_path)
    monkeypatch.setattr(pipeline, "RAW_CACHE", raw_cache)
    monkeypatch.setattr(pipeline, "python_sdk_rows", lambda seeds: [])
    monkeypatch.setattr(pipeline, "load_or_build_wwdc_sources", lambda: {"sessions": []})
    monkeypatch.setattr(pipeline, "wwdc_topic_rows", lambda wwdc: [])

    rows = pipeline.normalize()

    assert {row["source_url"] for row in rows} >= {root_url, child_url, nested_url}


def test_validate_coverage_treats_unassigned_skill_as_unassigned() -> None:
    from apple_ai_ml_plugin_pipeline.audit import validate_coverage

    report = validate_coverage(
        expected_roots={"https://example.test/documentation/fakekit"},
        expected_topics={"fakekit-present"},
        records=[
            {
                "canonical_id": "fakekit-present",
                "source_url": "https://example.test/documentation/fakekit",
                "primary_skill": "unassigned",
            }
        ],
    )

    assert field(report, "status") == "fail"
    assert "fakekit-present" in field(report, "unassigned_topics")
