# Final Release Audit

This project is not affiliated with Apple.

> **Type:** Final release audit
> **For:** Maintainers preparing the public Apple Intelligence and ML Codex Plugin release
> **Answers:** Whether the refreshed schema v6 generated state is release-ready and public-safe
> **Prerequisites:** Final forced refresh and serial verification matrix
> **Not covered:** Apple affiliation, raw Apple source storage, or production app integration advice
> **Canonical sources:** `generated/source-quality-report.md`, `generated/final-review-report.json`, `generated/apple-ai-ml-topic-index.jsonl`, `sources/wwdc-sources.json`

## Release Candidate Facts

- Topic rows: 1,606 schema v6 rows.
- WWDC sessions: 28 public-safe curated sessions.
- Curated examples: 1,739 examples with recipe provenance, domain match reason, curation level, specificity terms, and verification focus.
- Source limitation entries: 1,456.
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
- Semantic recipe mismatch count: 0.
- Cross-domain recipe leakage count: 0.
- Invalid cross-skill example count: 0.
- Missing recipe provenance count: 0.
- Repeated example title over threshold count: 0.
- Repeated example opening over threshold count: 0.

## Independent Review Tracks

Final disposition is recorded in `generated/final-review-report.json`. Release acceptance requires each track to report no unresolved P1, P2, or P3 findings.

- Semantic example alignment: samples protected image, vision, and Private Cloud Compute rows; verifies recipe eligibility is primary, secondary, or explicit cross-skill before keyword ranking.
- Schema and quality gates: validates schema v6 provenance fields, semantic counters, and deprecation-warning-clean pytest execution.
- Public safety and source limits: audits raw source leakage, copied prose/code, assets, secrets, affiliation language, and accepted upstream Apple source limitations.
- Skill and plugin contract: validates plugin contract smoke output, plugin manifest validation, and all skill quick-validation checks.
- Release docs and handoff: checks README, runbook, audit docs, generated facts, and git hygiene.

## Public-Safety Statement

The committed generated surfaces contain source URLs, hashes, counts, original summaries, availability notes, curated workflow fixtures, and source-family metadata. They do not contain raw Apple DocC JSON, raw WWDC transcript text, Apple images, copied Apple sample-code blocks, secrets, or proprietary branding.

## Remaining Limitations

Remaining limitations are verified upstream-source absences only. They are surfaced in `generated/source-quality-report.md` as pass-with-limits evidence, primarily missing per-topic availability metadata and sparse relationship/symbol evidence where the upstream source does not publish it.

## Verification Matrix

Run serially:

```bash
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
