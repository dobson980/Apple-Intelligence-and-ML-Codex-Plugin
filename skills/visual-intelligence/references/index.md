# Visual Intelligence Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 266 assigned topics
- `wwdc`: 1 assigned topics

## Implementation Playbook

### Use semantic descriptors as contracts

Treat SemanticContentDescriptor values as the public search contract between visual context and app results. Keep descriptors concise, stable, and aligned with the app nouns users recognize.

### Bound IntentValueQuery search paths

Keep IntentValueQuery fast by limiting candidate sets, precomputing searchable metadata, and returning ranked results with deterministic tie-breaking. Avoid broad scans triggered by image context.

### Bridge results with OpenIntent handoff

Semantic search matches should lead to an App Entity and OpenIntent destination that deep-links to useful app state. A result that cannot be opened or acted on is incomplete.

### Design per-platform entry behavior explicitly

Document how the feature behaves on iOS, iPadOS, and macOS. Treat availability, windowing, input source, and result UI differences as implementation requirements rather than afterthoughts.

### Minimize system-store data exposure

When using system-store integrations, pass only the identifiers and metadata required for search. Keep private content in the app's permission boundary and re-check access at result open time.

### Make ranking and fallback explainable

Define ranking signals, confidence thresholds, no-result states, and fallback search paths before launch. Users should understand why a result appears and what to do when none is available.

### Keep visual and text paths consistent

When semantic content and text search can reach the same entity, share identifiers and result formatting. Consistency keeps Spotlight, Visual Intelligence, and in-app search from disagreeing.

## Workflow

1. Identify the visual entry point, input type, platform, permission state, system-store boundary, and user task before designing the semantic search contract.
2. Define the SemanticContentDescriptor fields, app entity result type, display summary, ranking signals, and privacy filters before implementing IntentValueQuery.
3. Implement bounded IntentValueQuery behavior that can search by semantic cues, text, identifiers, and app metadata without scanning unbounded private stores.
4. Map semantic search matches to App Entities and OpenIntent destinations so the system result can open the exact app screen or action the user expects.
5. Handle iOS, iPadOS, and macOS differences explicitly, including unsupported entry points, permission prompts, result presentation, and fallback navigation.
6. Integrate system-store data only through permitted identifiers and minimal metadata, then define freshness, deletion, and revocation behavior for indexed results.
7. Validate relevance, latency, privacy, and no-result behavior before broadening search scope or adding richer visual descriptors.

## Verification Matrix

- Run unit tests for descriptor construction, IntentValueQuery ranking, identifier lookup, no-result behavior, permission denial, and stale or deleted system-store items.
- Run UI or integration tests that open each semantic search match through OpenIntent and confirm the app lands on the expected screen or action.
- Manually smoke-test representative visual inputs on iOS, iPadOS, and macOS where supported, including unavailable platform and revoked-permission paths.
- Profile semantic content search latency and memory use with small, large, and cold-start data sets to confirm the query remains bounded.
- Review privacy logs, fixtures, and generated artifacts to ensure no raw images, private store contents, Apple images, or copied source text enter the repo.

## Anti-Patterns

- Treating Visual Intelligence as generic image upload and storing raw visual inputs when semantic descriptors or app-owned identifiers are enough.
- Letting IntentValueQuery scan every record or remote source synchronously, creating slow and unpredictable system search behavior.
- Returning semantic search matches that cannot open an app destination or explain the matched entity to the user.
- Assuming iOS, iPadOS, and macOS support identical entry points, permissions, result presentation, and handoff behavior.
- Using system-store data without re-checking authorization, freshness, deletion, and minimal metadata boundaries at query and open time.
- Copying Apple sample code, images, or WWDC wording into the playbook or fixtures instead of writing original public-safe guidance.

## Source Reading Checklist

