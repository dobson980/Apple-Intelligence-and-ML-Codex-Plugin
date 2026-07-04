# Apple Intelligence ML Codex Plugin

This project is not affiliated with Apple.

> **Type:** router
> **For:** Codex users, plugin authors, maintainers, and agentic coding workflows
> **Answers:** What is this plugin, how do I install and use it, what is included, and how do I validate or refresh it?
> **Prerequisites:** Codex app or CLI, repository checkout, Python 3.11+ for validation and refreshes
> **Not covered:** Apple affiliation, storing raw Apple source material, or production app integration guarantees
> **Canonical sources:** `.codex-plugin/plugin.json`, `agents/openai.yaml`, `skills/`, `sources/apple-doc-seeds.json`, `sources/wwdc-sources.json`, `generated/final-review-report.json`, `generated/source-quality-report.md`, `scripts/apple_doc_pipeline.py`
> **Change triggers:** plugin manifest, marketplace metadata, source seeds, pipeline commands, schema version, generated fact surfaces, CI gates

`apple-intelligence-ml` is a Codex plugin for source-backed Apple Intelligence and Apple ML implementation workflows.

It stores public-safe metadata, links, hashes, summaries, availability evidence, WWDC distillations, generated references, and original guidance. It excludes raw Apple DocC JSON, copied Apple prose, Apple images, raw WWDC transcripts, large sample-code blocks, secrets, and proprietary branding.

## Install

Install from a local checkout:

```bash
git clone https://github.com/dobson980/Apple-Intelligence-and-ML-Codex-Plugin.git
cd Apple-Intelligence-and-ML-Codex-Plugin
codex plugin marketplace add .
codex plugin add apple-intelligence-ml --marketplace apple-ai-ml
```

Then restart Codex and start a new thread. In the Codex app, you can also open **Plugins**, switch to the `Apple AI ML` marketplace, and add `apple-intelligence-ml`.

## Use

Ask Codex to use the plugin or one of its bundled skills:

```text
@apple-intelligence-ml Plan a Foundation Models feature with availability gates and tests.
Use $foundation-models to review this LanguageModelSession integration.
Use $core-ai to design an OS27 Core AI model deployment path.
Use $app-intents-apple-intelligence to expose this workflow to Siri and Shortcuts.
Use $evaluations to build an evaluation plan for these agentic tool calls.
```

## Skills

Bundled skills:

`foundation-models`, `core-ai`, `core-ml`, `python-apple-fm-sdk`, `app-intents-apple-intelligence`, `visual-intelligence`, `evaluations`, `app-intents-testing`, `music-understanding`, `apple-ai-media-vision`, `image-playground`, `core-spotlight-llm-search`, `apple-ai-safety-security`, `apple-ai-performance-debugging`, and `apple-doc-refresh`.

Each skill has a compact `SKILL.md`, local icon, `agents/openai.yaml`, and generated source-backed reference in `skills/<slug>/references/index.md`.

## Current Generated State

- 19 configured public source roots.
- 15 bundled skills.
- 1,606 generated schema v6 topic rows.
- 28 WWDC sessions.
- 1,739 curated examples.
- 1,456 source limitation entries are recorded in `generated/final-review-report.json`.
- 1,463 verified limitation rows.
- 0 unresolved limitation rows remain.
- 954 verified missing-availability rows.
- 0 unresolved missing availability rows remain.
- 6 parser limitation rows.

## Layout

- `.codex-plugin/plugin.json` - installable plugin manifest.
- `.agents/plugins/marketplace.json` - local marketplace entry so this checkout can be added directly to Codex.
- `agents/openai.yaml` - plugin-level Codex metadata and default prompt.
- `skills/` - bundled Codex skills, each with compact `SKILL.md`, `agents/openai.yaml`, local icon, and generated reference.
- `assets/` - original bitmap artwork for the plugin and every skill.
- `sources/` - reviewed source manifests, skill playbooks, WWDC metadata, and example recipes.
- `generated/` - public-safe indexes and reports, including `generated/extraction-coverage.json`.
- `schemas/` - JSON Schema contracts for source manifests, topic records, coverage, and skill metadata.
- `src/apple_ai_ml_plugin_pipeline/` - parser, generation, reporting, validation, and CLI helpers.
- `references/` - shared public-safe distilled references.
- `scripts/` - thin CLI wrappers and skill validators.
- `docs/` - documentation router, source refresh runbook, and release audit evidence.

## Validate

Use the same checks before opening a PR:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -U pip
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/python scripts/apple_doc_pipeline.py validate
.venv/bin/python scripts/audit_docs.py --json
.venv/bin/python -m pytest -q
PYTHONWARNINGS=error::DeprecationWarning .venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py
.venv/bin/python -m apple_ai_ml_plugin_pipeline --contract-smoke
.venv/bin/python validate_plugin.py .
for d in skills/*; do .venv/bin/python scripts/quick_validate.py "$d"; done
git diff --check
git status --short --ignored
```

## Refresh Sources

Use the canonical pipeline when Apple docs, WWDC source metadata, skill playbooks, schemas, or generated references change:

```bash
export APPLE_WWDC_CORPUS="/path/to/Foundation Models and CoreML"
.venv/bin/python scripts/apple_doc_pipeline.py --force-refresh all
.venv/bin/python scripts/apple_doc_pipeline.py validate
```

Use `.venv/bin/python scripts/apple_doc_pipeline.py all` for a cached local refresh. Raw downloaded source material stays under ignored cache paths.

See `docs/runbooks/source-refresh.md` for the full refresh, validation, rollback, and public-safety checklist.

## Public Safety

Validation fails on raw Apple DocC JSON, raw WWDC transcript text, Apple images, large copied sample-code blocks, secrets, stale generated surfaces, weak examples, missing curation metadata, invalid symbols/signatures, unresolved limitations, weak WWDC cues, or unsupported local paths.

`generated/source-quality-report.md` currently reports `Overall quality status: pass-with-limits` only because verified Apple/source absences are surfaced as limitations instead of counted as coverage. Missing availability rows are included only when absence is verified with evidence; they are not treated as completed availability coverage.

## Contributing

Read `CONTRIBUTING.md` before changing source manifests, generated outputs, skill references, or public docs. Keep changes public-repo-safe, source-backed, and validated with the local matrix above.

## Security

Do not include secrets, private data, raw transcripts, Apple-proprietary material, or local-only credentials in issues, pull requests, examples, generated outputs, or screenshots. Report public-safety or secret-leak concerns using `SECURITY.md`.

## License

MIT. See `LICENSE`.
