# Source Refresh Runbook

This project is not affiliated with Apple.

> **Type:** runbook
> **For:** maintainers and Codex agents
> **Answers:** How do we refresh Apple AI/ML source metadata and prove the result is public-safe?
> **Prerequisites:** Python 3.11+, network access for live refreshes, optional local WWDC corpus
> **Not covered:** storing raw Apple DocC JSON, committing raw WWDC transcripts, or claiming Apple affiliation
> **Canonical sources:** `scripts/apple_doc_pipeline.py`, `sources/apple-doc-seeds.json`, `sources/wwdc-sources.json`, `generated/extraction-coverage.json`, `tests/test_plugin_contract.py`
> **Trigger:** source seed changes, Apple documentation drift review, WWDC corpus refresh, skill playbook changes
> **Impact:** regenerates public-safe indexes, skill references, WWDC index, coverage reports, and fact surfaces
> **Rollback:** restore the previous committed `sources/`, `generated/`, `skills/`, `references/`, and asset changes with version control
> **Escalation:** stop and inspect `generated/source-quality-report.md` and validation stderr before committing if coverage is not `pass` or the source quality status is `fail`

## Happy Path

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
.venv/bin/python /Users/tomdobson/.codex/skills/robust-docs/scripts/audit_doc_system.py . --json
git status --short --ignored
```

`APPLE_WWDC_CORPUS` must point at the reviewed local WWDC corpus folder when WWDC session metadata is refreshed. Use `.venv/bin/python scripts/apple_doc_pipeline.py all` for a cached local refresh. Without `--force-refresh`, the pipeline reuses ignored `.cache/` files where present.

## Generated Outputs

- `generated/apple-ai-ml-topic-index.jsonl` - schema v6 topic rows with evidence, recipe provenance, domain match reasons, curated source-backed examples, explicit optional limitations, curation metadata, and quality fields.
- `generated/apple-ai-ml-availability.jsonl` - availability mirror with verified limitation evidence.
- `generated/source-quality-report.md` - pass/pass-with-limits/fail quality scorecard, limitation counters, and blocker list.
- `generated/coverage-report.md` - source-root and per-skill coverage summary.
- `generated/source-graph.json` - crawl/discovery provenance without raw source content.
- `generated/wwdc-extraction-index.jsonl` and `references/wwdc-index.md` - curated WWDC distillations.

## Review Checklist

- `generated/extraction-coverage.json` reports `status: "pass"`.
- `generated/source-quality-report.md` reports `Public-safety status: pass` and either `Overall quality status: pass` or `Overall quality status: pass-with-limits`.
- `generated/source-quality-report.md` reports zero synthetic/template examples, zero boilerplate examples, zero repeated example structures, zero weak fallback summaries, zero DocC artifact rows, zero weak WWDC cues, zero rows missing example curation metadata, zero generic pitfalls, zero invalid symbols/signatures, zero hidden partial rows, and zero unresolved limitation rows.
- Current committed final counters: 1,606 topic rows, 1,739 real examples, 28/28 WWDC quality rows, 1,463 verified limitation rows, 954 verified missing-availability rows, 6 parser limitations, and 0 unresolved limitations.
- Missing availability rows have `availability_evidence.status: "verified-absent"`, a reviewed reason, and `quality.availability: "limitation"`.
- `generated/source-graph.json` has `raw_cache_committed: false` and no fetch errors.
- `generated/apple-ai-ml-topic-index.jsonl` and `generated/apple-ai-ml-availability.jsonl` have matching row counts and canonical IDs.
- `generated/wwdc-extraction-index.jsonl` contains digest hashes and does not contain transcript text.
- `skills/*/SKILL.md` remains compact; detailed guidance stays in `skills/<slug>/references/index.md`.
- No raw Apple DocC JSON, raw WWDC transcript files, Apple images, copied Apple sample code blocks, secrets, or proprietary branding are staged.

## Inspect Source Drift

Run `.venv/bin/python scripts/apple_doc_pipeline.py --force-refresh all`, then review `generated/freshness-diff.md`, `generated/source-graph.json`, and the git diff for `generated/apple-ai-ml-topic-index.jsonl`. Treat changed hashes, new topics, missing crawl URLs, and OS26+/OS27 availability text as review prompts before committing.

## Add Source Roots

Add public source roots to `sources/apple-doc-seeds.json` with title, URL, endpoint, owning skills, and tags. Run the force-refresh command, confirm the new root appears in `generated/source-graph.json`, and ensure generated rows have evidence fields, source-backed examples where required, and public-safe summaries.

## Add WWDC Sessions

Place reviewed local session files under the folder referenced by `APPLE_WWDC_CORPUS`. Keep raw transcripts out of the repository. Rerun the force-refresh command, then confirm `sources/wwdc-sources.json` has curated `workflow_fixture`, `expected_result`, `fallback_assertion`, `regression_target`, `weak_cue_reviewed: true`, takeaways, APIs/concepts, resource links, `public_safe_workflows`, code-oriented `public_safe_code_examples` only when code files exist, OS relevance, and digest hashes for the session.

## Handle OS26+/OS27 Beta Drift

Do not infer availability from marketing text or session titles. Parse DocC platform metadata, prose availability, beta/deprecated notes, and inherited source-root context. If Apple does not publish per-topic availability, keep the verified limitation and let the quality report show the gap instead of converting it to coverage.

## Common Failures

- **Coverage partial:** run `.venv/bin/python scripts/apple_doc_pipeline.py all`; check case-normalized source roots and missing child cache rows.
- **WWDC manifest stale:** rebuild with `APPLE_WWDC_CORPUS` pointing at the reviewed local corpus, then rerun validation.
- **Availability surface stale:** regenerate so `generated/apple-ai-ml-availability.jsonl` is derived from the current topic index.
- **Public-safety audit fails:** remove the flagged raw or proprietary file; preserve only links, hashes, metadata, and original summaries.
