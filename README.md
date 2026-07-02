# Apple Intelligence ML Codex Plugin

`apple-intelligence-ml` is a root Codex plugin for source-backed Apple Intelligence and ML implementation workflows.

It packages focused skills for Foundation Models, Core AI, Core ML, Python Apple FM SDK, App Intents, Visual Intelligence, Evaluations, AppIntentsTesting, MusicUnderstanding, Image Playground, media and vision workflows, Core Spotlight grounding, safety, performance, and documentation refreshes.

This project is not affiliated with Apple. It stores public-source metadata, links, hashes, compact summaries, and original implementation guidance. It does not commit raw Apple DocC JSON, copied Apple prose, Apple images, or large sample-code blocks.

## Layout

- `.codex-plugin/plugin.json` - installable plugin manifest.
- `skills/` - Codex skills bundled by the plugin.
- `assets/` - original bitmap artwork for plugin and skill UI.
- `sources/` - reviewed source manifests.
- `generated/` - committed public-safe indexes and reports.
- `schemas/` - JSON Schema contracts for source manifests, topic records, coverage, and skill metadata.
- `src/apple_ai_ml_plugin_pipeline/` - importable parser and validation helpers used by tests.
- `references/` - shared distilled references.
- `scripts/apple_doc_pipeline.py` - rebuild, normalize, generate, and validate workflow.
- `docs/` - routed maintenance docs and refresh runbooks.

## Generated Fact Surfaces

- `generated/source-graph.json` records seed ownership, discovered crawl URLs, fetch counts, and raw-cache exclusion status.
- `generated/apple-ai-ml-topic-index.jsonl` contains public-safe normalized topic records with source URLs, semantic hashes, summaries, availability notes, and skill ownership.
- `generated/apple-ai-ml-availability.jsonl` mirrors topic availability fields for OS and platform review.
- `generated/wwdc-extraction-index.jsonl` stores public-safe WWDC session ownership and digest hashes, not transcript text.
- `generated/extraction-coverage.json` is the coverage gate. Current committed status: `pass`.
- `generated/source-quality-report.md` summarizes public-safety status, availability gaps, and coverage status for review.

## Refresh

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -U pip
python -m pip install -e '.[dev]'
export APPLE_WWDC_CORPUS="/path/to/Foundation Models and CoreML"
python scripts/apple_doc_pipeline.py all
python scripts/apple_doc_pipeline.py validate
python -m pytest -q
PYTHONPATH=. python tests/test_plugin_contract.py
```

Use `python scripts/apple_doc_pipeline.py --force-refresh all` when reviewing live source drift instead of reusing the ignored local cache. Raw downloaded source material is cached only under ignored `.cache/` paths.

## Maintenance Docs

- `docs/index.md` routes the repo documentation.
- `docs/runbooks/source-refresh.md` gives the refresh, validation, rollback, and public-safety checklist.
- `docs/superpowers/plans/2026-07-02-apple-ai-ml-plugin-completion.md` records the current completion gates.
