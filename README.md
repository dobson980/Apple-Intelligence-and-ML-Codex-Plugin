# Apple Intelligence ML Codex Plugin

> **Type:** router
> **For:** maintainers and Codex agents
> **Answers:** What is this plugin workspace, where are generated fact surfaces, and which commands validate it locally?
> **Prerequisites:** repository checkout, Python 3.11+, optional local WWDC corpus for refreshes
> **Not covered:** Apple affiliation, storing raw Apple source material, or production app integration guidance
> **Canonical sources:** `AGENTS.md`, `scripts/apple_doc_pipeline.py`, `schemas/topic-record.schema.json`, `generated/source-quality-report.md`, `docs/runbooks/source-refresh.md`
> **Change triggers:** plugin manifest, source seeds, pipeline commands, schema version, generated fact surfaces, CI gates

`apple-intelligence-ml` is a root Codex plugin for source-backed Apple Intelligence and ML implementation workflows.

It packages focused skills for Foundation Models, Core AI, Core ML, Python Apple FM SDK, App Intents, Visual Intelligence, Evaluations, AppIntentsTesting, MusicUnderstanding, Image Playground, media and vision workflows, Core Spotlight grounding, safety, performance, and documentation refreshes.

This project is not affiliated with Apple. It stores public-source metadata, links, hashes, compact summaries, availability evidence, public-safe WWDC distillations, and original implementation guidance. It does not commit raw Apple DocC JSON, copied Apple prose, Apple images, raw WWDC transcripts, or large sample-code blocks.

## Source Coverage

- 19 configured public source roots across Apple DocC, Apple-hosted Python SDK docs, GitHub project pages, and local public-safe WWDC session summaries.
- 15 skills: Foundation Models, Core AI, Core ML, Python Apple FM SDK, App Intents, Visual Intelligence, Evaluations, AppIntentsTesting, MusicUnderstanding, Apple AI media/vision, Image Playground, Core Spotlight LLM Search, safety/security, performance debugging, and doc refresh.
- 1,606 generated schema v6 topic rows with source evidence, availability evidence, curated source-backed examples or explicit optional limitations, relationship evidence, and per-row quality status.
- 28 WWDC sessions with curated takeaways, APIs/concepts, resource links, public-safe workflows, code-oriented smoke-test distillations where code files exist, owning skill, secondary skill routing, and digest hashes.
- 1,740 curated examples with recipe provenance, domain match reason, curation metadata, specificity terms, and verification focus fields. Final content-quality counters report zero boilerplate examples, semantic recipe mismatches, cross-domain recipe leakage, missing recipe provenance, repeated example titles/openings over threshold, weak fallback summaries, DocC artifact rows, weak WWDC cues, and missing curation metadata rows.
- 1,456 source limitation entries are recorded in `generated/final-review-report.json`.
- 1,463 verified limitation rows are preserved as upstream-source evidence.
- 0 unresolved limitation rows remain.
- 954 verified missing-availability rows are backed by absence evidence.
- 0 unresolved missing availability rows remain.
- 6 parser limitation rows are recorded from verified source/parser limits.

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
- `generated/apple-ai-ml-topic-index.jsonl` contains public-safe normalized topic records with source URLs, semantic hashes, source-derived summaries, availability evidence, source-backed examples or explicit limitations, relationships or explicit limitations, and skill ownership.
- `generated/apple-ai-ml-availability.jsonl` mirrors topic availability fields and verified missing-availability limitations for OS and platform review.
- `generated/wwdc-extraction-index.jsonl` stores public-safe WWDC ownership, APIs/concepts, takeaways, example summaries, OS relevance, and digest hashes, not transcript text.
- `generated/extraction-coverage.json` is the coverage gate. Current committed status: `pass`.
- `generated/source-quality-report.md` summarizes public-safety status, verified limitations, blocker counters, and coverage status for review.

## Refresh

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -U pip
.venv/bin/python -m pip install -e '.[dev]'
export APPLE_WWDC_CORPUS="/path/to/Foundation Models and CoreML"
.venv/bin/python scripts/apple_doc_pipeline.py --force-refresh all
.venv/bin/python scripts/apple_doc_pipeline.py validate
.venv/bin/python -m pytest -q
PYTHONWARNINGS=error::DeprecationWarning .venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py
.venv/bin/python -m apple_ai_ml_plugin_pipeline --contract-smoke
.venv/bin/python validate_plugin.py .
for d in skills/*; do .venv/bin/python scripts/quick_validate.py "$d"; done
.venv/bin/python scripts/audit_docs.py --json
git diff --check
git status --short --ignored
```

Use `.venv/bin/python scripts/apple_doc_pipeline.py all` for a cached local refresh. Raw downloaded source material is cached only under ignored `.cache/` paths.

## Validation And Public Safety

Validation fails on stale generated surfaces, boilerplate or repeated examples, missing example curation metadata, weak fallback summaries, DocC artifact rows, generic pitfalls, invalid symbols/signatures, hidden `partial` quality rows, unresolved limitations, weak WWDC cues, raw source leaks, Apple images, copied long code blocks, and secret-like patterns. `generated/source-quality-report.md` is the human-readable quality gate and currently reports `Overall quality status: pass-with-limits` only because verified Apple/source absences are surfaced as limitations instead of counted as coverage.

## Known Limitations

Some Apple public pages do not publish per-topic platform availability. Those rows remain included only when the missing availability is verified with evidence and reported as a non-blocking limitation; they are not counted as availability coverage.

## Maintenance Docs

- `docs/index.md` routes the repo documentation.
- `docs/runbooks/source-refresh.md` gives the refresh, validation, rollback, and public-safety checklist.
- `docs/reviews/final-release-audit.md` is the current release audit and supersedes phase-specific audit snapshots.
- `docs/reviews/phase-7-final-audit.md` records the final public-safe audit and independent review dispositions.
- `docs/superpowers/plans/2026-07-02-apple-ai-ml-plugin-phase-6-final-audit.md` records the previous Phase 6 audit-proof quality semantics.
- `docs/superpowers/plans/2026-07-02-apple-ai-ml-plugin-completion.md` is the superseded pre-Phase-6 completion snapshot.
