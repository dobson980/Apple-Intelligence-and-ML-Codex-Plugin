# Apple AI/ML Plugin Completion Plan

> **Type:** implementation plan
> **For:** Codex agents maintaining this plugin
> **Answers:** What acceptance gates define the current rebuilt Apple AI/ML plugin?
> **Prerequisites:** completed scaffold plan in `docs/superpowers/plans/2026-07-01-apple-intelligence-ml-plugin.md`
> **Not covered:** committing raw Apple source material, copied Apple samples, Apple assets, or affiliation claims
> **Canonical sources:** `scripts/apple_doc_pipeline.py`, `tests/test_plugin_contract.py`, `tests/test_pipeline_contracts.py`, `tests/test_pipeline_quality_regressions.py`, `generated/extraction-coverage.json`
> **Change triggers:** pipeline extraction changes, new source families, skill set changes, generated fact-surface changes

## Status Snapshot

- Coverage status: pass
- Parsed topic rows: 1597
- Source roots expected: 19
- Source roots discovered: 19
- Availability rows: 1597
- WWDC extraction rows: 28

## Acceptance Gates

- [x] Public-safe plugin manifest, agent metadata, skills, playbooks, references, and assets exist.
- [x] `image-playground` is included as a first-class skill with source seeds, playbook, generated reference, and asset.
- [x] JSON Schema contracts cover seeds, topic records, WWDC sources, coverage, and skill manifests.
- [x] Recursive DocC normalization parses discovered child endpoint caches and records coverage without mixed-case root drift.
- [x] Generated fact surfaces include source graph, availability, WWDC extraction, extraction coverage, and source quality reports.
- [x] Coverage status is `pass` with no missing, error, or partial roots.
- [x] Validation rejects stale availability, WWDC extraction, source graph, coverage, and public-safety surfaces.
- [x] README, docs index, refresh runbook, and CI workflow route maintainers to the validation workflow.
- [ ] Final forward-test review of representative skills is complete.
- [ ] Final verification suite has been rerun after all review feedback.

## Verification Commands

```bash
python scripts/apple_doc_pipeline.py generate
python scripts/apple_doc_pipeline.py validate
python -m pytest -q
PYTHONPATH=. python tests/test_plugin_contract.py
python -m apple_ai_ml_plugin_pipeline --contract-smoke
```

Run these sequentially because some contract tests temporarily mutate generated files and restore them.
