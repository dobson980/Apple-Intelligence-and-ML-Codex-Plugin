# Phase 6 Final Audit-Proof Completion Plan

> Superseded by `docs/reviews/final-release-audit.md` for current release readiness. This file remains as the historical Phase 6 quality-semantics plan.

> **Type:** Implementation plan
> **For:** Apple Intelligence and ML Codex Plugin source-quality hardening
> **Answers:** How Phase 6 replaces false-positive quality coverage with auditable pass-with-limits semantics
> **Prerequisites:** Local repository checkout, public source cache or network access, pytest, plugin validation scripts
> **Not covered:** Publishing the plugin, committing raw Apple source material, or adding new top-level skills without evidence
> **Canonical sources:** Generated topic index, availability surface, source-quality report, coverage report, skill references, and public source URLs/hashes

## Summary

Phase 6 turns the plugin from "validators pass" into "quality claims are defensible." The main fix is to stop counting synthetic or partial coverage as complete: verified source absences may pass only as explicit limitations, while generic examples, generic pitfalls, invalid symbols, hidden partials, stale docs, and weak gates must fail.

**Execution goal to set first:** `Complete Phase 6 of the Apple Intelligence and ML Codex Plugin so final audit finds no synthetic/template examples, no generic pitfalls, no hidden partial coverage, no invalid symbols/signatures, honest pass-with-limitations reporting, source-backed skill references, refreshed generated outputs, passing validators, and clean independent review.`

Do not mark the goal complete until every acceptance gate below passes and independent review finds no P1/P2 issues.

## Key Changes

- Save this plan as `docs/superpowers/plans/2026-07-02-apple-ai-ml-plugin-phase-6-final-audit.md` before implementation.
- Replace the Phase 5 false-pass model with a strict quality model:
  - `pass`: source-backed and complete for that field.
  - `limitation`: Apple/source genuinely does not publish the field and the limitation has evidence.
  - `fail`: synthetic, generic, invalid, unresolved, stale, or unsupported.
- Increment generated topic schema to `schema_version: 3`.
- Update `schemas/topic-record.schema.json`, `generated/apple-ai-ml-topic-index.jsonl`, `generated/apple-ai-ml-availability.jsonl`, `generated/source-quality-report.md`, `generated/coverage-report.md`, and skill references to use the new semantics.
- Add explicit generated counters:
  - `Synthetic/template examples count`
  - `Generic pitfalls count`
  - `Invalid symbol/signature count`
  - `Hidden partial rows count`
  - `Verified limitation rows count`
  - `Unresolved limitation rows count`
- Overall status rules:
  - `pass` only when there are zero limitations and zero blockers.
  - `pass-with-limits` when every limitation is verified and surfaced.
  - `fail` when any synthetic/generic/invalid/unresolved/stale condition exists.
- Update README and runbook language so they no longer claim placeholder relationship coverage fails unless the actual gate enforces it.

## Implementation Work

- Start with tests, then code:
  - Create `tests/test_phase6_final_quality_gates.py`.
  - Keep Phase 5 tests only if they still add value; rename or replace misleading assertions.
  - Tests must fail on the current Phase 5 state before implementation.
- Fix generic availability/pitfall handling:
  - Remove the generic "Treat platform availability as unknown..." output.
  - For verified missing availability, emit source-specific limitation evidence such as `article-without-per-topic-availability`, `sphinx-docs-no-platform-table`, `wwdc-session-not-api-reference`, or `github-repo-not-platform-reference`.
  - A verified missing field may be a limitation, but it must not be counted as coverage.
- Fix examples:
  - Delete generated phrases such as "Build a focused workflow around...", "Build the smallest SDK workflow...", and any renamed equivalent.
  - Only count examples as real when derived from source article steps, sample/resource links, curated WWDC examples, or reviewed playbook content.
  - Rows without source-backed examples must have `quality.examples = limitation`, not fake examples.
