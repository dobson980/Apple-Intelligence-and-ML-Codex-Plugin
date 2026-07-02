# Source Refresh Runbook

> **Type:** runbook
> **For:** maintainers and Codex agents
> **Answers:** How do we refresh Apple AI/ML source metadata and prove the result is public-safe?
> **Prerequisites:** Python 3.11+, network access for live refreshes, optional local WWDC corpus
> **Not covered:** storing raw Apple DocC JSON, committing raw WWDC transcripts, or claiming Apple affiliation
> **Canonical sources:** `scripts/apple_doc_pipeline.py`, `sources/apple-doc-seeds.json`, `sources/wwdc-sources.json`, `generated/extraction-coverage.json`, `tests/test_plugin_contract.py`
> **Trigger:** source seed changes, Apple documentation drift review, WWDC corpus refresh, skill playbook changes
> **Impact:** regenerates public-safe indexes, skill references, WWDC index, coverage reports, and fact surfaces
> **Rollback:** restore the previous committed `sources/`, `generated/`, `skills/`, `references/`, and asset changes with version control
> **Escalation:** stop and inspect `generated/source-quality-report.md` and validation stderr before committing if coverage is not `pass`

## Happy Path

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

Use `python scripts/apple_doc_pipeline.py --force-refresh all` when the task is to review live Apple source drift. Without `--force-refresh`, the pipeline reuses ignored `.cache/` files where present.

## Review Checklist

- `generated/extraction-coverage.json` reports `status: "pass"`.
- `generated/source-quality-report.md` reports `Public-safety status: pass`.
- `generated/source-graph.json` has `raw_cache_committed: false` and no fetch errors.
- `generated/apple-ai-ml-topic-index.jsonl` and `generated/apple-ai-ml-availability.jsonl` have matching row counts and canonical IDs.
- `generated/wwdc-extraction-index.jsonl` contains digest hashes and does not contain transcript text.
- `skills/*/SKILL.md` remains compact; detailed guidance stays in `skills/<slug>/references/index.md`.
- No raw Apple DocC JSON, raw WWDC transcript files, Apple images, copied Apple sample code blocks, secrets, or proprietary branding are staged.

## Common Failures

- **Coverage partial:** run `python scripts/apple_doc_pipeline.py generate` after `discover` and `crawl`; check case-normalized source roots and missing child cache rows.
- **WWDC manifest stale:** rebuild with `APPLE_WWDC_CORPUS` pointing at the reviewed local corpus, then rerun validation.
- **Availability surface stale:** regenerate so `generated/apple-ai-ml-availability.jsonl` is derived from the current topic index.
- **Public-safety audit fails:** remove the flagged raw or proprietary file; preserve only links, hashes, metadata, and original summaries.
