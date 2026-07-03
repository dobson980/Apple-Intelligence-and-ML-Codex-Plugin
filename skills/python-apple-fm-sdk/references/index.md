# Python Apple FM SDK Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-github`: 2 assigned topics
- `python-apple-fm-sdk`: 15 assigned topics
- `wwdc`: 1 assigned topics

## Implementation Playbook

### Environment and fm CLI bootstrap flow

Keep setup local to the repository or scratch project. Start with `python -m venv .venv`, activate it, run `pip install apple-fm-sdk`, then verify `import apple_fm_sdk as fm` and model availability on the same Mac that will run scripts.

### apple_fm_sdk session construction pattern

Construct sessions with `fm.SystemLanguageModel().is_available()` and `fm.LanguageModelSession()` before calling `await session.respond(prompt)`. Keep prompt, options, and availability reason in the result metadata.

### Streaming event collection discipline

Treat `session.stream_response(prompt)` as a text-only async iterator whose yielded values are complete response snapshots. Replace or update the displayed draft from each snapshot instead of appending deltas, and mark the answer committed only after the iterator completes or a timeout/cancel path records failure.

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
4. Add streaming only after the non-streaming path works: iterate `session.stream_response(prompt)`, treat each yielded value as the latest complete text snapshot, enforce a timeout, then reconcile the final snapshot with the expected output.
5. Model guided generation with `@fm.generable`, `fm.guide(...)`, and `await session.respond(prompt, generating=Type)` or with an exported Swift JSON schema passed as `json_schema`.
6. Wrap tools as small Python callables with typed inputs, bounded side effects, structured errors, and audit records for each invocation.
7. Handle attachments with file existence checks, media type checks, size limits, redaction policy, and fallback prompts for missing files.
8. Add an evaluation workflow that loads JSON fixtures with `id`, `prompt`, optional `schema`, and `expected_contains`, then emits JSON results with success, result or error, and runtime metadata.
9. Compare Swift and Python behavior for prompts, schemas, tool names, attachments, error handling, and streaming completion semantics.

## Verification Matrix

- Run `pip install apple-fm-sdk`, then `python -c "import apple_fm_sdk as fm; print(fm.SystemLanguageModel().is_available())"` and capture command output plus platform prerequisites.
- Run a minimal async script that creates `fm.LanguageModelSession()` and calls `await session.respond(prompt)` against a stable fixture prompt.
- Compare `await session.respond(prompt)` with `async for snapshot in session.stream_response(prompt)` for the same fixture, including cancellation, timeout, snapshot replacement, and final-output reconciliation behavior.
- Validate guided-generation outputs from `@fm.generable` or `json_schema` against expected schema fields, missing-field cases, invalid values, and Swift parity fixtures.
- Exercise each tool wrapper with valid input, invalid input, raised exceptions, and denied side-effect scenarios.
- Run attachment fixtures for missing files, unsupported formats, oversized inputs, redacted public examples, and successful multimodal prompts.
- Run the evaluation workflow over JSON fixtures and confirm result artifacts include case id, prompt version, SDK version, success flag, result or error, metric values, and no private payloads.

## Anti-Patterns

- Installing the SDK globally and then treating local machine state as a reproducible project setup.
- Assuming Python scripts have the same entitlements, app lifecycle, or privacy prompts as an iOS or macOS app.
- Appending streamed snapshots as if they were deltas, or treating any streamed value as committed before completion and validation have both finished.
- Letting Python schemas diverge from Swift @Generable or generated-content contracts without a parity review.
- Passing raw local files as attachments without size checks, type checks, redaction, or public-safe fixture substitutes.
- Writing evaluation artifacts that contain full prompts, transcripts, tool payloads, secrets, or copied Apple source material.
- Hiding setup, model availability, parsing, and tool failures behind one generic exception that makes regressions hard to triage.

## Source Reading Checklist