- Fix relationships:
  - Crawl and preserve real `topicSections`, references, see-also links, hierarchy, resource links, and subtopic ownership.
  - Rows with no source-published relationships must have verified limitation evidence.
  - Relationship placeholders must never count as real relationship coverage.
- Fix Python Apple FM SDK extraction:
  - Reject Python keywords, prose nouns, package names, and string-call snippets as API signatures.
  - Keep only valid importable names, documented classes/functions/decorators, CLI commands, and documented method signatures.
  - `class in()`, `class Cat()`, `class apple_fm_sdk()`, and `respond("...")`-style snippets must fail tests.
- Refactor pipeline maintainability:
  - Keep `runner.py` as CLI only.
  - Split `_core.py` into focused modules for quality gates, availability, examples, relationships, reports, skill generation, and source normalization.
  - Leave `_core.py` only as a compatibility wrapper if needed; it must not remain the main 3k+ line implementation.
- Regenerate all derived outputs using `scripts/apple_doc_pipeline.py --force-refresh all`.
- Update every affected `skills/<slug>/references/index.md` so skill guidance reflects source-backed facts, verified limitations, and curated examples without bloating `SKILL.md`.
- Keep public-repo safety unchanged: no raw Apple DocC JSON, raw WWDC transcripts, Apple images, copied Apple sample code blocks, secrets, or proprietary branding.

## Subagent Review Plan

Use subagents after implementation, with raw artifacts and no leaked expected answers.

- Quality-gate red-team: audit generated reports, schemas, and tests for false-pass loopholes.
- Source-backed-content audit: inspect representative Core ML, Foundation Models, App Intents, Visual Intelligence, Core AI, Python SDK, and WWDC rows for synthetic content.
- Skill forward tests:
  - Use Foundation Models skill for guided generation/tool workflow.
  - Use Core ML skill for compute plan/model deployment workflow.
  - Use Visual Intelligence skill for semantic search/App Intents workflow.
  - Use Python Apple FM SDK skill for streaming/guided/evaluation workflow.
  - Use App Intents Testing skill for intent/entity regression tests.
- Documentation/public-safety audit: verify README/runbook claims match actual gates and no disallowed source material is committed.
- Fix every P1/P2 finding before completion; P3 findings may remain only if documented as non-blocking and not related to truthfulness, safety, or validation integrity.

## Test Plan

Required commands before goal completion:

```bash
python scripts/apple_doc_pipeline.py --force-refresh all
python scripts/apple_doc_pipeline.py validate
python -m pytest -q
PYTHONPATH=. python tests/test_plugin_contract.py
python -m apple_ai_ml_plugin_pipeline --contract-smoke
validate_plugin.py .
find skills -name SKILL.md -maxdepth 2 -print0 | xargs -0 -n1 scripts/quick_validate.py
```

Additional required assertions:

- No generated row contains Phase 5 generic example or generic pitfall phrases.
- No generated row has `quality.* = partial`; all former partials are `limitation` or `fail`.
- `source-quality-report.md` is `pass-with-limits` if verified limitations remain.
- `source-quality-report.md` is `fail` if synthetic examples, generic pitfalls, invalid symbols, hidden partials, unresolved limitations, raw-source leaks, or weak WWDC cues exist.
- Python SDK rows have zero invalid signatures and expose only reviewed/documented APIs.
- Every skill reference has source URLs, semantic hashes, availability or limitation evidence, and no copied raw transcripts or Apple sample code blocks.
- Independent subagent reviews report no unresolved P1/P2 issues.

## Assumptions

- Use the selected policy: **Pass With Limits**.
- Do not hard-fail verified Apple/source absences when the absence is real, evidenced, counted, and visible.
- Do hard-fail any attempt to disguise absence as coverage.
- Keep `SKILL.md` files compact; detailed facts stay in `skills/<slug>/references/index.md`.
- Do not create new top-level skills unless Phase 6 evidence shows an existing skill cannot cleanly own a source family.
- Do not call the goal complete because tests pass alone; completion requires tests, regenerated outputs, public-safety checks, and independent audit all passing.
