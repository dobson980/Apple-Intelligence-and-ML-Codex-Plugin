# AppIntentsTesting Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 86 assigned topics

## Implementation Playbook

### Use IntentDefinitions as contract inventory

Treat IntentDefinitions output as the inspectable contract for intents, entities, enums, parameters, summaries, and annotations. Tests should fail when a public contract changes without review.

### Fixture stores isolate entity queries

Back AnyEntityQuery tests with deterministic in-memory or temporary fixture stores. Cover lookup by id, search by display text, ambiguity, and deletion without depending on user data.

### Assert resolved values and result payloads

Verify both the resolved parameter value and the final resolved intent result. This catches mismatches where the query finds an entity but the intent returns a display or confirmation Siri cannot use.

### Validate annotations before exposure

Check ViewAnnotation, DynamicPropertyPath, summaries, labels, and display metadata before enabling a surface. Annotation regressions often appear as broken system UI rather than Swift failures.

### Use test-only intermediate types safely

Introduce small test-only intents, entities, or intermediate value types when they make edge cases observable. Keep them separate from production discovery so tests do not create new system actions.

### Cover cross-surface regressions together

When the same intent powers Siri, Shortcuts, Spotlight, or Visual Intelligence, test shared identifiers, display strings, and result behavior in one matrix so surface-specific fixes do not diverge.

### Test ambiguity as a first-class path

Write negative tests for duplicate names, stale identifiers, hidden entities, denied permissions, and empty queries. Good App Intents fail by asking for clarification or explaining the fallback.

## Workflow

1. Load the app or intent module definitions and enumerate public intents, schemas, entities, enums, parameters, annotations, and result types that form the system contract.
2. Build a test matrix that covers happy paths, ambiguous input, missing entities, permission failure, deleted data, unavailable surfaces, and localized display values.
3. Create fixture stores and test-only intents or intermediate types so tests use realistic app nouns without depending on production databases or live services.
4. Validate entity queries by identifier, search text, synonyms, suggested results, and empty result behavior before testing intent execution.
5. Assert resolved values, ResolvedValueQueryResult, ResolvedIntentResult, annotations, and result displays at the same boundary Siri or Shortcuts will consume.
6. Add regression checks for Siri phrases, Shortcuts metadata, Spotlight entity exposure, donations, and Visual Intelligence handoffs when those surfaces use the intent.
7. Keep tests public-repo-safe by using synthetic fixtures, original examples, and source topic names instead of copied Apple samples or transcript text.

## Verification Matrix

- Run the relevant XCTest or Swift test target that imports AppIntentsTesting and confirm the intent definitions are discovered in the expected app or extension bundle.
- Validate entity and query fixtures for identifier lookup, text search, suggested entities, deleted entities, ambiguous entities, and permission-denied cases.
- Assert ResolvedValueQueryResult, ResolvedIntentResult, annotations, summaries, and result display values for each public intent path.
- Run the relevant XCTest or Swift test target, then perform simulator smoke checks for affected Siri phrase invocation, Shortcuts action cards, Spotlight entity results, and Visual Intelligence handoff metadata.
- Check that test-only intents, fixtures, and intermediate types are excluded from production discovery, donations, and user-visible shortcut suggestions.

## Anti-Patterns

- Only testing perform() while leaving parameter resolution, entity queries, annotations, and result contracts unverified.
- Pointing AppIntentsTesting at production stores or live services, making tests flaky and risking private data in public repo fixtures.
- Using copied Apple sample payloads or transcript wording as fixtures instead of small original synthetic examples.
- Adding test-only intents to production discovery, which can leak fake actions into Siri, Shortcuts, or Spotlight surfaces.
- Ignoring Spotlight and Siri regression coverage after changing entity identifiers, display names, shortcut phrases, or donation behavior.
- Treating annotations as cosmetic and allowing broken summaries, labels, or dynamic property paths to reach system UI unchecked.

## Source Reading Checklist

- Apple DocC AppIntentsTesting collection and Testing your App Intents code topics for supported test APIs and availability.
- IntentDefinitions, AnyAppIntent, AppIntentTypeDefinition, AnyAppEnum, and IntentValuePropertiesCallable symbol topics.
- ResolvedValueQueryResult, ResolvedIntentResult, AnyEntityQuery, AnyAppEntity, and AnyTransientAppEntity symbol topics.
- ViewAnnotation, DynamicPropertyPath, DynamicPropertyPathCollection, and annotation-related intermediate type topics.
- WWDC corpus note for Validate your App Intents adoption with AppIntentsTesting and related App Intents framework source topics.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 86 assigned topic rows. Use the full generated index for exhaustive source selection.

