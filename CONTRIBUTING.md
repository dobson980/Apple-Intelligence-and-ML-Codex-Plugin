# Contributing

This project is not affiliated with Apple.

> **Type:** guide
> **For:** contributors and maintainers
> **Answers:** How should changes be scoped, validated, and kept public-repo-safe?
> **Prerequisites:** repository checkout, Python 3.11+, Codex CLI or app for plugin testing
> **Not covered:** Apple source licensing advice, production app support, or private workspace policy
> **Canonical sources:** `AGENTS.md`, `README.md`, `scripts/apple_doc_pipeline.py`, `docs/runbooks/source-refresh.md`, `generated/source-quality-report.md`
> **Change triggers:** source seeds, generated surfaces, validation matrix, public safety policy, release process

## Scope Changes Carefully

- Keep source-backed content public-repo-safe: links, hashes, metadata, compact original summaries, and distilled guidance are allowed.
- Do not commit raw Apple DocC JSON, raw WWDC transcripts, Apple images, copied Apple sample code blocks, secrets, private data, or proprietary branding.
- Keep each `skills/<slug>/SKILL.md` compact. Put detailed generated guidance in `skills/<slug>/references/index.md`.
- Prefer the existing pipeline and schema patterns over one-off manual edits to generated content.

## Local Setup

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -U pip
.venv/bin/python -m pip install -e '.[dev]'
```

## Validation

Run this before opening a pull request:

```bash
.venv/bin/python scripts/apple_doc_pipeline.py validate
.venv/bin/python scripts/audit_docs.py --json
.venv/bin/python -m pytest -q
PYTHONWARNINGS=error::DeprecationWarning .venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py
.venv/bin/python -m apple_ai_ml_plugin_pipeline --contract-smoke
.venv/bin/python validate_plugin.py .
for d in skills/*; do .venv/bin/python scripts/quick_validate.py "$d"; done
git diff --check
```

## Refreshing Generated Content

Use the canonical refresh path when source roots, WWDC metadata, skill playbooks, examples, or schemas change:

```bash
export APPLE_WWDC_CORPUS="/path/to/Foundation Models and CoreML"
.venv/bin/python scripts/apple_doc_pipeline.py --force-refresh all
.venv/bin/python scripts/apple_doc_pipeline.py validate
```

Use `docs/runbooks/source-refresh.md` for the full source refresh checklist. Generated reports should be committed only when they are public-safe and validation-clean.

## Pull Request Checklist

- The change has a clear source of truth: source, schema, test, generated report, or official public URL.
- Public-safety checks pass with no raw Apple docs, raw transcripts, Apple images, large copied samples, or secrets.
- README, docs, and generated counts remain consistent with `generated/final-review-report.json`.
- Plugin and all skills validate.
- Any accepted limitation is evidence-backed and recorded as a limitation, not converted into unsupported coverage.
