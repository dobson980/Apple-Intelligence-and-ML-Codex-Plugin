# App Intents + Apple Intelligence Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 346 assigned topics

## Implementation Playbook

### Model the app noun before the intent

Start with stable AppEntity identifiers, display names, searchable properties, and query behavior. The intent should compose those nouns into a task instead of smuggling opaque app state through string parameters.

### Choose schemas before custom surfaces

When a system App Schema covers the user task, map the app model into that schema and keep custom intents for domain-specific gaps. This improves Siri and Apple Intelligence interpretation while reducing phrase work.

### Treat discovery metadata as product UI

Shortcut phrases, donations, suggested actions, and Spotlight exposure should match user vocabulary and permission state. Review them with the same care as visible app copy because they become system entry points.

### Gate exposure with semantic availability

Separate compile-time availability, runtime capability checks, and semantic availability. Hide or degrade intents when a surface cannot perform the task, rather than exposing actions that fail after invocation.

### Move long work behind durable handoffs

Interactive intents should resolve quickly, confirm side effects, and hand off long-running work to app, extension, or background infrastructure that can report state, retry safely, and recover after interruption.

### Keep GPU work outside intent resolution

Avoid starting expensive GPU, model, or media jobs during parameter resolution. Precompute searchable metadata where possible, schedule background work when required, and surface progress instead of blocking Siri.

### Share identifiers across system surfaces

Use consistent entity identifiers for App Intents, Spotlight items, donations, and app navigation. Shared identifiers make regression tests easier and prevent Siri, Shortcuts, and Spotlight from drifting apart.

## Workflow

1. Identify the requested system surfaces, target platforms, OS range, privacy boundary, and whether each intent is meant for Siri, Shortcuts, Spotlight, Controls, or an app-only path.
2. Inventory the user-visible app nouns, identifiers, relationships, actions, side effects, and display needs before choosing AppEntity, EntityQuery, AppEnum, or AppIntent shapes.
3. Prefer an App Schema when the user task maps to a system domain; use a custom intent only when the app model or action does not fit the schema contract.
4. Define entity lookup, disambiguation, result summaries, and confirmation flows so Siri and Shortcuts can explain what will happen before side effects run.
5. Plan donations, phrases, shortcut metadata, Spotlight indexing, and discovery hooks as a release surface, then gate them by semantic availability and OS availability.
6. Keep long-running work resumable and cancellable; move heavy GPU, model, sync, or media processing to background-capable services and return progress or launch handoff intents.
7. Review privacy, authorization, and data minimization for every donated action, searchable entity, and system-visible result before widening discovery.
8. Add AppIntentsTesting coverage for intent definitions, entity resolution, result contracts, and regression paths before validating the flow manually in Siri, Shortcuts, and Spotlight.

## Verification Matrix

- Run the app and intent extension builds for every supported platform and confirm availability annotations compile under the minimum OS versions.
- Use AppIntentsTesting to validate IntentDefinitions, entity query resolution, disambiguation cases, resolved results, and side-effect confirmation behavior.
- Exercise representative Siri phrases, Shortcuts actions, donated suggestions, and Spotlight entity results on devices or simulators with clean and upgraded app data.
- Profile intent launch, parameter resolution, and result rendering; separately profile any background, GPU, model, sync, or media job triggered by the intent.
- Verify privacy prompts, authorization failures, deleted entities, stale donations, and no-network states produce clear fallbacks without exposing private data.

## Anti-Patterns

- Publishing every internal command as a custom AppIntent instead of designing user-facing actions and App Entities around real tasks.
- Copying Apple sample code or WWDC transcript prose into the repo rather than linking source topics and writing original implementation guidance.
- Running heavy GPU, model, media, or sync work during Siri parameter resolution and making the user wait for an interactive intent to finish.
- Treating donations and discovery as one-time setup, then forgetting to update or delete donated actions when user data, permissions, or app state changes.
- Exposing unavailable or partially configured actions in Siri, Shortcuts, or Spotlight without semantic availability gates and clear fallback behavior.
- Returning opaque identifiers or developer-centric errors that Siri and Shortcuts cannot use to explain results, conflicts, or next steps to the user.

## Source Reading Checklist

- Apple DocC App Intents collection, App Intents updates, getting started, common data types, and deprecated symbols topics.
- App Entities, entity query, App enums, App Shortcuts, App extension, and hardware interaction topics in the App Intents family.
- Apple Intelligence and Siri AI, App Schemas integration, Siri availability, Shortcuts discovery, and Spotlight integration topics.
- Donating app data and actions to the system, donations and discovery, and making app entities available in Spotlight topics.
- WWDC corpus notes for Build intelligent Siri experiences with App Schemas, Code Along - Make your app available to Siri, Discover new capabilities in the App Intents framework, and What's new in Shortcuts.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 346 assigned topic rows. Use the full generated index for exhaustive source selection.

