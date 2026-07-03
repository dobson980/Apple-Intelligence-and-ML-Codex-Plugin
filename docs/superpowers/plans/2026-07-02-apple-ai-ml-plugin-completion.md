# Apple AI/ML Plugin Completion Plan (Superseded)

> **Type:** implementation plan
> **For:** Codex agents maintaining this plugin
> **Answers:** What acceptance gates defined the pre-Phase-6 rebuilt Apple AI/ML plugin?
> **Prerequisites:** completed scaffold plan in `docs/superpowers/plans/2026-07-01-apple-intelligence-ml-plugin.md`
> **Not covered:** committing raw Apple source material, copied Apple samples, Apple assets, or affiliation claims
> **Canonical sources:** `scripts/apple_doc_pipeline.py`, `tests/test_plugin_contract.py`, `tests/test_pipeline_contracts.py`, `tests/test_pipeline_quality_regressions.py`, `generated/extraction-coverage.json`
> **Change triggers:** pipeline extraction changes, new source families, skill set changes, generated fact-surface changes

This is a superseded Phase 5 completion snapshot. Use `docs/superpowers/plans/2026-07-02-apple-ai-ml-plugin-phase-6-final-audit.md` and `generated/source-quality-report.md` for current Phase 6 quality status.

## Superseded Status Snapshot

- Coverage status: pass
- Parsed topic rows: 1607
- Source roots expected: 19
- Source roots discovered: 19
- Availability rows: 1607
- WWDC extraction rows: 28
- Topic schema version: 3
- Source quality status: pass-with-limits

## Acceptance Gates

- [x] Public-safe plugin manifest, agent metadata, skills, playbooks, references, and assets exist.
- [x] `image-playground` is included as a first-class skill with source seeds, playbook, generated reference, and asset.
- [x] JSON Schema contracts cover seeds, topic records, WWDC sources, coverage, and skill manifests.
- [x] Recursive DocC normalization parses discovered child endpoint caches and records coverage without mixed-case root drift.
- [x] Generated fact surfaces include source graph, availability, WWDC extraction, extraction coverage, and source quality reports.
- [x] Generated topic rows include source evidence, availability evidence, example evidence, relationship evidence, and per-row quality status.
- [x] Fallback examples, exact absent-availability wording, placeholder relationship coverage, weak WWDC cue patterns, and unresolved missing availability are rejected by tests.
- [x] Python Apple FM SDK rows expose symbols/signatures or verified parser limitations.
- [x] WWDC sessions expose curated takeaways, APIs/concepts, resource links, public-safe examples, OS relevance, and Core ML/Core AI routing.
- [x] Coverage status is `pass` with no missing, error, or partial roots.
- [x] Validation rejects stale availability, WWDC extraction, source graph, coverage, and public-safety surfaces.
- [x] README, docs index, refresh runbook, and CI workflow route maintainers to the validation workflow.
- [x] Final manual representative row and WWDC review is complete.
- [x] Independent final audit is complete with no blocking P1/P2 findings.
- [x] Final verification suite has been rerun after all review feedback.

## Verification Commands

```bash
.venv/bin/python scripts/apple_doc_pipeline.py --force-refresh all
.venv/bin/python scripts/apple_doc_pipeline.py validate
.venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py
.venv/bin/python -m apple_ai_ml_plugin_pipeline --contract-smoke
.venv/bin/python /Users/tomdobson/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py .
for d in skills/*; do .venv/bin/python /Users/tomdobson/.codex/skills/.system/skill-creator/scripts/quick_validate.py "$d"; done
```

Run these sequentially because some contract tests temporarily mutate generated files and restore them.
