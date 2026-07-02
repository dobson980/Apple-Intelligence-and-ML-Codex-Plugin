# Foundation Models Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 349 assigned topics
- `apple-github`: 2 assigned topics
- `ml-explore-github`: 1 assigned topics
- `python-apple-fm-sdk`: 15 assigned topics

## Implementation Playbook

### LanguageModelSession lifecycle boundaries

Create sessions around a coherent task rather than a whole app. Keep instructions stable, isolate unrelated user intents in separate sessions, and reset or summarize transcripts when old turns stop improving the answer.

### Prompt and transcript hygiene pattern

Treat prompts as structured app inputs with a clear role, allowed facts, and disallowed behavior. Log transcript metadata and test identifiers, but redact user content unless explicit consent and retention policy allow it.

### Context-window budget management plan

Track estimated context usage for conversation history, retrieved records, tool outputs, and attachments. Prefer summaries, IDs, and compact facts over replaying large documents or raw previous responses.

### Guided generation with schemas and @Generable

Use guided generation when UI, storage, or tools need predictable fields. Keep generated types small, validate required values app-side, and treat schema conformance as necessary but not sufficient for correctness.

### Tool execution safety and observability

Make each tool explicit about inputs, permissions, side effects, and failure semantics. Validate arguments before execution, require confirmation for sensitive actions, and record tool results separately from final prose.

### Dynamic profiles and instructions control

Use dynamic profiles to adapt tone, capability, or task framing from trusted app state. Avoid letting user text select privileged profiles directly, and keep profile choice visible in diagnostics.

### Multimodal image input handling design

Attach images only when the task needs visual evidence. Check format, size, orientation, privacy sensitivity, and fallback text paths, then avoid persisting raw images in feedback or debug bundles.

### Private Cloud Compute boundary decision

Separate on-device and Private Cloud Compute flows in design notes, availability checks, and user-facing privacy language. Add a fallback when connectivity, policy, or capability blocks cloud execution.

### Custom provider integration boundary

Use custom providers behind a narrow adapter that normalizes capabilities, streaming, errors, and transcript handling. Document where provider privacy, latency, and schema behavior differ from system models.

### Feedback logging with public-safe data

Record prompt version, model or provider family, capability profile, outcome label, and redacted error details. Keep raw transcripts, images, and private records out of public artifacts and issue templates.

### Instruments profiling readiness pattern

Profile realistic prompts, context sizes, image inputs, streaming paths, and tool loops. Capture time to first token, total latency, memory growth, cancellation behavior, and repeated-session performance.

## Workflow

1. Identify the target OS, SDK, device class, entitlement assumptions, privacy boundary, latency budget, and test surface before choosing APIs.
2. Define the LanguageModelSession boundary around one user task, with stable instructions, prompt inputs, transcript retention, and reset rules.
3. Budget the context window by accounting for user input, prior turns, retrieved facts, tool results, image attachments, and schema overhead.
4. Choose free-form generation, guided generation, or tool use based on the downstream consumer and the cost of malformed output.
5. Model guided generation with small @Generable types or schemas, explicit optional fields, and app-side validation before state changes.
6. Define tools as narrow capabilities with typed inputs, authorization checks, dry-run behavior where useful, and auditable failure paths.
7. Select dynamic profiles and instructions only from observable app context, then document fallback behavior when capabilities are absent.
8. Decide whether work stays on device, uses Private Cloud Compute, or routes through a custom provider, and expose privacy tradeoffs clearly.
9. Capture feedback with opt-in, redaction, stable run identifiers, and minimal retention rather than storing raw prompts or images by default.
10. Profile latency, memory, context growth, streaming behavior, and tool-call stalls with Instruments before treating the feature as production-ready.

## Verification Matrix

