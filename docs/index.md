# Documentation Index

This project is not affiliated with Apple.

> **Type:** router
> **For:** maintainers and Codex agents
> **Answers:** Where are the setup, refresh, generated-reference, and completion-status docs?
> **Prerequisites:** repository checkout
> **Not covered:** raw Apple source storage, Apple affiliation, or production app integration
> **Canonical sources:** `README.md`, `AGENTS.md`, `scripts/apple_doc_pipeline.py`, `generated/extraction-coverage.json`
> **Change triggers:** plugin manifest, pipeline commands, generated fact surfaces, CI gates

## Routes

- Start with `README.md` for repo purpose, layout, and the happy-path commands.
- Use `AGENTS.md` for agent operating constraints and public-repo-safety rules.
- Use `CONTRIBUTING.md` for contributor workflow, validation expectations, and PR checklist.
- Use `SECURITY.md` for reporting secret leaks, raw-source exposure, or public-safety concerns.
- Use `docs/runbooks/source-refresh.md` when refreshing Apple source metadata, WWDC distillations, generated references, or skill assets.
- Use `docs/reviews/final-release-audit.md` for the current release audit, final quality counters, independent review tracks, and verification matrix.
- Use `docs/superpowers/plans/2026-07-01-apple-intelligence-ml-plugin.md` for the original implementation scaffold.
- Use `docs/superpowers/plans/2026-07-02-apple-ai-ml-plugin-phase-6-final-audit.md` only as the superseded Phase 6 quality-semantics snapshot.
- Use `docs/superpowers/plans/2026-07-02-apple-ai-ml-plugin-completion.md` only as the superseded pre-Phase-6 completion snapshot.

## Fact Plane

- `.agents/plugins/marketplace.json` owns the local marketplace entry for installing this checkout through Codex.
- `sources/apple-doc-seeds.json` owns source root selection and skill ownership.
- `sources/wwdc-sources.json` owns public-safe WWDC session indexing.
- `sources/skill-playbooks/` owns generated skill workflow depth.
- `schemas/` owns machine-readable contracts.
- `generated/` owns public-safe fact surfaces and reports. Do not maintain generated enumerations by hand.
