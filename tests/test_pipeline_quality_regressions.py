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


def test_wwdc_schema_requires_curated_workflow_review_fields() -> None:
    from pathlib import Path

    schema = json.loads(Path("schemas/wwdc-sources.schema.json").read_text(encoding="utf-8"))
    session_schema = schema["$defs"]["session"]
    required = set(session_schema["required"])

    for name in (
        "workflow_fixture",
        "expected_result",
        "fallback_assertion",
        "regression_target",
        "weak_cue_reviewed",
    ):
        assert name in required

    for name in ("workflow_fixture", "expected_result", "fallback_assertion", "regression_target"):
        assert session_schema["properties"][name]["type"] == "string"
        assert session_schema["properties"][name]["minLength"] == 1

    assert session_schema["properties"]["weak_cue_reviewed"]["const"] is True


def test_wwdc_workflows_and_examples_use_curated_fields_not_cues() -> None:
    from apple_ai_ml_plugin_pipeline import wwdc

    weak_cues = ["since visual intelligence was", "opening framework nearly any"]
    workflow = wwdc.public_safe_workflows_for(
        "Best practices for integrating visual intelligence in your app",
        ["visual-intelligence"],
        weak_cues,
        [],
        ["VisualIntelligence", "IntentValueQuery"],
        "swift",
        workflow_fixture="visual-intelligence query built from app-provided visual context",
        expected_result="bounded result or explicit unavailable response",
        fallback_assertion="visual intelligence reports unavailable before showing the query surface",
        regression_target="visual intelligence result routing",
    )[0]
    example = wwdc.public_safe_code_examples(
        "Best practices for integrating visual intelligence in your app",
        "swift",
        ["Code Examples.swift"],
        ["VisualIntelligence", "IntentValueQuery"],
        workflow_fixture="visual-intelligence query built from app-provided visual context",
        expected_result="bounded result or explicit unavailable response",
        fallback_assertion="visual intelligence reports unavailable before showing the query surface",
        regression_target="visual intelligence result routing",
    )[0]

    rendered = f"{workflow}\n{example}"
    assert "visual-intelligence query built from app-provided visual context" in rendered
    assert "bounded result or explicit unavailable response" in rendered
    assert "visual intelligence reports unavailable before showing the query surface" in rendered
    assert "visual intelligence result routing" in rendered
    assert not any(cue in rendered for cue in weak_cues)


def test_wwdc_extraction_rows_include_curated_workflow_fields() -> None:
    from apple_ai_ml_plugin_pipeline.reports import wwdc_extraction_digest_fields

    row = wwdc_extraction_digest_fields(
        {
            "title": "Debug and profile agentic app experiences with Instruments",
            "owning_skill": "apple-ai-performance-debugging",
            "secondary_skills": [],
            "tags": ["performance", "debugging"],
            "resource_urls": ["https://developer.apple.com/documentation/FoundationModels/analyzing-the-runtime-performance-of-your-foundation-models-app"],
            "resource_links": [
                {
                    "kind": "apple-resource",
                    "url": "https://developer.apple.com/documentation/FoundationModels/analyzing-the-runtime-performance-of-your-foundation-models-app",
                }
            ],
            "video_url": "https://developer.apple.com/videos/play/wwdc2026/243/",
            "content_cues": ["foundation models apis give", "generate content"],
            "apis_or_symbols": ["FoundationModels", "LanguageModelSession"],
            "concepts": ["performance", "debugging"],
            "takeaways": ["Profile model calls with explicit fixtures and fallback assertions."],
            "public_safe_workflows": ["workflow"],
            "public_safe_code_examples": [],
            "workflow_fixture": "LanguageModelSession run captured with Instruments/signposts",
            "expected_result": "trace records latency and model-call boundaries",
            "fallback_assertion": "profiling records unavailable model state without running generation",
            "regression_target": "instrumented model-call latency boundary",
            "weak_cue_reviewed": True,
            "os_relevance": "OS26+ performance workflow relevance.",
            "example_language": "none",
            "file_count": 2,
        }
    )

    assert row["workflow_fixture"] == "LanguageModelSession run captured with Instruments/signposts"
    assert row["expected_result"] == "trace records latency and model-call boundaries"
    assert row["fallback_assertion"] == "profiling records unavailable model state without running generation"
    assert row["regression_target"] == "instrumented model-call latency boundary"
    assert row["weak_cue_reviewed"] is True


