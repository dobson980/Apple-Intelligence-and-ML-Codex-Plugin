# Final Release Audit

This project is not affiliated with Apple.

> **Type:** Final release audit
> **For:** Maintainers preparing the public Apple Intelligence and ML Codex Plugin release
> **Answers:** Whether the refreshed schema v5 generated state is release-ready and public-safe
> **Prerequisites:** Final forced refresh and serial verification matrix
> **Not covered:** Apple affiliation, raw Apple source storage, or production app integration advice
> **Canonical sources:** `generated/source-quality-report.md`, `generated/final-review-report.json`, `generated/apple-ai-ml-topic-index.jsonl`, `sources/wwdc-sources.json`

## Release Candidate Facts

- Topic rows: 1,606 schema v5 rows.
- WWDC sessions: 28 public-safe curated sessions.
- Curated examples: 1,739 examples with curation level, specificity terms, and verification focus.
- Verified limitation rows: 1,463 rows; unresolved limitation rows: 0.
- Verified missing-availability rows: 954 rows; unresolved missing availability rows: 0.
- Parser limitation count: 6.
- Public-safety status: pass.
- Coverage status: pass.
- Overall quality status: pass-with-limits, limited to verified upstream-source absences surfaced in generated reports.

## Final Content Counters

- Boilerplate example count: 0.
- Repeated example structure count: 0.
- Weak fallback summary count: 0.
- DocC artifact row count: 0.
- Weak WWDC cue count: 0.
- Rows missing required curation metadata count: 0.

## Independent Review Tracks

Final disposition is recorded in `generated/final-review-report.json`. Release acceptance requires each track to report no unresolved P1, P2, or P3 findings.

- Content quality red-team: examples, summaries, WWDC text, and skill reference usefulness.
- Public-safety audit: raw source leakage, copied prose/code, assets, secrets, and affiliation language.
- Pipeline/architecture audit: schema v5, validation ordering, and no hidden dependency on `_legacy_core.py`.
- Skill forward-test audit: every skill can guide a coding agent through at least one realistic Apple AI/ML task.
- Docs/release audit: README, runbook, audit docs, and generated facts agree.

## Public-Safety Statement

The committed generated surfaces contain source URLs, hashes, counts, original summaries, availability notes, curated workflow fixtures, and source-family metadata. They do not contain raw Apple DocC JSON, raw WWDC transcript text, Apple images, copied Apple sample-code blocks, secrets, or proprietary branding.

## Remaining Limitations

Remaining limitations are verified upstream-source absences only. They are surfaced in `generated/source-quality-report.md` as pass-with-limits evidence, primarily missing per-topic availability metadata and sparse relationship/symbol evidence where the upstream source does not publish it.

## Verification Matrix

Run serially:

```bash
.venv/bin/python scripts/apple_doc_pipeline.py validate
.venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py
.venv/bin/python -m apple_ai_ml_plugin_pipeline --contract-smoke
.venv/bin/python validate_plugin.py .
for d in skills/*; do .venv/bin/python scripts/quick_validate.py "$d"; done
.venv/bin/python /Users/tomdobson/.codex/skills/robust-docs/scripts/audit_doc_system.py . --json
git status --short --ignored
```