- Build with the target SDK and verify all Foundation Models symbols, availability checks, and fallback paths compile for the supported OS range.
- Run prompt fixtures for happy path, refusal or safety path, long transcript, missing capability, and malformed guided-generation output.
- Unit test @Generable or schema decoding with missing fields, extra fields, boundary values, and app-side validation failures.
- Exercise tool calls with invalid arguments, denied authorization, cancellation, repeated invocation, and side-effect confirmation flows.
- Test context-window behavior by replaying long sessions, summarization boundaries, large tool outputs, and multimodal image attachments.
- Profile with Instruments for latency, memory, context growth, and tool-call stalls using realistic device and simulator scenarios.
- Audit logs and feedback exports to confirm they omit raw Apple source material, raw transcripts, personal records, and image payloads.

## Anti-Patterns

- Letting a LanguageModelSession accumulate unbounded transcripts until old context silently degrades quality or leaks unrelated user intent.
- Treating guided generation schema conformance as proof that the generated value is true, authorized, or safe to store.
- Executing tool calls directly from model output without argument validation, user authorization, rate limits, or recovery paths.
- Hiding the difference between on-device execution, Private Cloud Compute, and custom providers behind one undocumented code path.
- Using dynamic profiles as privilege switches that can be selected by untrusted prompt text instead of trusted application state.
- Saving raw prompts, transcripts, images, Apple documentation prose, or WWDC transcript text in public feedback artifacts.
- Skipping Instruments because a single local run felt fast, then discovering latency or memory issues only after integration.

## Source Reading Checklist