- Python Apple FM SDK Getting Started and GitHub topics: verify install steps, supported platforms, fm CLI usage, and package naming.
- Basic Usage, Session API, and SystemModel topics: verify session creation, generation options, errors, and model selection.
- Streaming and Transcript API topics: verify text-only snapshot output, cancellation, replay, and transcript boundaries.
- Guided Generation and Generable topics: verify structured output definitions, schema limits, parsing behavior, and failure handling.
- Tools, Attachment, and Evaluation topics: verify tool signatures, file attachment handling, dataset execution, and result formats.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.

- [Python Apple FM SDK](https://apple.github.io/python-apple-fm-sdk/) - Python Apple FM SDK: Python Apple FM SDK source page covering Foundation Models SDK for Python Documentation #, Requirements #, Quick Start #, Documentation Contents # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `8687af631133c3404f9205316052fa6de3c040078735fc6021ffd513e09a704e`. Signatures: `pip install apple-fm-sdk`.
- [Python Apple FM SDK GitHub](https://github.com/apple/python-apple-fm-sdk) - Python Apple FM SDK GitHub: Curated root for the Python Apple FM SDK repository, covering package setup, CLI-oriented workflows, and evaluation hooks for Foundation Models experiments. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `e084ff70759a6d24cb6998c763b38c511edeae5fb54378c3bc923418ce3e46c9`.
- [Foundation Models Utilities](https://github.com/apple/foundation-models-utilities) - Foundation Models Utilities: Curated root for Foundation Models utility packages, covering schema helpers, adapter patterns, Swift package setup, and integration checks around generated content. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `github-repo-not-platform-reference`. Hash: `3b7ba7bbc7b110061cde9ff2cbed98b8f4399dc13e222895ce7e6a60183b9893`.
- [Getting Started](https://apple.github.io/python-apple-fm-sdk/getting_started.html) - Getting Started: Python Apple FM SDK source page covering Getting Started #, Prerequisites #, Installation #, Development Installation # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `9318219c34942ddbbaa0ebbdcddc51d140a71e43579413c5755f422c803ef3aa`. Signatures: `pip install apple-fm-sdk`.
- [Basic Usage](https://apple.github.io/python-apple-fm-sdk/basic_usage.html) - Basic Usage: Python Apple FM SDK source page covering Basic Usage #, Core Concepts #, Creating a Model #, Creating a Session # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `2c877bc2be99e8715b4e771253badf1a0953fe7650a3621b567b51c35a5e0400`.
- [Streaming](https://apple.github.io/python-apple-fm-sdk/streaming.html) - Streaming: Python Apple FM SDK source page covering Streaming Responses #, Why Use Streaming? #, Basic Streaming #, Streaming with Context # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `b858346fbfff34926a728f92f0cfe052125492a624131faf10d3500fc60c7ac2`.
- [Guided Generation](https://apple.github.io/python-apple-fm-sdk/guided_generation.html) - Guided Generation: Python Apple FM SDK source page covering Guided Generation #, Overview #, The @generable Decorator #, Available Constraints # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `632c0ff27bc3f2669932b8f28f6466894e12c3f6f5e425e08691c897ebf46155`.
- [Tools](https://apple.github.io/python-apple-fm-sdk/tools.html) - Tools: Python Apple FM SDK source page covering Tools and function calling #, Overview #, Creating a tool #, Using tools with sessions # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `28260e024706ed3dab1486ca9d9d77756b798d0fef2200e6fdd3ecfe0ef9ab1a`.
- [Evaluation](https://apple.github.io/python-apple-fm-sdk/evaluation.html) - Evaluation: Python Apple FM SDK source page covering Evaluation workflows #, Exporting transcripts from Swift apps #, Processing transcripts in Python #, Batch evaluation patterns # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `70bb18464daaf22bed2ff4c32b3844f704f3ac9b7409cc432394b6d97638973a`.
- [Systemmodel](https://apple.github.io/python-apple-fm-sdk/api/systemmodel.html) - Systemmodel: Python Apple FM SDK source page covering SystemLanguageModel #, SystemLanguageModelUseCase #, SystemLanguageModelGuardrails #, SystemLanguageModelUnavailableReason # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `45f2170f4909cd7d0d76815d284418773f0a037473810c666e2f0ca6e1210835`. Signatures: `__init__(use_case = SystemLanguageModelUseCase.GENERAL,guardrails = SystemLanguageModelGuardrails.DEFAULT); class SystemLanguageModel`.
- [Session](https://apple.github.io/python-apple-fm-sdk/api/session.html) - Session: Python Apple FM SDK source page covering LanguageModelSession #, LanguageModelSession, __init__, from_transcript workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `7525d9f2f89c697ae1bac7be7684e8fda61aef8713a46c3e11ee20b0345cf444`. Signatures: `__init__(instructions = None,model = None,tools = None); async respond(prompt:str | Attachment | list [ str | Attachment ],*,generating:Generable,options:GenerationOptions | None = None)→ Type [ Any ]`.
- [Attachment](https://apple.github.io/python-apple-fm-sdk/api/attachment.html) - Attachment: Python Apple FM SDK source page covering Attachment #, Attachment Class #, ImageAttachment Class #, PromptError Class # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `13f9dc0036a6ce3be26d1115601f1e53430a10794e9cbd484fb1c8dcd76d2b4f`. Signatures: `__init__(path,label = None); class Attachment`.
- [Generation Options](https://apple.github.io/python-apple-fm-sdk/api/generation_options.html) - Generation Options: Python Apple FM SDK source page covering Generation Options #, GenerationOptions #, SamplingMode #, GenerationOptions workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `fed90b1f00150c85310104824ca951c29d851881248d37f0b0096984c7cd6d24`. Signatures: `class GenerationOptions`.
- [Generable](https://apple.github.io/python-apple-fm-sdk/api/generable.html) - Generable: Python Apple FM SDK source page covering Generable #, @generable Decorator #, guide Function #, Generable Class # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `1615f4fec85f8485f82b0ae7067b5d7665a9c761f09566d26a46be2c027c91f7`. Signatures: `__init__(content_dict = None,id = None); __init__(type_class,description = None,properties = None,dynamic_nested_types = [])`.
- [Tools](https://apple.github.io/python-apple-fm-sdk/api/tools.html) - Tools: Python Apple FM SDK source page covering Tools #, Tool Class #, Tool, class Tool workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `79a28990657007515952c93ed0548da86d2903d6f56b69d11171c4728689f912`. Signatures: `class Tool`.
- [Transcript](https://apple.github.io/python-apple-fm-sdk/api/transcript.html) - Transcript: Python Apple FM SDK source page covering Transcript #, Transcript Class #, See Also #, Transcript workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `2db68acb648381b19e0ddbcbdaf8389815993a7f639f530c1306f6ab61b6ec26`. Signatures: `__init__(_ptr); async to_dict()`.
- [Errors](https://apple.github.io/python-apple-fm-sdk/api/errors.html) - Errors: Python Apple FM SDK source page covering Errors #, Base Exceptions #, Generation Errors #, Schema Errors # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `d375ea7096b6e4010ee77a86ed90dec28a078cbf194acc54adb457ddd21f0aa3`.
- [Build AI-powered scripts with the fm CLI and Python SDK](https://developer.apple.com/videos/play/wwdc2026/334/) - Build AI-powered scripts with the fm CLI and Python SDK: public-safe WWDC distillation uses fixture Python SDK or fm CLI session prompt with bounded fixture data, expected result script records streamed response or environment-unavailable fallback, and fallback assertion missing local model support exits with an explicit unavailable result. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `e58b7523b4dd1e2628d217dbf5159a8077c4986f2c45f60cabd89f59323c236f`.

## WWDC Corpus Notes

- [Build AI-powered scripts with the fm CLI and Python SDK](https://developer.apple.com/videos/play/wwdc2026/334/) - Build AI-powered scripts with the fm CLI and Python SDK: public-safe WWDC distillation uses fixture Python SDK or fm CLI session prompt with bounded fixture data, expected result script records streamed response or environment-unavailable fallback, and fallback assertion missing local model support exits with an explicit unavailable result. Source family: `wwdc`. Digest: `92a5dd481fcddac35b56b7d82c81cd0e99463868c9a15d027eefa288292f9570`. Example language: `swift+python`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