- [App Intents](https://developer.apple.com/documentation/appintents) - App Intents: collection metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Hash: `a26504592acc`.
- [Getting started with the App Intents framework](https://developer.apple.com/documentation/appintents/getting-started-with-the-app-intents-framework) - Getting started with the App Intents framework: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `7da0316af735`.
- [App enums](https://developer.apple.com/documentation/appintents/app-enums) - App enums: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `1ef30956ae29`.
- [Common data types](https://developer.apple.com/documentation/appintents/common-data-types) - Common data types: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `9a5887cb2668`.
- [Focus](https://developer.apple.com/documentation/appintents/focus) - Focus: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `2a9c9e7b9131`.
- [Deprecated symbols](https://developer.apple.com/documentation/appintents/deprecated-symbols) - Deprecated symbols: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `035d619c8fc9`.
- [Hardware interactions](https://developer.apple.com/documentation/appintents/hardware-interactions) - Hardware interactions: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `d716bc2c5585`.
- [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts) - App Shortcuts: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `9fb553298acc`.
- [App extension](https://developer.apple.com/documentation/appintents/app-extension) - App extension: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `6966308b032e`.
- [Apple Intelligence and Siri AI](https://developer.apple.com/documentation/appintents/apple-intelligence-and-siri-ai) - Apple Intelligence and Siri AI: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `efc3581bdc7a`.
- [AppIntentError](https://developer.apple.com/documentation/appintents/appintenterror) - AppIntentError: symbol metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `f599d08ba1c8`. Signatures: `struct AppIntentError`.
- [Spotlight integration](https://developer.apple.com/documentation/appintents/spotlight) - Spotlight integration: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `b1e2e2abae3a`.
- [Widgets, Live Activities, and Controls](https://developer.apple.com/documentation/appintents/widgets-live-activities-and-controls) - Widgets, Live Activities, and Controls: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `b96a25805310`.
- [App schema domains](https://developer.apple.com/documentation/appintents/app-schema-domains) - App schema domains: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `5d1c553e7be1`.
- [App intents](https://developer.apple.com/documentation/appintents/app-intents) - App intents: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `78da491dae4c`.
- [App entities](https://developer.apple.com/documentation/appintents/app-entities) - App entities: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `6424b74f7bc6`.
- [Donations and discovery](https://developer.apple.com/documentation/appintents/donations-and-discovery) - Donations and discovery: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `8c2a7d22a3ff`.
- [Adopting App Intents to support system experiences](https://developer.apple.com/documentation/appintents/adopting-app-intents-to-support-system-experiences) - Adopting App Intents to support system experiences: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `e2b4274ff745`.

## WWDC Corpus Notes

- [Build intelligent Siri experiences with App Schemas](https://developer.apple.com/documentation/AppIntents/integrating-your-messaging-app-with-apple-intelligence) - Content-derived cues for Build intelligent Siri experiences with App Schemas: dan niemeyer; software engineer swift intelligence; show how bring app; siri more capable; more contextual. Use Build intelligent Siri experiences with App Schemas to plan app-intents, siri work around dan niemeyer, software engineer swift intelligence. Source family: `wwdc`. Digest: `53d4744ff652`. Example language: `swift`. Files indexed: 3.
- [Code Along - Make your app available to Siri](https://developer.apple.com/documentation/AppIntents/integrating-your-calendar-app-with-apple-intelligence) - Content-derived cues for Code Along - Make your app available to Siri: engineer swift intelligence frameworks; welcome code-along; take app make available; step step; imagine start conversation siri. Use Code Along - Make your app available to Siri to plan app-intents, siri work around engineer swift intelligence frameworks, welcome code-along. Source family: `wwdc`. Digest: `de969bccca70`. Example language: `none`. Files indexed: 2.
- [Discover new capabilities in the App Intents framework](https://developer.apple.com/documentation/AppIntents/adopting-app-intents-to-support-system-experiences) - Content-derived cues for Discover new capabilities in the App Intents framework: name moe; engineer app intents team; excited share; new app intents capabilities; app intents framework lets. Use Discover new capabilities in the App Intents framework to plan app-intents, siri work around name moe, engineer app intents team. Source family: `wwdc`. Digest: `62b0c934f050`. Example language: `none`. Files indexed: 2.
- [Explore advanced App Intents features for Siri and Apple Intelligence](https://developer.apple.com/documentation/AppIntentsTesting) - Content-derived cues for Explore advanced App Intents features for Siri and Apple Intelligence: custom dialog response; struct addtoplaylistintent; func perform; async throws some intentresult; adds song playlist responds. Use Explore advanced App Intents features for Siri and Ap... to plan app-intents, siri work around custom dialog response, struct addtoplaylistintent. Source family: `wwdc`. Digest: `d2de2caaffc9`. Example language: `swift`. Files indexed: 3.
- [What’s new in Shortcuts](https://developer.apple.com/design/human-interface-guidelines/notifications) - Content-derived cues for What’s new in Shortcuts: soup entity; import appintents; struct soupentity; static var typedisplayrepresentation typedisplayrepresentation; static var defaultquery soupentityquery. Use What’s new in Shortcuts to plan app-intents, siri work around soup entity, import appintents. Source family: `wwdc`. Digest: `3d796a8e9320`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