def test_wwdc_symbols_prioritize_session_framework_over_generic_model_cues() -> None:
    from apple_ai_ml_plugin_pipeline import wwdc

    cases = [
        (
            "Build intelligent Siri experiences with App Schemas",
            ["app-intents", "siri", "shortcuts"],
            ["foundation models", "schema resolution"],
            "AppIntent",
        ),
        (
            "Create high-quality images using Image Playground",
            ["vision", "media"],
            ["visual intelligence", "image playground"],
            "ImagePlayground",
        ),
        (
            "Create robust evaluations for agentic apps",
            ["evaluations", "metrics"],
            ["tool calling", "agentic apps"],
            "Evaluations",
        ),
        (
            "Build AI-powered scripts with the fm CLI and Python SDK",
            ["python", "fm-cli"],
            ["foundation models", "streaming"],
            "apple_fm_sdk",
        ),
        (
            "LLM search using Core Spotlight",
            ["core-spotlight", "search"],
            ["foundation models", "tool"],
            "CoreSpotlight",
        ),
    ]

    for title, tags, cues, expected_primary in cases:
        assert wwdc.wwdc_apis_or_symbols(title, tags, cues)[0] == expected_primary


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


def test_make_summary_does_not_emit_weak_fallback_phrases_for_sparse_source_bits() -> None:
    from apple_ai_ml_plugin_pipeline.io_utils import make_summary

    summary = make_summary(
        "Sparse Root",
        "root",
        "foundation-models",
        ["guided-generation", "tools"],
        {"metadata": {"role": "collection"}, "url": "https://example.test/sparse-root"},
    )

    banned_phrases = [
        "has captured source concepts",
        "has captured source tags",
        "is a captured documentation source",
    ]
    assert not any(phrase in summary.lower() for phrase in banned_phrases)
    assert "Sparse Root" in summary
    assert "guided" in summary
    assert "generation" in summary
    assert "availability evidence" in summary


def test_topic_row_uses_curated_root_summary_from_seed_metadata() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    row = pipeline.topic_row(
        "https://github.com/apple/foundation-models-utilities",
        "Foundation Models Utilities",
        "root",
        "foundation-models",
        ["foundation-models", "python-apple-fm-sdk"],
        ["sample-repo", "swiftpm", "utilities"],
        {
            "url": "https://github.com/apple/foundation-models-utilities",
            "source_family": "apple-github",
            "root_summary": "Curated utilities coverage for Foundation Models adapters, schema helpers, and package-level integration checks.",
        },
        "https://github.com/apple/foundation-models-utilities",
    )

    assert row["summary"] == (
        "Foundation Models Utilities: Curated utilities coverage for Foundation Models adapters, "
        "schema helpers, and package-level integration checks."
    )
    assert row["quality"]["summary"] == "pass"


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
    from apple_ai_ml_plugin_pipeline import _core as pipeline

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


