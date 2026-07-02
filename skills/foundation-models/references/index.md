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

- [Foundation Models](https://developer.apple.com/documentation/foundationmodels) - Foundation Models: collection metadata for Foundation Models; tags sessions, guided-generation. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Hash: `3776f92e44da`.
- [LanguageModelSession.Profile](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/profile) - LanguageModelSession.Profile: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `c6f48835ed35`. Signatures: `struct Profile`.
- [LanguageModelExecutorGenerationChannel](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel) - LanguageModelExecutorGenerationChannel: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `f5140f3ed4e6`. Signatures: `struct LanguageModelExecutorGenerationChannel`.
- [ConvertibleToGeneratedContent](https://developer.apple.com/documentation/foundationmodels/convertibletogeneratedcontent) - ConvertibleToGeneratedContent: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `fce5a82a9cbd`. Signatures: `protocol ConvertibleToGeneratedContent`.
- [LanguageModelCapabilities](https://developer.apple.com/documentation/foundationmodels/languagemodelcapabilities) - LanguageModelCapabilities: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `32eb884b21cc`. Signatures: `struct LanguageModelCapabilities`.
- [Improving the safety of generative model output](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) - Improving the safety of generative model output: article metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `f672c7a24305`.
- [LanguageModelSession](https://developer.apple.com/documentation/foundationmodels/languagemodelsession) - LanguageModelSession: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `56731b3df42e`. Signatures: `class LanguageModelSession`.
- [DynamicInstructionsForEach](https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsforeach) - DynamicInstructionsForEach: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `06a6dfbeb997`. Signatures: `struct DynamicInstructionsForEach`.
- [Generating content and performing tasks with Foundation Models](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) - Generating content and performing tasks with Foundati...: article metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `aeae9d895002`.
- [Instructions](https://developer.apple.com/documentation/foundationmodels/instructions) - Instructions: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `a959dfab4cb3`. Signatures: `struct Instructions`.
- [Origami: Crafting a dynamic tutorial for Apple Intelligence](https://developer.apple.com/documentation/foundationmodels/origami-crafting-a-dynamic-tutorial-for-apple-intelligence) - Origami: Crafting a dynamic tutorial for Apple Intell...: article metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `468b849b7b86`.
- [Generating Swift data structures with guided generation](https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation) - Generating Swift data structures with guided generation: article metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `edf4c026f79b`.
- [Managing the context window](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window) - Managing the context window: article metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `9e511b9c25e3`.
- [ImageAttachmentContent](https://developer.apple.com/documentation/foundationmodels/imageattachmentcontent) - ImageAttachmentContent: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `7a47335818e6`. Signatures: `struct ImageAttachmentContent`.
- [LanguageModelExecutor](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutor) - LanguageModelExecutor: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `fa2950672fa3`. Signatures: `protocol LanguageModelExecutor`.
- [Categorizing and organizing data with content tags](https://developer.apple.com/documentation/foundationmodels/categorizing-and-organizing-data-with-content-tags) - Categorizing and organizing data with content tags: article metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `c2dd9520fece`.
- [AttachmentContent](https://developer.apple.com/documentation/foundationmodels/attachmentcontent) - AttachmentContent: symbol metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `14a6c4e30a5c`. Signatures: `protocol AttachmentContent`.
- [Optimizing key-value caching in language model sessions](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions) - Optimizing key-value caching in language model sessions: article metadata for Foundation Models; tags sessions, guided-generation. Availability: Availability absent in metadata. Hash: `defd5c50a3dd`.

## WWDC Corpus Notes

- Apple Intelligence Group Lab - Content-derived cues for Apple Intelligence Group Lab: good morning; welcome apple intelligence group; glad here; name ernie sabella; machine learning evangelist here. Use Apple Intelligence Group Lab to plan foundation-models, apple-intelligence work around good morning, welcome apple intelligence group. Source family: `wwdc`. Digest: `87f8319aa7f3`. Example language: `none`. Files indexed: 1.
- [Bring an LLM provider to the Foundation Models framework](https://github.com/apple/coreai-models) - Content-derived cues for Bring an LLM provider to the Foundation Models framework: christopher webb; engineer machine learning research; excited talk new way; previously introduced foundation models; opening framework work nearly. Use Bring an LLM provider to the Foundation Models framework to plan foundation-models, apple-intelligence work around christopher webb, engineer machine learning research. Source family: `wwdc`. Digest: `2000ddec759e`. Example language: `swift`. Files indexed: 3.
- [Build agentic app experiences with the Foundation Models framework](https://developer.apple.com/documentation/FoundationModels/composing-dynamic-sessions-with-instructions-and-profiles) - Content-derived cues for Build agentic app experiences with the Foundation Models framework: hello everyone thank joining; going dig new set; dynamic profiles before dive; want lay groundwork identifying; philosophy behind design. Use Build agentic app experiences with the Foundation Mod... to plan foundation-models, apple-intelligence work around hello everyone thank joining, going dig new set. Source family: `wwdc`. Digest: `092edb31c0e3`. Example language: `swift`. Files indexed: 3.
- Coding Intelligence, Machine Learning & AI Group Lab - Content-derived cues for Coding Intelligence, Machine Learning & AI Group Lab: hey everyone; welcome coding intelligence machine; part evangelism team here; joined today fantastic panel; start off quick round. Use Coding Intelligence, Machine Learning & AI Group Lab to plan foundation-models, apple-intelligence work around hey everyone, welcome coding intelligence machine. Source family: `wwdc`. Digest: `4073da04fa17`. Example language: `none`. Files indexed: 1.
- Create UI prototypes using agents in Xcode - Content-derived cues for Create UI prototypes using agents in Xcode: prototyper apple design team; many interactions delightful moments; trial error; careful tuning; never been easier produce. Use Create UI prototypes using agents in Xcode to plan foundation-models, apple-intelligence work around prototyper apple design team, many interactions delightful moments. Source family: `wwdc`. Digest: `c1a48550781a`. Example language: `none`. Files indexed: 1.
- Machine Learning & AI Group Lab - Content-derived cues for Machine Learning & AI Group Lab: hey everybody; welcome machine learning group; part evangelism team here; today joined fantastic panel; has been amazing wwdc. Use Machine Learning & AI Group Lab to plan foundation-models, apple-intelligence work around hey everybody, welcome machine learning group. Source family: `wwdc`. Digest: `52678a16f87b`. Example language: `none`. Files indexed: 1.
- [What’s new in the Foundation Models framework](https://developer.apple.com/documentation/FoundationModels/expanding-generation-with-tool-calling) - Content-derived cues for What’s new in the Foundation Models framework: context size token counting; let model systemlanguagemodel; let count try await; what japanese characters origami; insert attachable image types. Use What’s new in the Foundation Models framework to plan foundation-models, apple-intelligence work around context size token counting, let model systemlanguagemodel. Source family: `wwdc`. Digest: `7fa81f77eab4`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
