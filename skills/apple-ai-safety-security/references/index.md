# Apple AI Safety Security Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 347 assigned topics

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

- [Build with the new Apple Foundation Model on Private Cloud Compute](https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute) - Content-derived cues for Build with the new Apple Foundation Model on Private Cloud Compute: show how access powerful; private cloud compute; last year; gave access powerful on-device; made on-device llm even. Use Build with the new Apple Foundation Model on Private... to plan safety, privacy work around show how access powerful, private cloud compute. Source family: `wwdc`. Digest: `a33c9ce9404e`. Example language: `swift`. Files indexed: 3.
- [Secure your app - mitigate risks to agentic features](https://developer.apple.com/security/) - Content-derived cues for Secure your app - mitigate risks to agentic features: struct orderteatool; let name orderteatool; let description; string orders particular quantity; struct postandfetchpublicfeedtool. Use Secure your app - mitigate risks to agentic features to plan safety, privacy work around struct orderteatool, let name orderteatool. Source family: `wwdc`. Digest: `848e61575f31`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
