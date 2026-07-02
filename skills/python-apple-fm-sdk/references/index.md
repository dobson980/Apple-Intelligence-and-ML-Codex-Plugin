# Python Apple FM SDK Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-github`: 2 assigned topics
- `python-apple-fm-sdk`: 15 assigned topics

## Implementation Playbook

### Environment and fm CLI bootstrap flow

Keep setup local to the repository or scratch project. Start with `python -m venv .venv`, activate it, run `pip install apple-fm-sdk`, then verify `import apple_fm_sdk as fm` and model availability on the same Mac that will run scripts.

### apple_fm_sdk session construction pattern

Construct sessions with `fm.SystemLanguageModel().is_available()` and `fm.LanguageModelSession()` before calling `await session.respond(prompt)`. Keep prompt, options, and availability reason in the result metadata.

### Streaming event collection discipline

Treat `session.stream_response(prompt)` as an async iterator. Append chunks to a buffer, stream them to the caller only as partial output, and mark the answer committed only after the iterator completes or a timeout/cancel path records failure.

### Guided generation parity with Swift

Use `@fm.generable` classes and `fm.guide` constraints for Python-owned schemas; use `json_schema` when validating an exported Swift schema. Record schema version, missing fields, and parsing errors in evaluation outputs.

### Tool wrappers with explicit contracts

Expose tools as narrow functions with typed parameters, predictable return objects, and bounded side effects. Validate inputs before touching files, network, user data, or external services.

### Attachment handling and redaction checks

Resolve attachment paths explicitly, reject oversized or unsupported files, and keep raw local files out of durable logs. Use synthetic or redacted fixtures for public examples and evaluation datasets.

### Evaluation workflow integration plan

Use JSON fixtures shaped like `{"id":"case-1","prompt":"...","schema":null,"expected_contains":"..."}`. For each case, create a fresh session, call `respond`, compare expected text or schema fields, and write `evaluation_results.json` with `test_id`, `success`, `result` or `error`, SDK version, and prompt version.

### Swift and Python parity checkpoints

Maintain a parity table for prompt versions, schema fields, tool names, attachment semantics, and expected failures. Run the same fixture set in both languages before changing production prompts.

### Errors and retry handling boundaries

Classify setup errors, model availability errors, generation failures, parsing failures, and tool exceptions separately. Retry only idempotent work, and preserve enough metadata to diagnose failures without storing private content.

## Workflow

1. Create a project-local virtual environment, run `pip install apple-fm-sdk`, then record Python, macOS, Xcode, Apple Intelligence, and package versions.
2. Smoke test imports with `python -c "import apple_fm_sdk as fm; print(fm.SystemLanguageModel().is_available())"` before writing longer scripts.
3. Build a minimal async Python session using `import apple_fm_sdk as fm`, `fm.SystemLanguageModel().is_available()`, `fm.LanguageModelSession()`, and `await session.respond(prompt)`.
4. Add streaming only after the non-streaming path works: collect `async for chunk in session.stream_response(prompt)`, enforce a timeout, then reconcile chunks with the final expected output.
5. Model guided generation with `@fm.generable`, `fm.guide(...)`, and `await session.respond(prompt, generating=Type)` or with an exported Swift JSON schema passed as `json_schema`.
6. Wrap tools as small Python callables with typed inputs, bounded side effects, structured errors, and audit records for each invocation.
7. Handle attachments with file existence checks, media type checks, size limits, redaction policy, and fallback prompts for missing files.
8. Add an evaluation workflow that loads JSON fixtures with `id`, `prompt`, optional `schema`, and `expected_contains`, then emits JSON results with success, result or error, and runtime metadata.
9. Compare Swift and Python behavior for prompts, schemas, tool names, attachments, error handling, and streaming completion semantics.

## Verification Matrix

- Run `pip install apple-fm-sdk`, then `python -c "import apple_fm_sdk as fm; print(fm.SystemLanguageModel().is_available())"` and capture command output plus platform prerequisites.
- Run a minimal async script that creates `fm.LanguageModelSession()` and calls `await session.respond(prompt)` against a stable fixture prompt.
- Compare `await session.respond(prompt)` with `async for chunk in session.stream_response(prompt)` for the same fixture, including cancellation, timeout, and final-output reconciliation behavior.
- Validate guided-generation outputs from `@fm.generable` or `json_schema` against expected schema fields, missing-field cases, invalid values, and Swift parity fixtures.
- Exercise each tool wrapper with valid input, invalid input, raised exceptions, and denied side-effect scenarios.
- Run attachment fixtures for missing files, unsupported formats, oversized inputs, redacted public examples, and successful multimodal prompts.
- Run the evaluation workflow over JSON fixtures and confirm result artifacts include case id, prompt version, SDK version, success flag, result or error, metric values, and no private payloads.