def test_parse_docc_cache_filters_non_topic_artifact_references(tmp_path) -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    root_url = "https://developer.apple.com/documentation/fakekit"
    cache_path = tmp_path / "fakekit.json"
    cache_path.write_text(
        json.dumps(
            {
                "metadata": {"title": "FakeKit", "role": "collection"},
                "url": root_url,
                "references": {
                    "doc://example/FakeKit/Figure2": {
                        "title": "Figure 2",
                        "kind": "figure",
                        "url": "/documentation/fakekit#figure-2",
                    },
                    "doc://example/FakeKit/Table1": {
                        "title": "Table 1",
                        "kind": "table",
                        "url": "/documentation/fakekit#table-1",
                    },
                    "doc://example/FakeKit/Image1": {
                        "title": "Image 1",
                        "kind": "image",
                        "url": "/documentation/fakekit#image-1",
                    },
                    "doc://example/FakeKit/Listing3": {
                        "title": "Listing 3",
                        "kind": "listing",
                        "url": "/documentation/fakekit#listing-3",
                    },
                    "doc://example/FakeKit/FakeSession": {
                        "title": "FakeSession",
                        "kind": "symbol",
                        "url": "/documentation/fakekit/fakesession",
                    },
                    "doc://example/FakeKit/ChoosingAFakeModel": {
                        "title": "Choosing a fake model",
                        "kind": "article",
                        "url": "/documentation/fakekit/choosing-a-fake-model",
                    },
                },
            },
            sort_keys=True,
        ),
        encoding="utf-8",
    )

    rows = pipeline.parse_docc_cache(
        cache_path,
        {
            "title": "FakeKit",
            "url": root_url,
            "endpoint": "https://developer.apple.com/tutorials/data/documentation/fakekit.json",
            "skills": ["foundation-models"],
            "tags": ["fakekit"],
        },
    )

    titles = {row["title"] for row in rows}

    assert titles >= {"FakeKit", "FakeSession", "Choosing a fake model"}
    assert titles.isdisjoint({"Figure 2", "Table 1", "Image 1", "Listing 3"})


def test_docc_topic_row_uses_source_content_instead_of_generic_defaults() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    source_bits = {
        "identifier": "doc://example/FakeKit/FakeSession",
        "kind": "symbol",
        "abstract": [
            {
                "type": "text",
                "text": "Coordinates guided prompt requests with a local model session and typed tool results.",
            }
        ],
        "discussion": [
            {
                "type": "text",
                "text": "Use this session object when app code needs streaming responses and result repair.",
            }
        ],
        "metadata": {
            "title": "FakeSession",
            "role": "symbol",
            "modules": [{"name": "FakeKit"}],
            "platforms": [{"name": "iOS", "introducedAt": "26.0"}],
        },
        "fragments": [
            {"kind": "keyword", "text": "struct "},
            {"kind": "identifier", "text": "FakeSession"},
            {"kind": "text", "text": " { init(configuration:) }"},
        ],
        "topicSections": [
            {
                "title": "Creating sessions",
                "identifiers": ["doc://example/FakeKit/FakeSession/init(configuration:)"],
            }
        ],
        "references": {
            "doc://example/FakeKit/FakeSession/init(configuration:)": {
                "identifier": "doc://example/FakeKit/FakeSession/init(configuration:)",
                "title": "init(configuration:)",
                "kind": "symbol",
                "url": "/documentation/fakekit/fakesession/init(configuration:)",
                "fragments": [
                    {"kind": "keyword", "text": "init"},
                    {"kind": "text", "text": "(configuration:)"},
                ],
            }
        },
    }

    row = pipeline.topic_row(
        "https://developer.apple.com/documentation/fakekit/fakesession",
        "FakeSession",
        "symbol",
        "foundation-models",
        ["foundation-models", "apple-ai-safety-security"],
        ["guided-generation", "tools"],
        source_bits,
        "https://developer.apple.com/documentation/fakekit",
    )

    assert "metadata for" not in row["summary"]
    assert "guided" in row["summary"]
    assert "prompt" in row["summary"]
    assert "requests" in row["summary"]
    assert not any(item.startswith("Use for ") for item in row["implementation_guidance"])
    assert row["symbols"] == ["FakeSession", "init(configuration:)"]
    assert row["api_signatures"] == ["struct FakeSession { init(configuration:) }"]
    assert row["relationships"]["topic_sections"] == ["Creating sessions"]
    assert row["relationships"]["related_symbols"] == ["init(configuration:)"]
    assert row["examples"]
    assert row["examples"][0]["derived_from"] == "docc-article-discussion"
    assert row["quality"]["examples"] == "pass"
    assert row["source_metadata"]["docc_identifier"] == "doc://example/FakeKit/FakeSession"
    assert row["source_metadata"]["module"] == "FakeKit"
    assert row["source_metadata"]["has_declaration"] is True
    assert row["source_metadata"]["has_discussion"] is True
    assert row["source_metadata"]["has_topics"] is True
    assert row["source_metadata"]["has_availability"] is True


