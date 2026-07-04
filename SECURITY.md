# Security

This project is not affiliated with Apple.

> **Type:** policy
> **For:** users, contributors, and maintainers
> **Answers:** How should security, privacy, and public-safety concerns be reported and handled?
> **Prerequisites:** repository checkout or public repository access
> **Not covered:** Apple product vulnerability disclosure, OpenAI platform vulnerability disclosure, or private production app support
> **Canonical sources:** `README.md`, `AGENTS.md`, `generated/summary-copyright-audit.json`, `docs/reviews/final-release-audit.md`
> **Change triggers:** public-safety policy, validation gates, release process, dependency or credential handling

## Supported Versions

Only the current `main` branch and active release branches are supported for public-safety fixes.

## Report A Concern

Use a private security advisory or contact the repository maintainer if you find:

- committed secrets or private credentials
- raw Apple DocC payloads, raw WWDC transcripts, Apple images, or large copied Apple sample-code blocks
- proprietary branding or affiliation claims that should not be present
- generated references that expose private local paths or personal data
- dependency or script behavior that could write unsafe public artifacts

Do not include secrets, private data, or proprietary source material in a public issue.

## Validation Expectations

Before release, maintainers should run:

```bash
.venv/bin/python scripts/apple_doc_pipeline.py validate
.venv/bin/python scripts/audit_docs.py --json
.venv/bin/python -m pytest -q
.venv/bin/python validate_plugin.py .
```

`generated/summary-copyright-audit.json` must report `status: "pass"` with raw Apple docs, raw WWDC transcripts, Apple images, large copied sample blocks, and secret patterns marked absent.

## Scope Boundary

This plugin contains public-source metadata and original guidance for Codex workflows. It is not an Apple product, does not provide Apple security support, and should not be used to report vulnerabilities in Apple software or services.