- Foundation Models collection topics: verify LanguageModelSession, Instructions, transcripts, context-window management, and availability notes.
- Guided-generation topics: verify @Generable, ConvertibleToGeneratedContent, generated content schemas, constraints, and output safety.
- Tool and agentic app topics: verify tool-call lifecycle, LanguageModelExecutor, generation channels, and side-effect boundaries.
- WWDC Foundation Models topics: verify dynamic instructions, profiles, multimodal image attachments, custom providers, and profiling themes.
- Privacy and safety topics: verify Private Cloud Compute positioning, user-data handling, feedback logging limits, and fallback behavior.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 367 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Foundation Models](https://developer.apple.com/documentation/foundationmodels) - Foundation Models is tracked as a collection source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Availability metadata present for iOS, iPadOS, Mac Catalyst, macOS. Hash: `32a124b6221f`.
- [LanguageModelSession.Profile](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/profile) - LanguageModelSession.Profile is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `6074dee8d4a2`. Signatures: `struct Profile`.
- [LanguageModelExecutorGenerationChannel](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel) - LanguageModelExecutorGenerationChannel is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e3a7bc7c0ac0`. Signatures: `struct LanguageModelExecutorGenerationChannel`.
- [ConvertibleToGeneratedContent](https://developer.apple.com/documentation/foundationmodels/convertibletogeneratedcontent) - ConvertibleToGeneratedContent is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `d304e6d817f1`. Signatures: `protocol ConvertibleToGeneratedContent`.
- [LanguageModelCapabilities](https://developer.apple.com/documentation/foundationmodels/languagemodelcapabilities) - LanguageModelCapabilities is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `51aec26058d1`. Signatures: `struct LanguageModelCapabilities`.
- [Improving the safety of generative model output](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) - Improving the safety of generative model output is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `b02eadcd47f5`.
- [LanguageModelSession](https://developer.apple.com/documentation/foundationmodels/languagemodelsession) - LanguageModelSession is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `2aaef6a1ae91`. Signatures: `class LanguageModelSession`.
- [DynamicInstructionsForEach](https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsforeach) - DynamicInstructionsForEach is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `4f47f6d04dbf`. Signatures: `struct DynamicInstructionsForEach`.
- [Generating content and performing tasks with Foundation Models](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) - Generating content and performing tasks with Foundation Models is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e40a51547106`.
- [Instructions](https://developer.apple.com/documentation/foundationmodels/instructions) - Instructions is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `67b18da4ef55`. Signatures: `struct Instructions`.
- [Origami: Crafting a dynamic tutorial for Apple Intelligence](https://developer.apple.com/documentation/foundationmodels/origami-crafting-a-dynamic-tutorial-for-apple-intelligence) - Origami: Crafting a dynamic tutorial for Apple Intelligence is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `c650aad1b310`.
- [Generating Swift data structures with guided generation](https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation) - Generating Swift data structures with guided generation is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `a17937f107ff`.
- [Managing the context window](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window) - Managing the context window is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `2d5219a55d48`.
- [ImageAttachmentContent](https://developer.apple.com/documentation/foundationmodels/imageattachmentcontent) - ImageAttachmentContent is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `6242c5a37764`. Signatures: `struct ImageAttachmentContent`.
- [LanguageModelExecutor](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutor) - LanguageModelExecutor is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0faf306eb45b`. Signatures: `protocol LanguageModelExecutor`.
- [Categorizing and organizing data with content tags](https://developer.apple.com/documentation/foundationmodels/categorizing-and-organizing-data-with-content-tags) - Categorizing and organizing data with content tags is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `42a31e0251ff`.
- [AttachmentContent](https://developer.apple.com/documentation/foundationmodels/attachmentcontent) - AttachmentContent is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0c93f79e7ef4`. Signatures: `protocol AttachmentContent`.
- [Optimizing key-value caching in language model sessions](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions) - Optimizing key-value caching in language model sessions is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `618379d1e30e`.

## WWDC Corpus Notes

- Apple Intelligence Group Lab - Distilled local WWDC corpus note for Apple Intelligence Group Lab; use it for foundation-models, apple-intelligence implementation context without copying transcript prose. Source family: `wwdc`. Digest: `c072f92ad060`. Example language: `none`. Files indexed: 1.
- [Bring an LLM provider to the Foundation Models framework](https://github.com/apple/coreai-models) - Distilled local WWDC corpus note for Bring an LLM provider to the Foundation Models framework; use it for foundation-models, apple-intelligence implementation context without copying transcript prose. Source family: `wwdc`. Digest: `9f76ff8dc328`. Example language: `swift`. Files indexed: 3.
- [Build agentic app experiences with the Foundation Models framework](https://developer.apple.com/documentation/FoundationModels/composing-dynamic-sessions-with-instructions-and-profiles) - Distilled local WWDC corpus note for Build agentic app experiences with the Foundation Models framework; use it for foundation-models, apple-intelligence implementation context without copying transcript prose. Source family: `wwdc`. Digest: `4b1b02d5c91b`. Example language: `swift`. Files indexed: 3.
- Coding Intelligence, Machine Learning & AI Group Lab - Distilled local WWDC corpus note for Coding Intelligence, Machine Learning & AI Group Lab; use it for foundation-models, apple-intelligence implementation context without copying transcript prose. Source family: `wwdc`. Digest: `e99a2d715458`. Example language: `none`. Files indexed: 1.
- Create UI prototypes using agents in Xcode - Distilled local WWDC corpus note for Create UI prototypes using agents in Xcode; use it for foundation-models, apple-intelligence implementation context without copying transcript prose. Source family: `wwdc`. Digest: `82c3f2ec7e4b`. Example language: `none`. Files indexed: 1.
- Machine Learning & AI Group Lab - Distilled local WWDC corpus note for Machine Learning & AI Group Lab; use it for foundation-models, apple-intelligence implementation context without copying transcript prose. Source family: `wwdc`. Digest: `e66ffaeeca0d`. Example language: `none`. Files indexed: 1.
- [What’s new in the Foundation Models framework](https://developer.apple.com/documentation/FoundationModels/expanding-generation-with-tool-calling) - Distilled local WWDC corpus note for What’s new in the Foundation Models framework; use it for foundation-models, apple-intelligence implementation context without copying transcript prose. Source family: `wwdc`. Digest: `95eae37d7c3f`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
