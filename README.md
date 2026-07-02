# Apple Intelligence ML Codex Plugin

`apple-intelligence-ml` is a root Codex plugin for source-backed Apple Intelligence and ML implementation workflows.

It packages focused skills for Foundation Models, Core AI, Core ML, Python Apple FM SDK, App Intents, Visual Intelligence, Evaluations, AppIntentsTesting, MusicUnderstanding, media and vision workflows, Core Spotlight grounding, safety, performance, and documentation refreshes.

This project is not affiliated with Apple. It stores public-source metadata, links, hashes, compact summaries, and original implementation guidance. It does not commit raw Apple DocC JSON, copied Apple prose, Apple images, or large sample-code blocks.

## Layout

- `.codex-plugin/plugin.json` - installable plugin manifest.
- `skills/` - Codex skills bundled by the plugin.
- `assets/` - original bitmap artwork for plugin and skill UI.
- `sources/` - reviewed source manifests.
- `generated/` - committed public-safe indexes and reports.
- `references/` - shared distilled references.
- `scripts/apple_doc_pipeline.py` - rebuild, normalize, generate, and validate workflow.

## Refresh

```bash
python3 -m pip install -e '.[dev]'
export APPLE_WWDC_CORPUS="/path/to/Foundation Models and CoreML"
python3 scripts/apple_doc_pipeline.py all
python3 scripts/apple_doc_pipeline.py validate
python3 -m pytest -q
```

Use `python3 scripts/apple_doc_pipeline.py --force-refresh all` when reviewing live source drift instead of reusing the ignored local cache. Raw downloaded source material is cached only under ignored `.cache/` paths.
