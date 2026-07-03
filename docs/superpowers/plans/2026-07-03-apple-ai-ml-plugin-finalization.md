# Apple AI/ML Plugin Finalization Plan

> **Type:** Finalization implementation plan
> **For:** Maintainers completing the Apple Intelligence and ML Codex Plugin release pass
> **Answers:** What work converts Phase 7 from mechanical validation to final content-quality audit proof
> **Prerequisites:** Phase 7 generated state, local WWDC corpus, and the source refresh pipeline
> **Not covered:** Apple upstream API changes after the final refresh
> **Canonical sources:** `generated/source-quality-report.md`, `generated/final-review-report.json`, `docs/reviews/final-release-audit.md`

Date: 2026-07-03
Status: active
Supersedes: `docs/reviews/phase-7-final-audit.md`

## Goal

Finalize the public Apple AI/ML Codex plugin so Phase 7 moves from mechanically validated to content-quality audit proof. The pass is complete only when validation, tests, generated quality counters, release audit artifacts, and git state prove there are no unresolved P1/P2/P3 release blockers.

## Required Outcomes

- Topic records use schema v5.
- Every generated example has `curation_level`, `specificity_terms`, and `verification_focus`.
- WWDC source records have curated workflow fixture, expected result, fallback assertion, regression target, and `weak_cue_reviewed: true`.
- Generated quality report exposes final counters and all are zero:
  - `Boilerplate example count`
  - `Repeated example structure count`
  - `Weak fallback summary count`
  - `DocC artifact row count`
  - `Weak WWDC cue count`
  - `Rows missing required curation metadata count`
- Validation fails on any nonzero final content-quality counter.
- Generated references contain no formulaic examples, weak fallback summaries, DocC figure/table/media topic rows, or weak WWDC cue fragments.
- Final audit artifacts report no unresolved P1/P2/P3 findings.
- The branch contains a Phase 7 checkpoint commit and a finalization commit.

## Execution Steps

1. Preserve the Phase 7 checkpoint on `codex/apple-intelligence-ml-plugin`.
2. Add final failing quality tests first, including schema v5-only expectations and isolation-safe negative validation tests.
3. Strengthen quality gates, validation, and reports so final generated-content regressions fail hard.
4. Filter DocC non-topic artifacts before canonical topic row creation.
5. Replace formulaic generated examples with source-backed framework recipes.
6. Replace weak fallback summaries with curated root/source summaries or filter/fail low-value rows.
7. Render WWDC workflows from curated fixture/result/fallback/regression fields instead of cue fragments.
8. Run the forced source refresh with `APPLE_WWDC_CORPUS` set to the local corpus path.
9. Review regenerated topic, availability, WWDC, graph, coverage, quality, and skill reference outputs.
10. Update README, source-refresh runbook, docs index, final release audit, and generated final review report.
11. Run independent read-only audits for content quality, public safety, pipeline architecture, skill forward tests, and docs/release consistency.
12. Run the final serial verification matrix exactly as documented in the handoff.
13. Commit final changes as `chore: finalize apple ai ml plugin quality gates`.

## Final Verification Matrix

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

## Public Safety Constraints

Do not commit raw Apple DocC JSON, raw WWDC transcripts, Apple images, copied Apple sample code blocks, secrets, or proprietary branding. Preserve source URLs, semantic hashes, availability notes, and source family metadata in generated files. Retain the plugin's non-affiliation notice in public docs and metadata.