def test_availability_details_parse_prose_and_missing_limitation_categories() -> None:
    from apple_ai_ml_plugin_pipeline import availability as pipeline

    prose_details = pipeline.availability_details(
        {
            "abstract": [
                {
                    "type": "text",
                    "text": "Available in iOS 26.0, macOS 15.0, and visionOS 2.0.",
                }
            ]
        }
    )

    assert prose_details["availability_status"] == "metadata-present"
    assert prose_details["platforms"] == ["iOS", "macOS", "visionOS"]
    assert prose_details["introduced"] == {"iOS": "26.0", "macOS": "15.0", "visionOS": "2.0"}
    assert prose_details["source_limitations"] == ["availability-mentioned-only-in-prose"]

    missing_details = pipeline.availability_details({"metadata": {"title": "No Availability"}})

    assert missing_details["availability_status"] == "not-published-in-source"
    assert missing_details["source_limitations"] == ["availability-not-present-in-source"]


def test_wwdc_distillation_avoids_placeholder_cues_and_has_three_takeaways() -> None:
    from apple_ai_ml_plugin_pipeline import wwdc as pipeline

    cues = pipeline.content_cues_from_text(
        "",
        ["Foundation Models", "guided generation", "tool calling"],
    )
    takeaways = pipeline.takeaways_from_cues(
        "Design fake guided generation flows",
        ["foundation-models", "apple-intelligence"],
        ["schema mapping", "repair loop", "evaluation table"],
        ["https://developer.apple.com/videos/play/wwdc2026/101/"],
        "swift",
    )

    assert cues
    assert not any("session cue" in cue for cue in cues)
    assert len(takeaways) >= 3
    assert all(20 <= len(item) <= 220 for item in takeaways)
    assert any("LanguageModelSession prompt" in item for item in takeaways)
    assert any("SystemLanguageModel availability" in item for item in takeaways)


def test_dedupe_prefers_richer_crawled_topic_rows_over_shallow_references() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    source_url = "https://developer.apple.com/documentation/fakekit/fakesession"
    shallow = pipeline.topic_row(
        source_url,
        "FakeSession",
        "symbol",
        "foundation-models",
        ["foundation-models"],
        ["fakekit"],
        {
            "title": "FakeSession",
            "kind": "symbol",
            "url": "/documentation/fakekit/fakesession",
            "abstract": [{"type": "text", "text": "A session object."}],
            "fragments": [
                {"kind": "keyword", "text": "struct"},
                {"kind": "text", "text": " "},
                {"kind": "identifier", "text": "FakeSession"},
            ],
        },
        "https://developer.apple.com/documentation/fakekit",
    )
    rich = pipeline.topic_row(
        source_url,
        "FakeSession",
        "symbol",
        "foundation-models",
        ["foundation-models", "apple-ai-safety-security"],
        ["fakekit", "guided-generation"],
        {
            "identifier": "doc://example/FakeKit/FakeSession",
            "kind": "symbol",
            "abstract": [
                {
                    "type": "text",
                    "text": "Coordinates guided prompt requests with a local model session.",
                }
            ],
            "metadata": {
                "role": "symbol",
                "modules": [{"name": "FakeKit"}],
                "platforms": [{"name": "iOS", "introducedAt": "26.0"}],
            },
            "fragments": [
                {"kind": "keyword", "text": "struct"},
                {"kind": "text", "text": " "},
                {"kind": "identifier", "text": "FakeSession"},
            ],
            "topicSections": [{"title": "Creating sessions", "identifiers": []}],
        },
        "https://developer.apple.com/documentation/fakekit",
    )

    row = pipeline.dedupe_rows([shallow, rich])[0]

    assert row["summary"] == rich["summary"]
    assert row["availability_status"] == "metadata-present"
    assert row["platforms"] == ["iOS"]
    assert row["relationships"]["topic_sections"] == ["Creating sessions"]
    assert row["source_metadata"]["module"] == "FakeKit"
    assert row["secondary_skills"] == ["apple-ai-safety-security"]