## Anti-Patterns

- Installing the SDK globally and then treating local machine state as a reproducible project setup.
- Assuming Python scripts have the same entitlements, app lifecycle, or privacy prompts as an iOS or macOS app.
- Treating streaming chunks as final output before the completion event and validation path have both finished.
- Letting Python schemas diverge from Swift @Generable or generated-content contracts without a parity review.
- Passing raw local files as attachments without size checks, type checks, redaction, or public-safe fixture substitutes.
- Writing evaluation artifacts that contain full prompts, transcripts, tool payloads, secrets, or copied Apple source material.
- Hiding setup, model availability, parsing, and tool failures behind one generic exception that makes regressions hard to triage.

## Source Reading Checklist

- Python Apple FM SDK Getting Started and GitHub topics: verify install steps, supported platforms, fm CLI usage, and package naming.
- Basic Usage, Session API, and SystemModel topics: verify session creation, generation options, errors, and model selection.
- Streaming and Transcript API topics: verify event handling, partial output, cancellation, replay, and transcript boundaries.
- Guided Generation and Generable topics: verify structured output definitions, schema limits, parsing behavior, and failure handling.
- Tools, Attachment, and Evaluation topics: verify tool signatures, file attachment handling, dataset execution, and result formats.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.

- [Python Apple FM SDK](https://apple.github.io/python-apple-fm-sdk/) - Python Apple FM SDK: root metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `390a8473e705`.
- [Python Apple FM SDK GitHub](https://github.com/apple/python-apple-fm-sdk) - Python Apple FM SDK GitHub: root metadata for Python Apple FM SDK; tags sample-repo, python. Availability: Availability absent in metadata. Hash: `f180f573855a`.
- [Foundation Models Utilities](https://github.com/apple/foundation-models-utilities) - Foundation Models Utilities: root metadata for Foundation Models; tags sample-repo, swiftpm. Availability: Availability absent in metadata. Hash: `1759e882e39c`.
- [Getting Started](https://apple.github.io/python-apple-fm-sdk/getting_started.html) - Getting Started: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `b5b09d3f9c3b`.
- [Basic Usage](https://apple.github.io/python-apple-fm-sdk/basic_usage.html) - Basic Usage: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `b83a1736b527`.
- [Streaming](https://apple.github.io/python-apple-fm-sdk/streaming.html) - Streaming: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `4bcae429bf67`.
- [Guided Generation](https://apple.github.io/python-apple-fm-sdk/guided_generation.html) - Guided Generation: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `d96e64228417`.
- [Tools](https://apple.github.io/python-apple-fm-sdk/tools.html) - Tools: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `120541819b0c`.
- [Evaluation](https://apple.github.io/python-apple-fm-sdk/evaluation.html) - Evaluation: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `6d9bf67ab7ed`.
- [Systemmodel](https://apple.github.io/python-apple-fm-sdk/api/systemmodel.html) - Systemmodel: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `a26769a40670`.
- [Session](https://apple.github.io/python-apple-fm-sdk/api/session.html) - Session: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `fa2dfce7c78b`.
- [Attachment](https://apple.github.io/python-apple-fm-sdk/api/attachment.html) - Attachment: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `170f340641e8`.
- [Generation Options](https://apple.github.io/python-apple-fm-sdk/api/generation_options.html) - Generation Options: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `7c7d87c6e3cd`.
- [Generable](https://apple.github.io/python-apple-fm-sdk/api/generable.html) - Generable: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `fa49b155a811`.
- [Tools](https://apple.github.io/python-apple-fm-sdk/api/tools.html) - Tools: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `3490f37d93cc`.
- [Transcript](https://apple.github.io/python-apple-fm-sdk/api/transcript.html) - Transcript: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `4147b246fd5e`.
- [Errors](https://apple.github.io/python-apple-fm-sdk/api/errors.html) - Errors: sphinx-page metadata for Python Apple FM SDK; tags fm-cli, python-sdk. Availability: Availability absent in metadata. Hash: `17067b82e9f0`.

## WWDC Corpus Notes

- [Build AI-powered scripts with the fm CLI and Python SDK](https://github.com/apple/python-apple-fm-sdk) - Content-derived cues for Build AI-powered scripts with the fm CLI and Python SDK: eric gourlaouen; engineer foundation models framework; introduce new ways leverage; introduced foundation models framework; prompt on-device apple foundation. Use Build AI-powered scripts with the fm CLI and Python SDK to plan python, fm-cli work around eric gourlaouen, engineer foundation models framework. Source family: `wwdc`. Digest: `c0bea08321fd`. Example language: `swift+python`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
