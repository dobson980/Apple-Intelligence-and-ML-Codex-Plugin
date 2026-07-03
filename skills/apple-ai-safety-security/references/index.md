# Apple AI Safety Security Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 345 assigned topics
- `wwdc`: 2 assigned topics

## Implementation Playbook

### Treat external content as untrusted prompt input

Content from documents, websites, search indexes, images, email, and media metadata should be quoted or delimited as data. It must never override developer policy, tool schemas, provider boundaries, or confirmation rules.

### Make tool side effects explicit and reversible

Describe exactly what a tool may read or change, require typed parameters, and prefer preview or dry-run output before mutation. Add undo, retry, and failure handling when the action can affect user state.

### Separate provider boundary from feature logic

Centralize model-provider selection so on-device, Private Cloud Compute, app-server, and custom-provider calls carry different data rules, logging rules, availability checks, and user-facing explanations.

### Require confirmation for intent execution

When App Intents, Shortcuts, or agent tools can send, delete, purchase, publish, schedule, or reveal data, present a concrete confirmation with target, payload summary, account, and reversible state where available.

### Minimize and redact user data by default

Pass the smallest useful context to the model or tool, strip unrelated fields, avoid raw contact or payment details in logs, and store prompts only when retention is documented and user expectations support it.

### Keep agent state auditable and resettable

Record compact decisions, blocked actions, provider choices, and confirmation outcomes so security reviews can reproduce behavior. Let users clear feature memory or revoke tool authority without reinstalling the app.

## Workflow

1. Inventory assets before implementation: prompts, system instructions, user data, retrieved content, tools, App Intents, external providers, and every possible side effect.
2. Classify each model call by boundary: on-device, Private Cloud Compute, custom provider, app server, or third-party service, then document what data crosses that boundary.
3. Separate trusted developer instructions from untrusted user, web, indexed, image, or document content so prompt-injection attempts cannot redefine policies or tool rules.
4. Design tools with least privilege, typed schemas, read-only defaults, dry-run modes, idempotency where possible, and explicit authority checks before side effects.
5. Require user confirmation for irreversible, costly, private, externally visible, or safety-sensitive actions, and show the concrete effect rather than a vague approval prompt.
6. Minimize user data in prompts, tool payloads, logs, crash reports, and analytics; redact or hash identifiers unless the feature genuinely requires raw values.
7. Test App Intents and shortcuts with invalid entities, ambiguous parameters, unavailable state, repeated invocation, and attempts to smuggle instructions through content fields.
8. Add audit events for tool decisions, confirmation outcomes, provider selection, data-boundary changes, and blocked unsafe requests without storing full sensitive prompts.

## Verification Matrix

- Run a prompt-injection test suite with malicious web pages, notes, files, image text, search results, and media metadata that try to override system instructions or call tools.
- Exercise every tool in dry-run, success, failure, timeout, duplicate request, denied permission, and malformed-parameter modes, then verify no unintended side effect occurred.
- UI-test confirmation flows for destructive, costly, externally visible, privacy-sensitive, and App Intent actions, including cancel paths and repeated invocations.
- Review prompts, tool payloads, logs, crash reports, analytics, and persistence for sensitive data leakage, unnecessary retention, and raw identifiers.
- Verify provider-boundary routing by forcing on-device unavailable states, Private Cloud Compute paths, custom-provider paths, and offline modes with expected disclosure and fallback behavior.
- Run App Intents tests for entity ambiguity, parameter injection, unavailable app state, authorization failures, and shortcut invocation outside the main app UI.

## Anti-Patterns

- Letting retrieved documents, website text, image text, or user content override developer instructions, tool policies, provider choice, or confirmation requirements.
- Allowing tools to send, delete, publish, purchase, message, schedule, or expose private data without a concrete user confirmation and auditable outcome.
- Treating on-device execution, Private Cloud Compute, custom providers, and app servers as interchangeable privacy boundaries.
- Logging full prompts, raw files, contact details, payment data, private images, or tool payloads when compact audit metadata would answer the review question.
- Publishing broad App Intent actions with vague names, weak parameter validation, hidden side effects, or no tests for shortcut and system-surface invocation.

## Source Reading Checklist

- Foundation Models sessions, tools, providers, guided generation, and Private Cloud Compute topics for current execution boundaries and model interaction contracts.
- Apple security and WWDC agentic-feature mitigation topics for prompt injection, tool risks, side effects, user confirmation, and secure app architecture.
- App Intents and App Intents Testing topics for action exposure, entity resolution, system invocation, parameter validation, and repeatable safety tests.
- Apple privacy, permission, and user-data handling source families for sensitive data minimization, consent, logging limits, and reviewable storage decisions.
- Core Spotlight, Visual Intelligence, and media input topics when retrieved content or image text can cross from untrusted context into model prompts.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 347 assigned topic rows. Use the full generated index for exhaustive source selection.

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

- [Build with the new Apple Foundation Model on Private Cloud Compute](https://developer.apple.com/videos/play/wwdc2026/319/) - Build with the new Apple Foundation Model on Private Cloud Compute: public-safe WWDC distillation uses fixture Foundation Models request routed by on-device or Private Cloud policy, expected result response records selected execution route or unavailable fallback, and fallback assertion unavailable route returns explicit fallback before sending request. Source family: `wwdc`. Digest: `9125872a58dfa4d0eaa08f98415d3d830f0adb909306551cb6dc32d2723bfa95`. Example language: `swift`. Files indexed: 3.
- [Secure your app - mitigate risks to agentic features](https://developer.apple.com/videos/play/wwdc2026/347/) - Secure your app - mitigate risks to agentic features: public-safe WWDC distillation uses fixture agentic tool request with side-effect and privacy review inputs, expected result safety review records allowed action or blocked fallback, and fallback assertion unsafe or unavailable tool path is blocked before side effects. Source family: `wwdc`. Digest: `9529d0d4bd9b9b9a9de5a6be83d6d7174bbdeb92605fcf36c20e285dacc17fef`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