def test_rows_without_relationships_have_explicit_relationship_limitation() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    row = pipeline.topic_row(
        "https://developer.apple.com/documentation/fakekit/fakesymbol",
        "FakeSymbol",
        "symbol",
        "foundation-models",
        ["foundation-models"],
        ["fakekit"],
        {
            "kind": "symbol",
            "abstract": [{"type": "text", "text": "A focused fake symbol with no related topics."}],
            "fragments": [
                {"kind": "keyword", "text": "struct"},
                {"kind": "text", "text": " "},
                {"kind": "identifier", "text": "FakeSymbol"},
            ],
        },
        "https://developer.apple.com/documentation/fakekit",
    )

    assert row["relationships"] == {
        "no_relationship_reason": ["source did not publish topic sections, see-also links, or hierarchy"]
    }


def test_phase6_relationship_quality_distinguishes_placeholders_from_real_relationships() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    row = pipeline.topic_row(
        "https://developer.apple.com/documentation/fakekit/standalonearticle",
        "Standalone Article",
        "article",
        "foundation-models",
        ["foundation-models"],
        ["fakekit"],
        {
            "kind": "article",
            "abstract": [{"type": "text", "text": "Explains a focused standalone workflow without related symbols."}],
        },
        "https://developer.apple.com/documentation/fakekit",
    )

    assert row["relationships"].get("no_relationship_reason")
    assert row["quality"]["relationships"] == "limitation"
    assert row["relationship_evidence"] == [
        "verified-relationship-absence:topicSections/references/seeAlsoSections/hierarchy"
    ]


def test_phase6_topic_rows_include_evidence_for_source_derived_content() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    row = pipeline.topic_row(
        "https://developer.apple.com/documentation/fakekit/fakesession",
        "FakeSession",
        "symbol",
        "foundation-models",
        ["foundation-models"],
        ["guided-generation"],
        {
            "identifier": "doc://example/FakeKit/FakeSession",
            "kind": "symbol",
            "abstract": [{"type": "text", "text": "Coordinates guided prompt requests with a local model session."}],
            "discussion": [{"type": "text", "text": "Use this session when app code needs streaming responses."}],
            "metadata": {"platforms": [{"name": "iOS", "introducedAt": "26.0"}]},
            "topicSections": [{"title": "Creating sessions", "identifiers": []}],
            "fragments": [
                {"kind": "keyword", "text": "struct "},
                {"kind": "identifier", "text": "FakeSession"},
            ],
        },
        "https://developer.apple.com/documentation/fakekit",
    )

    assert row["schema_version"] == 6
    assert {"abstract", "discussion", "topicSections"} <= set(row["summary_evidence"])
    assert row["availability_evidence"]["source_fields"] == ["metadata.platforms"]
    assert row["examples"]
    assert row["examples"][0]["derived_from"] == "docc-article-discussion"
    assert row["quality"]["examples"] == "pass"
    assert row["relationship_evidence"]
    assert set(row["quality"]) >= {"summary", "availability", "examples", "relationships", "symbols"}


def test_docc_example_recipe_has_curation_metadata_without_boilerplate() -> None:
    from apple_ai_ml_plugin_pipeline.examples import examples_for

    banned = (
        "Use the declaration and source sections",
        "Use the MLModel source discussion to scope",
        "write the smallest call-site check",
        "Add an availability note, one failure path, and a review checkpoint",
    )
    examples = examples_for(
        "MLModel",
        "https://developer.apple.com/documentation/coreml/mlmodel",
        ["core-ml", "model-loading"],
        {
            "kind": "symbol",
            "source_family": "apple-docc",
            "identifier": "doc://example/CoreML/MLModel",
            "metadata": {
                "title": "MLModel",
                "role": "symbol",
                "modules": [{"name": "CoreML"}],
            },
            "abstract": [{"type": "text", "text": "Loads a Core ML model for prediction."}],
            "discussion": [
                {
                    "type": "text",
                    "text": "Load a compiled model from the app bundle and handle load failures before prediction.",
                }
            ],
            "fragments": [
                {"kind": "keyword", "text": "class "},
                {"kind": "identifier", "text": "MLModel"},
            ],
            "topicSections": [
                {
                    "title": "Loading a model",
                    "identifiers": ["doc://example/CoreML/MLModel/init(contentsOf:)"],
                }
            ],
            "references": {
                "doc://example/CoreML/MLModel/init(contentsOf:)": {
                    "title": "init(contentsOf:)",
                    "kind": "symbol",
                    "url": "/documentation/coreml/mlmodel/init(contentsof:)",
                }
            },
        },
        "core-ml",
    )

    assert examples
    example = examples[0]
    assert example["curation_level"] == "framework-recipe"
    assert 3 <= len(example["specificity_terms"]) <= 8
    assert {"MLModel", "init(contentsOf:)", "Loading a model"} <= set(example["specificity_terms"])
    assert "fixture" in example["summary"].lower() or "input" in example["summary"].lower()
    assert "expected" in example["summary"].lower()
    assert "fallback" in example["summary"].lower() or "failure" in example["summary"].lower()
    assert "bundle model fixture" in example["verification_focus"].lower()
    assert not any(phrase in json.dumps(example, sort_keys=True) for phrase in banned)


