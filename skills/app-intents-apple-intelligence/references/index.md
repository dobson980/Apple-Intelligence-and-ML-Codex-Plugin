# App Intents + Apple Intelligence Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 341 assigned topics
- `wwdc`: 5 assigned topics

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

- [App Intents](https://developer.apple.com/documentation/appintents) - App Intents: Make content and actions discoverable by Apple Intelligence and support system experiences like Siri, Spotlight, Shortcuts, and widgets. Source sections include Essentials, App-specific content, System integration. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `1881edf6d7f778f54970ace811571256ef6fea813bac2077c01a8596040818fc`.
- [Getting started with the App Intents framework](https://developer.apple.com/documentation/appintents/getting-started-with-the-app-intents-framework) - Getting started with the App Intents framework: Make your app’s actions and content available to the rest of the system using the App Intents framework. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `90108eb9dc32df985f17190a216c7d5d03778be6f9a97389904aebdd96f81d8b`.
- [App enums](https://developer.apple.com/documentation/appintents/app-enums) - App enums: Make your app’s enumerations and predefined values available to the system by using app enum types. Source sections include Enumerated types, Universal link navigation. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `73e5cdb171769614b396800b72f09aea11aaf8890c5c387128535fe6611e2e2b`.
- [Common data types](https://developer.apple.com/documentation/appintents/common-data-types) - Common data types: Use framework-defined types for common parameter and result data types such as contacts, files, currencies, and more. Source sections include Contacts, Files, Media. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `951b5ff95d45ce9dcc10dbb7901b4c50ce2d3a4067e83327e53bc4356f952a89`.
- [Focus](https://developer.apple.com/documentation/appintents/focus) - Focus: Adjust your app’s behavior and filter incoming notifications when the current Focus changes. Source sections include Focus filters, Errors. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `26c1d30db55d93742c122902f076d8d287c4948b838f974efa669bc42a82791f`.
- [Deprecated symbols](https://developer.apple.com/documentation/appintents/deprecated-symbols) - Deprecated symbols: Review unsupported symbols and their replacements. Source sections include Deprecated types, Deprecated macros. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `be67c8d4aa1aafce9ed3fb6affc27bc0c3ac0293d9f71295f269a22cdd6e50bd`.
- [Hardware interactions](https://developer.apple.com/documentation/appintents/hardware-interactions) - Hardware interactions: Run your App Shortcuts from the Action button on iPhone or Apple Watch, or launch your own conversational app from the side button on iPhone. Source sections include Action button, Dive support, Workout support. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `0ed9164a6ce3e87645e380caa4f9185b127e6e073e389449b631eaaaef50b6a6`.
- [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts) - App Shortcuts: Improve the experience of using your app intents and entities in system experiences like Siri, Spotlight, and the Shortcuts app. Source sections include App Shortcut management, App Shortcut definition, App Shortcut options. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `c7d78f33982333e72f1694181e8d8bd02d4200bac76f9ad27a24de26dec5eece`.
- [App extension](https://developer.apple.com/documentation/appintents/app-extension) - App extension: Deliver app intents in an app extension or other package that lives outside your app’s code. Source sections include App extensions, App intents in packages. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `0160a366ac016de6a62ba7906806cabe4dca321f8039ae7ce1fd51f2af3f4e1c`.
- [Apple Intelligence and Siri AI](https://developer.apple.com/documentation/appintents/apple-intelligence-and-siri-ai) - Apple Intelligence and Siri AI: Integrate your app with Apple Intelligence and bring it to Siri AI. Source sections include Content, Onscreen context, Actions. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `9b8424bc90ecbb9e75e2ad1a5a61c9b78fbdeee2dbccac3ff00ff9532897d087`.
- [AppIntentError](https://developer.apple.com/documentation/appintents/appintenterror) - AppIntentError: An error that indicates a problem occurred while performing an app intent. Source sections include Getting the error codes, Initializers, Enumerations. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `7c5fe9c7ea14d27ee1a8a97cf34087b066f62ad1a865b42e700fdb32531775af`. Signatures: `struct AppIntentError`.
- [Spotlight integration](https://developer.apple.com/documentation/appintents/spotlight) - Spotlight integration: Add your entities to your app’s Spotlight index, and automate the indexing of your content. Source sections include Essentials, Spotlight support. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `a2e66fea446f9409b04447f153d9b37304b726c203413b854e4669b133f3d57e`.
- [Widgets, Live Activities, and Controls](https://developer.apple.com/documentation/appintents/widgets-live-activities-and-controls) - Widgets, Live Activities, and Controls: Implement interactive widgets, controls, watch complications, and Live Activities using app intents. Source sections include Essentials, Controls (WidgetKit), Live Activities. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `5b390f8f4213395cbba047d0737175ed98b947ddace618e4894fdcfac70688d0`.
- [App schema domains](https://developer.apple.com/documentation/appintents/app-schema-domains) - App schema domains: Declare support for well-known actions and content by applying system-defined schemas to your app intents, app entities, and app enumerations. Source sections include Essentials, Markup macros, Primary domains. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `64481558e60cd02209f70bf0f53fbe5a95da13c9a366cb4d231dfe6c4f52c9cd`.
- [App intents](https://developer.apple.com/documentation/appintents/app-intents) - App intents: Make your app’s custom actions available to the system by using app intent types. Source sections include App intent definition, Add-on behaviors, Parameters. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `f10d4fc08f6dff0de37d9f06028be08efe60b8f6ff3d082a5ca7afe62eddcd1e`.
- [App entities](https://developer.apple.com/documentation/appintents/app-entities) - App entities: Make your app’s core types and data concepts available to the system using app entity types. Source sections include Essentials, App entity types, Entity collections. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `a25f1321dd944b179504e6e71c6ce6793ac14648282c1bf6559746014d6c9133`.
- [Donations and discovery](https://developer.apple.com/documentation/appintents/donations-and-discovery) - Donations and discovery: Donate your app’s intents and entities to the system to help it identify trends and predict future behaviors. Source sections include Essentials, Donation management, Spotlight donations. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `b7281578800c56d2333c949219b582cb88d6856733f08be5b187bfe945760271`.
- [Adopting App Intents to support system experiences](https://developer.apple.com/documentation/appintents/adopting-app-intents-to-support-system-experiences) - Adopting App Intents to support system experiences: Create app intents and entities so people can use your app’s content and actions across system experiences. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, Xcode. Availability evidence: `beta-mentioned`. Hash: `bac35ebe52d39dc8c6486b292946fff9443c01369c347834c436a1f5862a822f`.

## WWDC Corpus Notes

- [Build intelligent Siri experiences with App Schemas](https://developer.apple.com/videos/play/wwdc2026/240/) - Build intelligent Siri experiences with App Schemas: public-safe WWDC distillation uses fixture AppEntity and AppIntent schema resolution case, expected result Siri resolves the entity and invokes the intended action, and fallback assertion schema resolution failure returns unavailable or disambiguation handling. Source family: `wwdc`. Digest: `15a33dd95ab740b4dedea7bcb58400a03881e672d9aba1ecfff7fc6c4b90e482`. Example language: `swift`. Files indexed: 3.
- [Code Along - Make your app available to Siri](https://developer.apple.com/videos/play/wwdc2026/344/) - Code Along - Make your app available to Siri: public-safe WWDC distillation uses fixture calendar-style App Intent donation and shortcut exposure, expected result system surface can discover the action and handle unavailable state, and fallback assertion shortcut exposure is hidden or unavailable when app context is missing. Source family: `wwdc`. Digest: `6c54add842c9eae20ba32947990a2c2331432852ab6f9645c8f92ff59300d40b`. Example language: `none`. Files indexed: 2.
- [Discover new capabilities in the App Intents framework](https://developer.apple.com/videos/play/wwdc2026/345/) - Discover new capabilities in the App Intents framework: public-safe WWDC distillation uses fixture AppIntent action with AppEntity resolution fixture, expected result system surface resolves the action result or unavailable state, and fallback assertion unavailable app context is reported before side effects. Source family: `wwdc`. Digest: `d024836fcccede1211e1aef9664831cf85d1ab4e7634db0be1bb346d6d07cb8f`. Example language: `none`. Files indexed: 2.
- [Explore advanced App Intents features for Siri and Apple Intelligence](https://developer.apple.com/videos/play/wwdc2026/343/) - Explore advanced App Intents features for Siri and Apple Intelligence: public-safe WWDC distillation uses fixture AppIntent action with AppEntity resolution fixture, expected result system surface resolves the action result or unavailable state, and fallback assertion unavailable app context is reported before side effects. Source family: `wwdc`. Digest: `a4f2601e786c942c2fc6d4d220deead3687c2a579221b97aaad2524f95c5e116`. Example language: `swift`. Files indexed: 3.
- [What’s new in Shortcuts](https://developer.apple.com/videos/play/wwdc2026/310/) - What’s new in Shortcuts: public-safe WWDC distillation uses fixture AppIntent action with AppEntity resolution fixture, expected result system surface resolves the action result or unavailable state, and fallback assertion unavailable app context is reported before side effects. Source family: `wwdc`. Digest: `0b56a2e42bd10f70eed072c7b7f22f8d207ca15d147146a2628586e9c2ac3fb0`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