- Apple DocC Visual Intelligence collection, Visual Intelligence updates, and Integrating your app with visual intelligence topics.
- SemanticContentDescriptor, semantic content search, IntentValueQuery, App Entity, EntityQuery, and OpenIntent symbol or article topics.
- App Intents, Creating your first app intent, Adopting App Intents to support system experiences, and OpenIntent source topics.
- Platform availability notes for iOS, iPadOS, macOS, and any system-store integration topics used by the target app.
- WWDC corpus note for Best practices for integrating visual intelligence in your app and related App Intents source families.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 267 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Visual Intelligence](https://developer.apple.com/documentation/visualintelligence) - Visual Intelligence: Include your app’s content in search results that visual intelligence provides. Source sections include Essentials, Search integration, App Intents essentials. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS. Availability evidence: `beta-mentioned`. Hash: `e94c0791d1c8b09c0b7bad05d751b2dc3f9ef2bfc18bdd375cda7e026b31584a`.
- [SemanticContentDescriptor](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor) - SemanticContentDescriptor: A type that represents a scene that visual intelligence captures, for example, a screenshot, photo, or photo and video stream. Source sections include Accessing semantic content, Protocol conformance. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `d38a49e84bb1c7741f827e2d1415db1a41143ddc8ce69acd7c388d04c805152d`. Signatures: `struct SemanticContentDescriptor`.
- [Integrating your app with visual intelligence](https://developer.apple.com/documentation/visualintelligence/integrating-your-app-with-visual-intelligence) - Integrating your app with visual intelligence: Enable people to find app content that matches their surroundings or objects onscreen with visual intelligence. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `4d74ba63e6e659d67c0f207a7ca4dda158bc25c35287da0b472f96226cb16ff9`.
- [labels](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/labels) - labels: A list of labels that visual intelligence uses to classify items onscreen or in visual intelligence camera. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `76b38b6ed050e013c3abb95642ce8d59954269849d2c3a6fece39da2ed9e246d`. Signatures: `let labels: [String]`.
- [pixelBuffer](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/pixelbuffer) - pixelBuffer: The pixel buffer that visual intelligence captures. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `aedb07cab7ee86f83f8db3c477be5e9ec4e913f51bb56b4967dbc74fb0d230b4`. Signatures: `var pixelBuffer: CVReadOnlyPixelBuffer?`.
- [SemanticContentDescriptor.ValueType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/valuetype) - SemanticContentDescriptor.ValueType: A type that represents the value of a semantic content descriptor. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `deb33db610510093aad83ce527f699f488516f869476116bdd48346d27ae0b44`. Signatures: `typealias ValueType`.
- [SemanticContentDescriptor.Specification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/specification) - SemanticContentDescriptor.Specification: A type that specifies how the system resolves a semantic content descriptor. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `c7abe580199da105ce657bbdd6bf22b66688e6f0b53ef5a0f0590da62964551b`. Signatures: `typealias Specification`.
- [SemanticContentDescriptor.UnwrappedType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/unwrappedtype) - SemanticContentDescriptor.UnwrappedType: A type that represents the unwrapped value of a semantic content descriptor. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `e8b844d3f7a3a568e96476259fcdf0158328c78158b4acf8be9cdf934c7f8496`. Signatures: `typealias UnwrappedType`.
- [defaultResolverSpecification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/defaultresolverspecification) - defaultResolverSpecification: A default implementation of an internal type that the App Intents framework uses to convert data values with resolvers. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `6527328f3a40bcd5722e8f6f351c00895a20589f3f91e0d469c3b386ad200869`. Signatures: `static var defaultResolverSpecification: some ResolverSpecification`.
- [App Intents](https://developer.apple.com/documentation/appintents) - App Intents: Make content and actions discoverable by Apple Intelligence and support system experiences like Siri, Spotlight, Shortcuts, and widgets. Source sections include Essentials, App-specific content, System integration. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `1881edf6d7f778f54970ace811571256ef6fea813bac2077c01a8596040818fc`.
- [Getting started with the App Intents framework](https://developer.apple.com/documentation/appintents/getting-started-with-the-app-intents-framework) - Getting started with the App Intents framework: Make your app’s actions and content available to the rest of the system using the App Intents framework. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `90108eb9dc32df985f17190a216c7d5d03778be6f9a97389904aebdd96f81d8b`.
- [App enums](https://developer.apple.com/documentation/appintents/app-enums) - App enums: Make your app’s enumerations and predefined values available to the system by using app enum types. Source sections include Enumerated types, Universal link navigation. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `73e5cdb171769614b396800b72f09aea11aaf8890c5c387128535fe6611e2e2b`.
- [Common data types](https://developer.apple.com/documentation/appintents/common-data-types) - Common data types: Use framework-defined types for common parameter and result data types such as contacts, files, currencies, and more. Source sections include Contacts, Files, Media. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `951b5ff95d45ce9dcc10dbb7901b4c50ce2d3a4067e83327e53bc4356f952a89`.
- [Focus](https://developer.apple.com/documentation/appintents/focus) - Focus: Adjust your app’s behavior and filter incoming notifications when the current Focus changes. Source sections include Focus filters, Errors. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `26c1d30db55d93742c122902f076d8d287c4948b838f974efa669bc42a82791f`.
- [Deprecated symbols](https://developer.apple.com/documentation/appintents/deprecated-symbols) - Deprecated symbols: Review unsupported symbols and their replacements. Source sections include Deprecated types, Deprecated macros. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `be67c8d4aa1aafce9ed3fb6affc27bc0c3ac0293d9f71295f269a22cdd6e50bd`.
- [Hardware interactions](https://developer.apple.com/documentation/appintents/hardware-interactions) - Hardware interactions: Run your App Shortcuts from the Action button on iPhone or Apple Watch, or launch your own conversational app from the side button on iPhone. Source sections include Action button, Dive support, Workout support. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `0ed9164a6ce3e87645e380caa4f9185b127e6e073e389449b631eaaaef50b6a6`.
- [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts) - App Shortcuts: Improve the experience of using your app intents and entities in system experiences like Siri, Spotlight, and the Shortcuts app. Source sections include App Shortcut management, App Shortcut definition, App Shortcut options. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `c7d78f33982333e72f1694181e8d8bd02d4200bac76f9ad27a24de26dec5eece`.
- [App extension](https://developer.apple.com/documentation/appintents/app-extension) - App extension: Deliver app intents in an app extension or other package that lives outside your app’s code. Source sections include App extensions, App intents in packages. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `0160a366ac016de6a62ba7906806cabe4dca321f8039ae7ce1fd51f2af3f4e1c`.

## WWDC Corpus Notes

- [Best practices for integrating visual intelligence in your app](https://developer.apple.com/videos/play/wwdc2026/297/) - Best practices for integrating visual intelligence in your app: public-safe WWDC distillation uses fixture visual-intelligence query built from app-provided visual context, expected result bounded result or explicit unavailable response, and fallback assertion visual intelligence unavailable state returns a bounded response. Source family: `wwdc`. Digest: `e77df8ff099692eea02dcb0ea492df502f3bfad76ac8fd32e8d2a8347f10b656`. Example language: `swift`. Files indexed: 2.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
