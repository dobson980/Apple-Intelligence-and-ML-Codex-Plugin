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
- Showing 18 of 266 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Visual Intelligence](https://developer.apple.com/documentation/visualintelligence) - Visual Intelligence: collection metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS. Hash: `2619775a555c`.
- [SemanticContentDescriptor](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor) - SemanticContentDescriptor: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `fd6fb1766216`. Signatures: `struct SemanticContentDescriptor`.
- [Integrating your app with visual intelligence](https://developer.apple.com/documentation/visualintelligence/integrating-your-app-with-visual-intelligence) - Integrating your app with visual intelligence: article metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `1b80be38cfb8`.
- [labels](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/labels) - labels: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `3f3b0e21ca9a`. Signatures: `let labels: [String]`.
- [pixelBuffer](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/pixelbuffer) - pixelBuffer: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `48fa2f2eb571`. Signatures: `var pixelBuffer: CVReadOnlyPixelBuffer?`.
- [SemanticContentDescriptor.ValueType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/valuetype) - SemanticContentDescriptor.ValueType: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `f37e2c744bec`.
- [SemanticContentDescriptor.Specification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/specification) - SemanticContentDescriptor.Specification: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `5b9a39ac2a7f`.
- [SemanticContentDescriptor.UnwrappedType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/unwrappedtype) - SemanticContentDescriptor.UnwrappedType: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `cae1a75122b4`.
- [defaultResolverSpecification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/defaultresolverspecification) - defaultResolverSpecification: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `dc431a0bc91d`. Signatures: `static var defaultResolverSpecification: some ResolverSpecification`.
- [App Intents](https://developer.apple.com/documentation/appintents) - App Intents: collection metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Hash: `a26504592acc`.
- [Getting started with the App Intents framework](https://developer.apple.com/documentation/appintents/getting-started-with-the-app-intents-framework) - Getting started with the App Intents framework: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `7da0316af735`.
- [App enums](https://developer.apple.com/documentation/appintents/app-enums) - App enums: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `1ef30956ae29`.
- [Common data types](https://developer.apple.com/documentation/appintents/common-data-types) - Common data types: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `9a5887cb2668`.
- [Focus](https://developer.apple.com/documentation/appintents/focus) - Focus: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `2a9c9e7b9131`.
- [Deprecated symbols](https://developer.apple.com/documentation/appintents/deprecated-symbols) - Deprecated symbols: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `035d619c8fc9`.
- [Hardware interactions](https://developer.apple.com/documentation/appintents/hardware-interactions) - Hardware interactions: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `d716bc2c5585`.
- [App Shortcuts](https://developer.apple.com/documentation/appintents/app-shortcuts) - App Shortcuts: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `9fb553298acc`.
- [App extension](https://developer.apple.com/documentation/appintents/app-extension) - App extension: article metadata for App Intents + Apple Intelligence; tags siri, shortcuts. Availability: Availability absent in metadata. Hash: `6966308b032e`.

## WWDC Corpus Notes

- Best practices for integrating visual intelligence in your app - Content-derived cues for Best practices for integrating visual intelligence in your app: engineer system experience; let build something visual; take step step through; since visual intelligence was; people been quickly learn. Use Best practices for integrating visual intelligence in... to plan visual-intelligence, semantic-content work around engineer system experience, let build something visual. Source family: `wwdc`. Digest: `9604841ca711`. Example language: `swift`. Files indexed: 2.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
