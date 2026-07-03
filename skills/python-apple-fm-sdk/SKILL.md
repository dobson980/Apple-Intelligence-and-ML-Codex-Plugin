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
- Streaming and Transcript API topics: verify text-only snapshot output, cancellation, replay, and transcript boundaries.
- Guided Generation and Generable topics: verify structured output definitions, schema limits, parsing behavior, and failure handling.

## Workflow

1. Create a project-local virtual environment, run `pip install apple-fm-sdk`, then record Python, macOS, Xcode, Apple Intelligence, and package versions.
2. Smoke test imports with `python -c "import apple_fm_sdk as fm; print(fm.SystemLanguageModel().is_available())"` before writing longer scripts.
3. Build a minimal async Python session using `import apple_fm_sdk as fm`, `fm.SystemLanguageModel().is_available()`, `fm.LanguageModelSession()`, and `await session.respond(prompt)`.
4. Add streaming only after the non-streaming path works: iterate `session.stream_response(prompt)`, treat each yielded value as the latest complete text snapshot, enforce a timeout, then reconcile the final snapshot with the expected output.
5. Model guided generation with `@fm.generable`, `fm.guide(...)`, and `await session.respond(prompt, generating=Type)` or with an exported Swift JSON schema passed as `json_schema`.
6. Wrap tools as small Python callables with typed inputs, bounded side effects, structured errors, and audit records for each invocation.
7. Handle attachments with file existence checks, media type checks, size limits, redaction policy, and fallback prompts for missing files.

## Verification

- Run `pip install apple-fm-sdk`, then `python -c "import apple_fm_sdk as fm; print(fm.SystemLanguageModel().is_available())"` and capture command output plus platform prerequisites.
- Run a minimal async script that creates `fm.LanguageModelSession()` and calls `await session.respond(prompt)` against a stable fixture prompt.
- Compare `await session.respond(prompt)` with `async for snapshot in session.stream_response(prompt)` for the same fixture, including cancellation, timeout, snapshot replacement, and final-output reconciliation behavior.
- Validate guided-generation outputs from `@fm.generable` or `json_schema` against expected schema fields, missing-field cases, invalid values, and Swift parity fixtures.
- Exercise each tool wrapper with valid input, invalid input, raised exceptions, and denied side-effect scenarios.

## Anti-Patterns

- Installing the SDK globally and then treating local machine state as a reproducible project setup.
- Assuming Python scripts have the same entitlements, app lifecycle, or privacy prompts as an iOS or macOS app.
- Appending streamed snapshots as if they were deltas, or treating any streamed value as committed before completion and validation have both finished.
- Letting Python schemas diverge from Swift @Generable or generated-content contracts without a parity review.
- Passing raw local files as attachments without size checks, type checks, redaction, or public-safe fixture substitutes.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
