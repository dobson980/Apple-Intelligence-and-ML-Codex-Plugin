# Visual Intelligence Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 266 assigned topics

## Implementation Playbook

### Use semantic descriptors as contracts

Treat SemanticContentDescriptor values as the public search contract between visual context and app results. Keep descriptors concise, stable, and aligned with the app nouns users recognize.

### Bound IntentValueQuery search paths

Keep IntentValueQuery fast by limiting candidate sets, precomputing searchable metadata, and returning ranked results with deterministic tie-breaking. Avoid broad scans triggered by image context.

### Bridge results with OpenIntent handoff

VisualSearchResult should lead to an App Entity and OpenIntent destination that deep-links to useful app state. A result that cannot be opened or acted on is incomplete.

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
4. Map VisualSearchResult values to App Entities and OpenIntent destinations so the system result can open the exact app screen or action the user expects.
5. Handle iOS, iPadOS, and macOS differences explicitly, including unsupported entry points, permission prompts, result presentation, and fallback navigation.
6. Integrate system-store data only through permitted identifiers and minimal metadata, then define freshness, deletion, and revocation behavior for indexed results.
7. Validate relevance, latency, privacy, and no-result behavior before broadening search scope or adding richer visual descriptors.

## Verification Matrix

- Run unit tests for descriptor construction, IntentValueQuery ranking, identifier lookup, no-result behavior, permission denial, and stale or deleted system-store items.
- Run UI or integration tests that open each VisualSearchResult through OpenIntent and confirm the app lands on the expected screen or action.
- Manually smoke-test representative visual inputs on iOS, iPadOS, and macOS where supported, including unavailable platform and revoked-permission paths.
- Profile semantic content search latency and memory use with small, large, and cold-start data sets to confirm the query remains bounded.
- Review privacy logs, fixtures, and generated artifacts to ensure no raw images, private store contents, Apple images, or copied source text enter the repo.

## Anti-Patterns

- Treating Visual Intelligence as generic image upload and storing raw visual inputs when semantic descriptors or app-owned identifiers are enough.
- Letting IntentValueQuery scan every record or remote source synchronously, creating slow and unpredictable system search behavior.
- Returning VisualSearchResult values that cannot open an app destination or explain the matched entity to the user.
- Assuming iOS, iPadOS, and macOS support identical entry points, permissions, result presentation, and handoff behavior.
- Using system-store data without re-checking authorization, freshness, deletion, and minimal metadata boundaries at query and open time.
- Copying Apple sample code, images, or WWDC wording into the playbook or fixtures instead of writing original public-safe guidance.

## Source Reading Checklist

- Apple DocC Visual Intelligence collection, Visual Intelligence updates, and Integrating your app with visual intelligence topics.
- SemanticContentDescriptor, VisualSearchResult, semantic content search, IntentValueQuery, and image search symbol or article topics.
- App Intents, Creating your first app intent, Adopting App Intents to support system experiences, and OpenIntent source topics.
- Platform availability notes for iOS, iPadOS, macOS, and any system-store integration topics used by the target app.
- WWDC corpus note for Best practices for integrating visual intelligence in your app and related App Intents source families.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 266 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Visual Intelligence](https://developer.apple.com/documentation/visualintelligence) - Visual Intelligence is tracked as a collection source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Availability metadata present for iOS, iPadOS, Mac Catalyst, macOS. Hash: `30e719355fd6`.
- [SemanticContentDescriptor](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor) - SemanticContentDescriptor is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `879b46a0cd8a`. Signatures: `struct SemanticContentDescriptor`.
- [Integrating your app with visual intelligence](https://developer.apple.com/documentation/visualintelligence/integrating-your-app-with-visual-intelligence) - Integrating your app with visual intelligence is tracked as a article source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `aa6ca2f3618e`.
- [labels](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/labels) - labels is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `a3cb9c127d84`. Signatures: `let labels: [String]`.
- [pixelBuffer](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/pixelbuffer) - pixelBuffer is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `8a50194ce4d5`. Signatures: `var pixelBuffer: CVReadOnlyPixelBuffer?`.
- [SemanticContentDescriptor.ValueType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/valuetype) - SemanticContentDescriptor.ValueType is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `070bd1e463f3`.
- [SemanticContentDescriptor.Specification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/specification) - SemanticContentDescriptor.Specification is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `479e94106ab8`.
- [SemanticContentDescriptor.UnwrappedType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/unwrappedtype) - SemanticContentDescriptor.UnwrappedType is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `d74a651b668e`.
- [defaultResolverSpecification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/defaultresolverspecification) - defaultResolverSpecification is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `b8a6a7003bda`. Signatures: `static var defaultResolverSpecification: some ResolverSpecification`.
- [App Intents](https://developer.apple.com/documentation/appintents) - App Intents is tracked as a collection source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Availability metadata present for iOS, iPadOS, Mac Catalyst, macOS. Hash: `22d45387d723`.
- [Getting started with the App Intents framework](https://developer.apple.com/documentation/appintents/getting-started-with-the-app-intents-framework) - Getting started with the App Intents framework is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0b982b3e0a28`.
- [App enums](https://developer.apple.com/documentation/appintents/app-enums) - App enums is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `aa77752c7919`.
- [Common data types](https://developer.apple.com/documentation/appintents/common-data-types) - Common data types is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `4c3a341eccc0`.
- [Focus](https://developer.apple.com/documentation/appintents/focus) - Focus is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `165c5ec18781`.
- [Deprecated symbols](https://developer.apple.com/documentation/appintents/deprecated-symbols) - Deprecated symbols is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `f11634093ac7`.
- [Hardware interactions](https://developer.apple.com/documentation/appintents/hardware-interactions) - Hardware interactions is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `4f219a4fd115`.
- [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts) - App Shortcuts is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0e2f62961fb9`.
- [App extension](https://developer.apple.com/documentation/appintents/app-extension) - App extension is tracked as a article source for App Intents + Apple Intelligence. Use the linked source to verify availability, API shape, and siri, shortcuts, spotlight, app-entities before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `ab568c10983d`.

## WWDC Corpus Notes

- Best practices for integrating visual intelligence in your app - Distilled local WWDC corpus note for Best practices for integrating visual intelligence in your app; use it for visual-intelligence, semantic-content implementation context without copying transcript prose. Source family: `wwdc`. Digest: `5ce0725b04f2`. Example language: `swift`. Files indexed: 2.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
