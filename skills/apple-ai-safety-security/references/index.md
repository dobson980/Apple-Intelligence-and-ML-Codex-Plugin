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

- [Build with the new Apple Foundation Model on Private Cloud Compute](https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute) - Distilled local WWDC corpus note for Build with the new Apple Foundation Model on Private Cloud Compute; use it for safety, privacy implementation context without copying transcript prose. Source family: `wwdc`. Digest: `b36deae9273a`. Example language: `swift`. Files indexed: 3.
- [Secure your app - mitigate risks to agentic features](https://developer.apple.com/security/) - Distilled local WWDC corpus note for Secure your app - mitigate risks to agentic features; use it for safety, privacy implementation context without copying transcript prose. Source family: `wwdc`. Digest: `189ce61c2860`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
