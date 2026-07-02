# AppIntentsTesting Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 87 assigned topics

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
- Showing 18 of 87 assigned topic rows. Use the full generated index for exhaustive source selection.

- [App Intents Testing](https://developer.apple.com/documentation/AppIntentsTesting) - App Intents Testing is tracked as a collection source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Availability metadata present for iOS, iPadOS, Mac Catalyst, macOS. Hash: `935e41430c58`.
- [ResolvedValueQueryResult](https://developer.apple.com/documentation/appintentstesting/resolvedvaluequeryresult) - ResolvedValueQueryResult is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `9fbf8bbe5812`. Signatures: `struct ResolvedValueQueryResult`.
- [App Intents Testing](https://developer.apple.com/documentation/appintentstesting) - App Intents Testing is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `41c5af1e9e77`.
- [AnyAppEnum](https://developer.apple.com/documentation/appintentstesting/anyappenum) - AnyAppEnum is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `7d4062de35e4`. Signatures: `struct AnyAppEnum`.
- [IntentDefinitions](https://developer.apple.com/documentation/appintentstesting/intentdefinitions) - IntentDefinitions is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `c5bd2bbe5471`. Signatures: `struct IntentDefinitions`.
- [IntentValuePropertiesCallable](https://developer.apple.com/documentation/appintentstesting/intentvaluepropertiescallable) - IntentValuePropertiesCallable is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `c405cc72f6ac`. Signatures: `struct IntentValuePropertiesCallable`.
- [AnyEntityQuery](https://developer.apple.com/documentation/appintentstesting/anyentityquery) - AnyEntityQuery is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `30d7196f2c0c`. Signatures: `struct AnyEntityQuery`.
- [ResolvedIntentResult](https://developer.apple.com/documentation/appintentstesting/resolvedintentresult) - ResolvedIntentResult is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `ce1c78a59de3`. Signatures: `struct ResolvedIntentResult`.
- [ViewAnnotation](https://developer.apple.com/documentation/appintentstesting/viewannotation) - ViewAnnotation is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `100ec8d9bdd8`. Signatures: `struct ViewAnnotation`.
- [AnyAppEntity](https://developer.apple.com/documentation/appintentstesting/anyappentity) - AnyAppEntity is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `1980c6ffa38f`. Signatures: `struct AnyAppEntity`.
- [Testing your App Intents code](https://developer.apple.com/documentation/appintentstesting/testing-your-app-intents-code) - Testing your App Intents code is tracked as a article source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `66a342fcee1d`.
- [DynamicPropertyPathCollection](https://developer.apple.com/documentation/appintentstesting/dynamicpropertypathcollection) - DynamicPropertyPathCollection is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `29398eaec22d`. Signatures: `struct DynamicPropertyPathCollection`.
- [AnyTransientAppEntity](https://developer.apple.com/documentation/appintentstesting/anytransientappentity) - AnyTransientAppEntity is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0fe8c7f038fd`. Signatures: `struct AnyTransientAppEntity`.
- [DynamicPropertyPath](https://developer.apple.com/documentation/appintentstesting/dynamicpropertypath) - DynamicPropertyPath is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `255123965256`. Signatures: `struct DynamicPropertyPath`.
- [AnyAppIntent](https://developer.apple.com/documentation/appintentstesting/anyappintent) - AnyAppIntent is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `894dbce87d38`. Signatures: `struct AnyAppIntent`.
- [AppIntentTypeDefinition](https://developer.apple.com/documentation/appintentstesting/appintenttypedefinition) - AppIntentTypeDefinition is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `88e68d587f1f`. Signatures: `protocol AppIntentTypeDefinition`.
- [items](https://developer.apple.com/documentation/appintentstesting/resolvedvaluequeryresult/items) - items is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `f2d0a480311c`. Signatures: `let items: DynamicPropertyPathCollection`.
- [init(typeIdentifier:value:)](https://developer.apple.com/documentation/appintentstesting/anyappenum/init(typeidentifier:value:)) - init(typeIdentifier:value:) is tracked as a symbol source for AppIntentsTesting. Use the linked source to verify availability, API shape, and intent-tests, entity-query-tests, annotations before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `10371f2e5a2d`. Signatures: `init(typeIdentifier: String, value: any LosslessStringConvertible)`.

## WWDC Corpus Notes

- [Validate your App Intents adoption with AppIntentsTesting](https://developer.apple.com/documentation/AppIntentsTesting/testing-your-app-intents-code) - Distilled local WWDC corpus note for Validate your App Intents adoption with AppIntentsTesting; use it for app-intents, testing implementation context without copying transcript prose. Source family: `wwdc`. Digest: `6e0b9a34ec5e`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