def test_wwdc_image_understanding_second_example_stays_in_vision_domain() -> None:
    from apple_ai_ml_plugin_pipeline.examples import examples_for

    examples = examples_for(
        "What’s new in image understanding",
        "https://developer.apple.com/videos/play/wwdc2026/237/",
        ["vision", "media"],
        {
            "source_family": "wwdc",
            "kind": "wwdc-session",
            "owning_skill": "apple-ai-media-vision",
            "secondary_skills": [],
            "example_language": "swift",
            "public_safe_code_examples": ["Use a fixture image understanding request with bounded visual input."],
            "wwdc_summary": (
                "Fixture image understanding request with bounded visual input; expected image analysis "
                "returns structured observations or an unavailable fallback."
            ),
            "apis_or_symbols": [
                "Vision",
                "ImagePlayground",
                "VisualIntelligence",
                "FoundationModels",
                "LanguageModelSession",
                "SystemLanguageModel",
                "Tool",
            ],
            "concepts": ["vision", "media", "image understanding"],
            "content_cues": ["image understanding", "visual input", "camera image context"],
            "resource_links": [
                {
                    "kind": "apple-resource",
                    "url": "https://developer.apple.com/documentation/Vision/segmenting-objects-using-taps-scribbles-or-rectangles",
                }
            ],
        },
        "apple-ai-media-vision",
    )

    assert len(examples) == 2
    body = json.dumps(examples, ensure_ascii=False).lower()
    assert "music understanding" not in body
    assert "audio fixture" not in body
    assert "tempo" not in body
    assert "beat" not in body
    assert "loudness" not in body
    assert {example["domain_match_reason"] for example in examples} <= {
        "primary-skill",
        "secondary-skill",
        "explicit-cross-skill",
        "manual-curation",
    }


def test_python_sdk_example_recipe_has_curated_metadata_without_script_boilerplate() -> None:
    from apple_ai_ml_plugin_pipeline.examples import examples_for

    examples = examples_for(
        "Streaming responses",
        "https://apple.github.io/python-apple-fm-sdk/streaming.html",
        ["python-sdk", "streaming"],
        {
            "source_family": "python-apple-fm-sdk",
            "kind": "guide",
            "sphinx_body": "Stream a prompt response from the Python Apple FM SDK and capture chunks.",
            "sphinx_sections": [{"title": "Streaming responses"}, {"title": "CLI smoke test"}],
            "sphinx_symbols": ["apple_fm_sdk.Client", "stream_response"],
            "sphinx_signatures": ["stream_response(prompt: str) -> Iterator[str]"],
        },
        "python-apple-fm-sdk",
    )

    assert examples
    example = examples[0]
    assert example["curation_level"] == "python-sdk-curated"
    assert {"apple_fm_sdk.Client", "stream_response", "Streaming responses"} <= set(example["specificity_terms"])
    assert "Create a small Python script for" not in example["summary"]
    assert "fixture" in example["summary"].lower()
    assert "expected" in example["summary"].lower()
    assert "fallback" in example["summary"].lower() or "failure" in example["summary"].lower()
    assert "streaming" in example["verification_focus"].lower()