- [App Intents Testing](https://developer.apple.com/documentation/appintentstesting) - App Intents Testing: collection metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Hash: `6f1c571aaad2`.
- [ResolvedValueQueryResult](https://developer.apple.com/documentation/appintentstesting/resolvedvaluequeryresult) - ResolvedValueQueryResult: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `752bf630aab8`. Signatures: `struct ResolvedValueQueryResult`.
- [AnyAppEnum](https://developer.apple.com/documentation/appintentstesting/anyappenum) - AnyAppEnum: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `7bed75f4ff02`. Signatures: `struct AnyAppEnum`.
- [IntentDefinitions](https://developer.apple.com/documentation/appintentstesting/intentdefinitions) - IntentDefinitions: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `c26b0c277a39`. Signatures: `struct IntentDefinitions`.
- [IntentValuePropertiesCallable](https://developer.apple.com/documentation/appintentstesting/intentvaluepropertiescallable) - IntentValuePropertiesCallable: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `a951bf00ee41`. Signatures: `struct IntentValuePropertiesCallable`.
- [AnyEntityQuery](https://developer.apple.com/documentation/appintentstesting/anyentityquery) - AnyEntityQuery: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `c6cec292bb6d`. Signatures: `struct AnyEntityQuery`.
- [ResolvedIntentResult](https://developer.apple.com/documentation/appintentstesting/resolvedintentresult) - ResolvedIntentResult: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `68871df18898`. Signatures: `struct ResolvedIntentResult`.
- [ViewAnnotation](https://developer.apple.com/documentation/appintentstesting/viewannotation) - ViewAnnotation: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `e791d55300d8`. Signatures: `struct ViewAnnotation`.
- [AnyAppEntity](https://developer.apple.com/documentation/appintentstesting/anyappentity) - AnyAppEntity: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `f96d952cb114`. Signatures: `struct AnyAppEntity`.
- [Testing your App Intents code](https://developer.apple.com/documentation/appintentstesting/testing-your-app-intents-code) - Testing your App Intents code: article metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `ba589f22e40d`.
- [DynamicPropertyPathCollection](https://developer.apple.com/documentation/appintentstesting/dynamicpropertypathcollection) - DynamicPropertyPathCollection: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `5f046a4a9bc7`. Signatures: `struct DynamicPropertyPathCollection`.
- [AnyTransientAppEntity](https://developer.apple.com/documentation/appintentstesting/anytransientappentity) - AnyTransientAppEntity: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `1892a4cce972`. Signatures: `struct AnyTransientAppEntity`.
- [DynamicPropertyPath](https://developer.apple.com/documentation/appintentstesting/dynamicpropertypath) - DynamicPropertyPath: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `6d785bfe9e3e`. Signatures: `struct DynamicPropertyPath`.
- [AnyAppIntent](https://developer.apple.com/documentation/appintentstesting/anyappintent) - AnyAppIntent: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `2f32c36db2e9`. Signatures: `struct AnyAppIntent`.
- [AppIntentTypeDefinition](https://developer.apple.com/documentation/appintentstesting/appintenttypedefinition) - AppIntentTypeDefinition: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `fc018eaa0938`. Signatures: `protocol AppIntentTypeDefinition`.
- [items](https://developer.apple.com/documentation/appintentstesting/resolvedvaluequeryresult/items) - items: symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `21fd96d8586d`. Signatures: `let items: DynamicPropertyPathCollection`.
- [init(typeIdentifier:value:)](https://developer.apple.com/documentation/appintentstesting/anyappenum/init(typeidentifier:value:)) - init(typeIdentifier:value:): symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `e4e7cf2ce8a5`. Signatures: `init(typeIdentifier: String, value: any LosslessStringConvertible)`.
- [as(_:)](https://developer.apple.com/documentation/appintentstesting/anyappenum/as(_:)) - as(_:): symbol metadata for AppIntentsTesting; tags intent-tests, entity-query-tests. Availability: Availability absent in metadata. Hash: `d26f17bc788a`. Signatures: `func `as`<T>(T.Type) throws -> T`.

## WWDC Corpus Notes

- [Validate your App Intents adoption with AppIntentsTesting](https://developer.apple.com/documentation/AppIntentsTesting/testing-your-app-intents-code) - Content-derived cues for Validate your App Intents adoption with AppIntentsTesting: first test; execute intent; import appintentstesting; func testcreatecalendar; async throws. Use Validate your App Intents adoption with AppIntentsTes... to plan app-intents, testing work around first test, execute intent. Source family: `wwdc`. Digest: `a1700c0bffcd`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
