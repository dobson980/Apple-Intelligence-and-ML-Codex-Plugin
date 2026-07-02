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

- [App Intents](https://developer.apple.com/documentation/appintents) - App Intents is tracked as a collection source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Availability metadata present for iOS, iPadOS, Mac Catalyst, macOS. Hash: `22d45387d723`.
- [Getting started with the App Intents framework](https://developer.apple.com/documentation/appintents/getting-started-with-the-app-intents-framework) - Getting started with the App Intents framework is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0b982b3e0a28`.
- [App enums](https://developer.apple.com/documentation/appintents/app-enums) - App enums is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `aa77752c7919`.
- [Common data types](https://developer.apple.com/documentation/appintents/common-data-types) - Common data types is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `4c3a341eccc0`.
- [Focus](https://developer.apple.com/documentation/appintents/focus) - Focus is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `165c5ec18781`.
- [Deprecated symbols](https://developer.apple.com/documentation/appintents/deprecated-symbols) - Deprecated symbols is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `f11634093ac7`.
- [Hardware interactions](https://developer.apple.com/documentation/appintents/hardware-interactions) - Hardware interactions is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `4f219a4fd115`.
- [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts) - App Shortcuts is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0e2f62961fb9`.
- [App extension](https://developer.apple.com/documentation/appintents/app-extension) - App extension is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `ab568c10983d`.
- [Apple Intelligence and Siri AI](https://developer.apple.com/documentation/appintents/apple-intelligence-and-siri-ai) - Apple Intelligence and Siri AI is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `961c6a2b1294`.
- [AppIntentError](https://developer.apple.com/documentation/appintents/appintenterror) - AppIntentError is tracked as a symbol source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `a10ca07fc617`. Signatures: `struct AppIntentError`.
- [Spotlight integration](https://developer.apple.com/documentation/appintents/spotlight) - Spotlight integration is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `cfa9cb5ece81`.
- [Widgets, Live Activities, and Controls](https://developer.apple.com/documentation/appintents/widgets-live-activities-and-controls) - Widgets, Live Activities, and Controls is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `57ee7cce62ef`.
- [App schema domains](https://developer.apple.com/documentation/appintents/app-schema-domains) - App schema domains is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `3758162e2728`.
- [App intents](https://developer.apple.com/documentation/appintents/app-intents) - App intents is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `5b6493e57d7a`.
- [App entities](https://developer.apple.com/documentation/appintents/app-entities) - App entities is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `12c3c27070cc`.
- [Donations and discovery](https://developer.apple.com/documentation/appintents/donations-and-discovery) - Donations and discovery is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `91124376c2d3`.
- [Adopting App Intents to support system experiences](https://developer.apple.com/documentation/appintents/adopting-app-intents-to-support-system-experiences) - Adopting App Intents to support system experiences is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `38d80cfcfc8a`.

## WWDC Corpus Notes

- [Build intelligent Siri experiences with App Schemas](https://developer.apple.com/documentation/AppIntents/integrating-your-messaging-app-with-apple-intelligence) - Distilled local WWDC corpus note for Build intelligent Siri experiences with App Schemas; use it for app-intents, siri, shortcuts implementation context without copying transcript prose. Source family: `wwdc`. Digest: `0e59f4b4c64b`. Example language: `swift`. Files indexed: 3.
- [Code Along - Make your app available to Siri](https://developer.apple.com/documentation/AppIntents/integrating-your-calendar-app-with-apple-intelligence) - Distilled local WWDC corpus note for Code Along - Make your app available to Siri; use it for app-intents, siri, shortcuts implementation context without copying transcript prose. Source family: `wwdc`. Digest: `979800128d75`. Example language: `none`. Files indexed: 2.
- [Discover new capabilities in the App Intents framework](https://developer.apple.com/documentation/AppIntents/adopting-app-intents-to-support-system-experiences) - Distilled local WWDC corpus note for Discover new capabilities in the App Intents framework; use it for app-intents, siri, shortcuts implementation context without copying transcript prose. Source family: `wwdc`. Digest: `0f4a6d2f6cc3`. Example language: `none`. Files indexed: 2.
- [Explore advanced App Intents features for Siri and Apple Intelligence](https://developer.apple.com/documentation/AppIntentsTesting) - Distilled local WWDC corpus note for Explore advanced App Intents features for Siri and Apple Intelligence; use it for app-intents, siri, shortcuts implementation context without copying transcript prose. Source family: `wwdc`. Digest: `5fcb3d690794`. Example language: `swift`. Files indexed: 3.
- [What’s new in Shortcuts](https://developer.apple.com/design/human-interface-guidelines/notifications) - Distilled local WWDC corpus note for What’s new in Shortcuts; use it for app-intents, siri, shortcuts implementation context without copying transcript prose. Source family: `wwdc`. Digest: `9950c86c8d41`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
