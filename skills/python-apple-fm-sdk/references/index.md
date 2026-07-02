# Python Apple FM SDK Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-github`: 2 assigned topics
- `python-apple-fm-sdk`: 15 assigned topics

## Implementation Playbook

### Environment and fm CLI bootstrap flow

Keep setup local to the repository or scratch project. Pin or record package versions, verify the fm command on the same machine that will run scripts, and avoid global installs that make results hard to reproduce.

### apple_fm_sdk session construction pattern

Construct sessions with explicit model selection, prompt inputs, and generation options. Keep session setup near the script entry point so evaluations can report exactly which runtime configuration produced each result.

### Streaming event collection discipline

Treat streaming as a sequence of events, not as a final answer until completion is observed. Store partial text separately from committed output, and test cancellation, retry, and timeout paths.

### Guided generation parity with Swift

Name Python structured outputs and fields to match Swift expectations where practical. Keep schemas small, validate parsed objects after generation, and record schema-version changes in evaluation outputs.

### Tool wrappers with explicit contracts

Expose tools as narrow functions with typed parameters, predictable return objects, and bounded side effects. Validate inputs before touching files, network, user data, or external services.

### Attachment handling and redaction checks

Resolve attachment paths explicitly, reject oversized or unsupported files, and keep raw local files out of durable logs. Use synthetic or redacted fixtures for public examples and evaluation datasets.

### Evaluation workflow integration plan

Use Python for repeatable prompt and tool experiments: load fixtures, run sessions, compare outputs to expected values, aggregate metrics, and write compact JSON or CSV artifacts for review.

### Swift and Python parity checkpoints

Maintain a parity table for prompt versions, schema fields, tool names, attachment semantics, and expected failures. Run the same fixture set in both languages before changing production prompts.

### Errors and retry handling boundaries

Classify setup errors, model availability errors, generation failures, parsing failures, and tool exceptions separately. Retry only idempotent work, and preserve enough metadata to diagnose failures without storing private content.

## Workflow

1. Create a project-local virtual environment, install the SDK as documented, and record Python, package, OS, and fm CLI versions.
2. Smoke test the fm CLI before writing code, then decide which tasks belong in shell automation and which need apple_fm_sdk APIs.
3. Build a minimal Python session around one prompt fixture, explicit generation options, deterministic inputs, and clear error handling.
4. Add streaming only after the non-streaming path works, with an event collector, timeout, cancellation, and final-output reconciliation.
5. Model guided generation with Python types or schemas that match the Swift contract, including optional fields and validation errors.
6. Wrap tools as small Python callables with typed inputs, bounded side effects, structured errors, and audit records for each invocation.
7. Handle attachments with file existence checks, media type checks, size limits, redaction policy, and fallback prompts for missing files.
8. Add an evaluation workflow that loads fixtures, runs prompts or tools, records metrics, and emits machine-readable results.
9. Compare Swift and Python behavior for prompts, schemas, tool names, attachments, error handling, and streaming completion semantics.

## Verification Matrix

- Run documented fm CLI smoke commands and capture the installed command path, version output when available, and any platform prerequisites.
- Run a Python import check for apple_fm_sdk and execute one minimal non-streaming session against a stable fixture prompt.
- Compare streaming and non-streaming results for the same fixture, including cancellation, timeout, and final-output reconciliation behavior.
- Validate guided-generation outputs against expected schema fields, missing-field cases, invalid values, and Swift parity fixtures.
- Exercise each tool wrapper with valid input, invalid input, raised exceptions, and denied side-effect scenarios.
- Run attachment fixtures for missing files, unsupported formats, oversized inputs, redacted public examples, and successful multimodal prompts.
- Run the evaluation workflow and confirm result artifacts include prompt version, SDK version, metric values, failures, and no private payloads.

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

- [Python Apple FM SDK](https://apple.github.io/python-apple-fm-sdk/) - Python Apple FM SDK is tracked as a root source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `1ed3131575c3`.
- [Python Apple FM SDK GitHub](https://github.com/apple/python-apple-fm-sdk) - Python Apple FM SDK GitHub is tracked as a root source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and sample-repo, python, fm-sdk before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `db7780cfa25c`.
- [Foundation Models Utilities](https://github.com/apple/foundation-models-utilities) - Foundation Models Utilities is tracked as a root source for Foundation Models. Use the linked source to verify availability, API shape, and sample-repo, swiftpm, utilities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `7ddf62b5a6bf`.
- [Getting Started](https://apple.github.io/python-apple-fm-sdk/getting_started.html) - Getting Started is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `52ae214040fc`.
- [Basic Usage](https://apple.github.io/python-apple-fm-sdk/basic_usage.html) - Basic Usage is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `32a540886934`.
- [Streaming](https://apple.github.io/python-apple-fm-sdk/streaming.html) - Streaming is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `1d7cc29b5c4f`.
- [Guided Generation](https://apple.github.io/python-apple-fm-sdk/guided_generation.html) - Guided Generation is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `417334efaa48`.
- [Tools](https://apple.github.io/python-apple-fm-sdk/tools.html) - Tools is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e22ff6e270eb`.
- [Evaluation](https://apple.github.io/python-apple-fm-sdk/evaluation.html) - Evaluation is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `f0a86c790b3e`.
- [Systemmodel](https://apple.github.io/python-apple-fm-sdk/api/systemmodel.html) - Systemmodel is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e35bfc144a45`.
- [Session](https://apple.github.io/python-apple-fm-sdk/api/session.html) - Session is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `1e852e1d4a6c`.
- [Attachment](https://apple.github.io/python-apple-fm-sdk/api/attachment.html) - Attachment is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e713d5e04c8c`.
- [Generation Options](https://apple.github.io/python-apple-fm-sdk/api/generation_options.html) - Generation Options is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `dacbdb1a1815`.
- [Generable](https://apple.github.io/python-apple-fm-sdk/api/generable.html) - Generable is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `2f4605d52a3f`.
- [Tools](https://apple.github.io/python-apple-fm-sdk/api/tools.html) - Tools is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `821fe9f558dc`.
- [Transcript](https://apple.github.io/python-apple-fm-sdk/api/transcript.html) - Transcript is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `580ca910b291`.
- [Errors](https://apple.github.io/python-apple-fm-sdk/api/errors.html) - Errors is tracked as a sphinx-page source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `7797af68adf8`.

## WWDC Corpus Notes

- [Build AI-powered scripts with the fm CLI and Python SDK](https://github.com/apple/python-apple-fm-sdk) - Distilled local WWDC corpus note for Build AI-powered scripts with the fm CLI and Python SDK; use it for python, fm-cli implementation context without copying transcript prose. Source family: `wwdc`. Digest: `1e3734c5653f`. Example language: `swift+python`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
