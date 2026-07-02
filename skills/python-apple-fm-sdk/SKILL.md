---
name: python-apple-fm-sdk
description: "Python Apple FM SDK workflows for the fm CLI and Python package, sessions, streaming, guided generation, tools, evaluation workflows, and runnable Python examples."
---

# Python Apple FM SDK

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Set up a local Python environment for the fm CLI and apple_fm_sdk package without assuming app runtime entitlements.
- Build Python session or streaming scripts that automate Foundation Models prompts, transcripts, and repeatable outputs.
- Create guided generation, tool, or attachment examples that should remain behaviorally aligned with a Swift implementation.
- Run evaluation workflows from Python so prompt changes, tool behavior, and output schemas can be compared across versions.

## Required Source Reading

- Python Apple FM SDK Getting Started and GitHub topics: verify install steps, supported platforms, fm CLI usage, and package naming.
- Basic Usage, Session API, and SystemModel topics: verify session creation, generation options, errors, and model selection.
- Streaming and Transcript API topics: verify event handling, partial output, cancellation, replay, and transcript boundaries.
- Guided Generation and Generable topics: verify structured output definitions, schema limits, parsing behavior, and failure handling.

## Workflow

1. Create a project-local virtual environment, install the SDK as documented, and record Python, package, OS, and fm CLI versions.
2. Smoke test the fm CLI before writing code, then decide which tasks belong in shell automation and which need apple_fm_sdk APIs.
3. Build a minimal Python session around one prompt fixture, explicit generation options, deterministic inputs, and clear error handling.
4. Add streaming only after the non-streaming path works, with an event collector, timeout, cancellation, and final-output reconciliation.
5. Model guided generation with Python types or schemas that match the Swift contract, including optional fields and validation errors.
6. Wrap tools as small Python callables with typed inputs, bounded side effects, structured errors, and audit records for each invocation.
7. Handle attachments with file existence checks, media type checks, size limits, redaction policy, and fallback prompts for missing files.

## Verification

- Run documented fm CLI smoke commands and capture the installed command path, version output when available, and any platform prerequisites.
- Run a Python import check for apple_fm_sdk and execute one minimal non-streaming session against a stable fixture prompt.
- Compare streaming and non-streaming results for the same fixture, including cancellation, timeout, and final-output reconciliation behavior.
- Validate guided-generation outputs against expected schema fields, missing-field cases, invalid values, and Swift parity fixtures.
- Exercise each tool wrapper with valid input, invalid input, raised exceptions, and denied side-effect scenarios.

## Anti-Patterns

- Installing the SDK globally and then treating local machine state as a reproducible project setup.
- Assuming Python scripts have the same entitlements, app lifecycle, or privacy prompts as an iOS or macOS app.
- Treating streaming chunks as final output before the completion event and validation path have both finished.
- Letting Python schemas diverge from Swift @Generable or generated-content contracts without a parity review.
- Passing raw local files as attachments without size checks, type checks, redaction, or public-safe fixture substitutes.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