def test_quality_gate_signature_validation_is_deprecation_warning_clean() -> None:
    import warnings

    from apple_ai_ml_plugin_pipeline.quality_gates import invalid_symbol_signature_count

    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        assert invalid_symbol_signature_count(
            {
                "source_family": "apple-docc",
                "symbols": ["FakeSession"],
                "api_signatures": ["struct FakeSession { init(configuration:) }"],
            }
        ) == 0


def test_examples_for_returns_empty_when_no_source_backed_recipe_matches() -> None:
    from apple_ai_ml_plugin_pipeline.examples import examples_for

    assert examples_for(
        "Untyped Placeholder",
        "https://example.test/untyped-placeholder",
        ["placeholder"],
        {"kind": "page", "source_family": "unknown", "abstract": [{"type": "text", "text": "Generic notes."}]},
        "foundation-models",
    ) == []


def test_summary_rephrases_metadata_for_source_phrase() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    row = pipeline.topic_row(
        "https://developer.apple.com/documentation/fakekit/fakemetadata",
        "FakeMetadata",
        "symbol",
        "foundation-models",
        ["foundation-models"],
        ["fakekit"],
        {
            "kind": "symbol",
            "abstract": [{"type": "text", "text": "The author-provided metadata for the fake model asset."}],
            "fragments": [
                {"kind": "keyword", "text": "struct"},
                {"kind": "text", "text": " "},
                {"kind": "identifier", "text": "FakeMetadata"},
            ],
        },
        "https://developer.apple.com/documentation/fakekit",
    )

    assert "metadata for" not in row["summary"]
    assert "metadata" in row["summary"]
    assert "model" in row["summary"]


def test_summary_is_original_not_source_sentence_copy() -> None:
    from apple_ai_ml_plugin_pipeline import normalization as pipeline

    abstract = "A typed descriptor for a column in an evaluation result DataFrame."
    row = pipeline.topic_row(
        "https://developer.apple.com/documentation/fakekit/resultcolumn",
        "ResultColumn",
        "symbol",
        "evaluations",
        ["evaluations"],
        ["datasets", "metrics"],
        {
            "kind": "symbol",
            "abstract": [{"type": "text", "text": abstract}],
            "fragments": [
                {"kind": "keyword", "text": "struct"},
                {"kind": "text", "text": " "},
                {"kind": "identifier", "text": "ResultColumn"},
            ],
        },
        "https://developer.apple.com/documentation/fakekit",
    )

    assert row["summary"] != abstract
    assert not row["summary"].startswith("A typed descriptor")
    assert "ResultColumn" in row["summary"]
    assert "evaluation" in row["summary"].lower()


def test_availability_prose_requires_explicit_availability_context() -> None:
    from apple_ai_ml_plugin_pipeline import availability as pipeline

    details = pipeline.availability_details(
        {
            "abstract": [
                {
                    "type": "text",
                    "text": "Create Swift data structures with guided generation from app-specific prompts.",
                }
            ],
            "metadata": {"title": "Generating Swift data structures with guided generation"},
        }
    )

    assert details["availability_status"] == "not-published-in-source"
    assert details["platforms"] == []
    assert details["source_limitations"] == ["availability-not-present-in-source"]


def test_wwdc_cues_filter_speaker_and_greeting_fragments() -> None:
    from apple_ai_ml_plugin_pipeline import wwdc as pipeline

    cues = pipeline.content_cues_from_text(
        (
            "Good morning and welcome. My name is Jordan and I am an engineer. "
            "Today we will cover Private Cloud Compute, visual intelligence, "
            "tool calling, guided generation, and availability checks."
        ),
        ["Foundation Models", "Apple Intelligence"],
    )
    takeaways = pipeline.takeaways_from_cues(
        "Bring fake tools to Foundation Models",
        ["foundation-models", "apple-intelligence"],
        cues,
        [],
        "swift",
    )

    assert not any("good morning" in cue or "welcome" in cue or "name" in cue or "engineer" in cue for cue in cues)
    assert any("private cloud compute" in cue or "visual intelligence" in cue for cue in cues)
    assert not any(item.startswith("Check the indexed local source files") for item in takeaways)
    assert not any(item == "Map the concepts to APIs, tests, availability notes, and skill-specific failure modes." for item in takeaways)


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
