# Foundation Models Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 347 assigned topics
- `apple-github`: 2 assigned topics
- `ml-explore-github`: 1 assigned topics
- `python-apple-fm-sdk`: 15 assigned topics
- `wwdc`: 7 assigned topics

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
- Showing 18 of 372 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Foundation Models](https://developer.apple.com/documentation/foundationmodels) - Foundation Models: Perform tasks with models that specialize in language understanding, structured output, and tool calling. Source sections include Essentials, Sessions and prompts, Prompt attachments. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `2e5ef7a9cc7f82cc473e8fa9f36613754179e33afb30498e5d1d3afe917439a0`.
- [LanguageModelSession.Profile](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/profile) - LanguageModelSession.Profile: A profile that contains dynamic instructions. Source sections include Creating a profile. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `96d8c396fb3da6445496b315f2c77c5cfb633d40678df1778e727feb8e116fbb`. Signatures: `struct Profile`.
- [LanguageModelExecutorGenerationChannel](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel) - LanguageModelExecutorGenerationChannel: A type you use to send model output deltas and updates to the framework. Source sections include Creating a channel instance, Sending an event, Accessing the event types. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `11d774a44572afb770bfc457e30775f0c1ac48161212c89ede617f4b4be38bd4`. Signatures: `struct LanguageModelExecutorGenerationChannel`.
- [ConvertibleToGeneratedContent](https://developer.apple.com/documentation/foundationmodels/convertibletogeneratedcontent) - ConvertibleToGeneratedContent: A type that can be converted to generated content. Source sections include Getting the generated content. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `bee6efd58d052b97b597e16058f910b762dfc8f2965df9513776d4c875e77841`. Signatures: `protocol ConvertibleToGeneratedContent`.
- [LanguageModelCapabilities](https://developer.apple.com/documentation/foundationmodels/languagemodelcapabilities) - LanguageModelCapabilities: A set of capabilities that a language model provides. Source sections include Creating an instance, Inspecting model capabilities. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `b1a02ec3ff9439eb7400fcb77767c40454bc166babdd0fc87c8b87de45b675d6`. Signatures: `struct LanguageModelCapabilities`.
- [Improving the safety of generative model output](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) - Improving the safety of generative model output: Create generative experiences that appropriately handle sensitive inputs and respect people. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `198aea71fd99d29436866bf6155f2b44726078e93abe207aafa557b2a972e9d8`.
- [LanguageModelSession](https://developer.apple.com/documentation/foundationmodels/languagemodelsession) - LanguageModelSession: An object that represents a session that interacts with a language model. Source sections include Creating a session, Creating a session with a dynamic profile, Preloading the model. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `e9d39bb7f99987d5ffe18da907ae7cdaf6312c49a7e26fdca86babc5cd0475ef`. Signatures: `class LanguageModelSession`.
- [DynamicInstructionsForEach](https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsforeach) - DynamicInstructionsForEach: source relationships list Creating an instance for Foundation Models implementation review. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `b596519934c7d770774b98b3db28edf328bd89a0801fbe7f6be1d658bf9c9910`. Signatures: `struct DynamicInstructionsForEach`.
- [Generating content and performing tasks with Foundation Models](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) - Generating content and performing tasks with Foundation Models: Enhance the experience in your app by prompting an on-device large language model. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `98d08d2912f37cd7cd1fef444363678db210a3f99142e701f4d79f9643ac9b56`.
- [Instructions](https://developer.apple.com/documentation/foundationmodels/instructions) - Instructions: Details you provide that define the model’s intended behavior on prompts. Source sections include Creating instructions. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `50ff2a8812d45ef9a25a5f970efe92b92c6ec5c6d71dbc99a44b0c07b09491d9`. Signatures: `struct Instructions`.
- [Origami: Crafting a dynamic tutorial for Apple Intelligence](https://developer.apple.com/documentation/foundationmodels/origami-crafting-a-dynamic-tutorial-for-apple-intelligence) - Origami: Crafting a dynamic tutorial for Apple Intelligence: Build interactive experiences with Foundation Models and Private Cloud Compute using multimodal prompts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, Xcode. Availability evidence: `beta-mentioned`. Hash: `b95ae0c83c4f39bdf9b6382557b9691b1d18b841db86cd390e3b85b5f6ad32c7`.
- [Generating Swift data structures with guided generation](https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation) - Generating Swift data structures with guided generation: Create robust apps by describing output you want programmatically. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `67fe91f29018cfe0180624c4f6122f1baee80ba9e5d3be630346892a63ef0a2b`.
- [Managing the context window](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window) - Managing the context window: Optimize your app’s token usage when prompting a model with the Foundation Models framework. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `bee46c99bf5879e399df35e30e850c2efe6077b348844fdda3d8d1ae737052ad`.
- [ImageAttachmentContent](https://developer.apple.com/documentation/foundationmodels/imageattachmentcontent) - ImageAttachmentContent: A type that holds image data. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `a89de8cb57d3304be81c2eb431b4e759123b1e1fefec14584fee770eebbce386`. Signatures: `struct ImageAttachmentContent`.
- [LanguageModelExecutor](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutor) - LanguageModelExecutor: A protocol that defines the interface for responding to session requests. Source sections include Creating an executor, Prewarming the model, Handling the response. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `c1538252ab0db91c8c327400a349774102c7c2109781f295221d2102709e93ee`. Signatures: `protocol LanguageModelExecutor`.
- [Categorizing and organizing data with content tags](https://developer.apple.com/documentation/foundationmodels/categorizing-and-organizing-data-with-content-tags) - Categorizing and organizing data with content tags: Identify topics, actions, objects, and emotions in input text with a content tagging model. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `4769f073d8fdc6bfdb0ebc2d70f5672bce0a7a680ba383e49e847a7e22d714bd`.
- [AttachmentContent](https://developer.apple.com/documentation/foundationmodels/attachmentcontent) - AttachmentContent: A type that you use as the content of an attachment. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `21aa78a23d18f4658f895591252b2f3ab9991534fca74f7dad1b5a4081eb1082`. Signatures: `protocol AttachmentContent`.
- [Optimizing key-value caching in language model sessions](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions) - Optimizing key-value caching in language model sessions: Prevent repeated token processing by preserving the cached state across turns. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `59061fc78a42e65382dcb5c4b0547da347e20d0764f284e066e485b931e12859`.

## WWDC Corpus Notes

- [Apple Intelligence Group Lab](https://developer.apple.com/videos/play/wwdc2026/8011/) - Apple Intelligence Group Lab: public-safe WWDC distillation uses fixture LanguageModelSession prompt with bounded app context, expected result model session returns structured or streamed output or unavailable fallback, and fallback assertion SystemLanguageModel availability is checked before session execution. Source family: `wwdc`. Digest: `a3928c0e537e09cd2c8375c3d0fd1c9dc6c14eca00ba75cc2eec4425be4752f5`. Example language: `none`. Files indexed: 1.
- [Bring an LLM provider to the Foundation Models framework](https://developer.apple.com/videos/play/wwdc2026/339/) - Bring an LLM provider to the Foundation Models framework: public-safe WWDC distillation uses fixture custom provider routing a Foundation Models prompt to a selected backend, expected result streamed model response or provider-unavailable fallback, and fallback assertion selected backend unavailability is reported before prompt execution. Source family: `wwdc`. Digest: `e585f59acd81d23bf98624105c84f7815a09580d3144ef5cef9e4f1a9f90f195`. Example language: `swift`. Files indexed: 3.
- [Build agentic app experiences with the Foundation Models framework](https://developer.apple.com/videos/play/wwdc2026/242/) - Build agentic app experiences with the Foundation Models framework: public-safe WWDC distillation uses fixture LanguageModelSession prompt with bounded app context, expected result model session returns structured or streamed output or unavailable fallback, and fallback assertion SystemLanguageModel availability is checked before session execution. Source family: `wwdc`. Digest: `811b46ccb8c6087855a3eb622ded2568f515d22786ff68fd12dbb192a787f364`. Example language: `swift`. Files indexed: 3.
- [Coding Intelligence, Machine Learning & AI Group Lab](https://developer.apple.com/videos/play/wwdc2026/8121/) - Coding Intelligence, Machine Learning & AI Group Lab: public-safe WWDC distillation uses fixture LanguageModelSession prompt with bounded app context, expected result model session returns structured or streamed output or unavailable fallback, and fallback assertion SystemLanguageModel availability is checked before session execution. Source family: `wwdc`. Digest: `083463308c413a4031f3eae01f378e1d1604b6bf87283f9aae4a40e83d321c12`. Example language: `none`. Files indexed: 1.
- [Create UI prototypes using agents in Xcode](https://developer.apple.com/videos/play/wwdc2026/227/) - Create UI prototypes using agents in Xcode: public-safe WWDC distillation uses fixture SwiftUI preview generated from a bounded app screen request, expected result preview renders with real content fixture or records missing-context fallback, and fallback assertion prototype request records missing context instead of fabricating UI data. Source family: `wwdc`. Digest: `ef8c71a79a89baacd35c5f45500197abb81799e76aacf384a6e8c03fd12bb3c3`. Example language: `none`. Files indexed: 1.
- [Machine Learning & AI Group Lab](https://developer.apple.com/videos/play/wwdc2026/8016/) - Machine Learning & AI Group Lab: public-safe WWDC distillation uses fixture LanguageModelSession prompt with bounded app context, expected result model session returns structured or streamed output or unavailable fallback, and fallback assertion SystemLanguageModel availability is checked before session execution. Source family: `wwdc`. Digest: `bde2e0b7bfb58308e9fe1249f903c2f19bf86048c5e29fab6c0d06eda021e0c2`. Example language: `none`. Files indexed: 1.
- [What’s new in the Foundation Models framework](https://developer.apple.com/videos/play/wwdc2026/241/) - What’s new in the Foundation Models framework: public-safe WWDC distillation uses fixture LanguageModelSession prompt with bounded app context, expected result model session returns structured or streamed output or unavailable fallback, and fallback assertion SystemLanguageModel availability is checked before session execution. Source family: `wwdc`. Digest: `716338ac8861b230383e914eeaf36c45ed376b523e48b5cfb458cd65bab4348f`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
