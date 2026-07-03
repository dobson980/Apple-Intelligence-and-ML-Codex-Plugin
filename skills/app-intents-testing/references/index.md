# AppIntentsTesting Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 85 assigned topics
- `wwdc`: 1 assigned topics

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

- [App Intents Testing](https://developer.apple.com/documentation/appintentstesting) - App Intents Testing: Test your app intents, entities, queries, and integration with system features like Siri or Spotlight. Source sections include Essentials, Intents, entities, enums, and queries, Intent and query result verification. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `4c48430d6d319b12348c2a5e4ba51616bf6fda793ebf106141daf264e82dc10a`.
- [ResolvedValueQueryResult](https://developer.apple.com/documentation/appintentstesting/resolvedvaluequeryresult) - ResolvedValueQueryResult: The result of an intent value query. Source sections include Accessing query results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `2d656342992e9a8dc7519c38ed86b011aa24cb9dfa12104f8225de54c3b0d5e9`. Signatures: `struct ResolvedValueQueryResult`.
- [AnyAppEnum](https://developer.apple.com/documentation/appintentstesting/anyappenum) - AnyAppEnum: A type-erased representation of an app enumeration that provides dynamic enumeration value access. Source sections include Creating an enum, Converting enum values, Default Implementations. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `4a01b31906e84b3d2903ec3f47f2b22b892385cc8eb3bdb06c52c0e95e15b97f`. Signatures: `struct AnyAppEnum`.
- [IntentDefinitions](https://developer.apple.com/documentation/appintentstesting/intentdefinitions) - IntentDefinitions: A collection of definitions that catalog your app’s intents, enums, entities, and queries. Source sections include Creating an intent definition, Accessing app intents, Accessing app entities and queries. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `843e9c963c95d996fcd8bf8bca4af95c1981ab34f62d3c8eb573e31bf095a7af`. Signatures: `struct IntentDefinitions`.
- [IntentValuePropertiesCallable](https://developer.apple.com/documentation/appintentstesting/intentvaluepropertiescallable) - IntentValuePropertiesCallable: A callable wrapper that creates app intent instances from keyword arguments. Source sections include Instance Methods. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `1c1875b37c566c2da50857b3788f7cefb3d0b4f5b3de17e33bb7badf1c02e298`. Signatures: `struct IntentValuePropertiesCallable`.
- [AnyEntityQuery](https://developer.apple.com/documentation/appintentstesting/anyentityquery) - AnyEntityQuery: A type-erased, intermediate representation of your entity query for testing purposes. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `75d27181f10a9abbb3cf2125e4fd92144ae2121975b79896d14bd7d84e10a923`. Signatures: `struct AnyEntityQuery`.
- [ResolvedIntentResult](https://developer.apple.com/documentation/appintentstesting/resolvedintentresult) - ResolvedIntentResult: A type-safe result from performing an app intent. Source sections include Supporting types, Subscripts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `d293c90f214cb2239ccb2e8f5cea869c9e594c29fdd25affaa53b52772c2d9f6`. Signatures: `struct ResolvedIntentResult`.
- [ViewAnnotation](https://developer.apple.com/documentation/appintentstesting/viewannotation) - ViewAnnotation: The onscreen context you provide to the system by annotating a view with an app entity. Source sections include Accessing onscreen context. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `f65e00bbbb9f1b2486a1bbaf3fba4b6c98f293d637a37f1831bdb6fc9ce89f48`. Signatures: `struct ViewAnnotation`.
- [AnyAppEntity](https://developer.apple.com/documentation/appintentstesting/anyappentity) - AnyAppEntity: A type-erased, intermediate representation of your app entity for testing purposes. Source sections include Identifying the entity, Instance Methods, Subscripts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `c459e9ae862e3810d3c10c345533d96a8f25577bdf1098acd38b109a53dc5b69`. Signatures: `struct AnyAppEntity`.
- [Testing your App Intents code](https://developer.apple.com/documentation/appintentstesting/testing-your-app-intents-code) - Testing your App Intents code: Evaluate intents, entities, and queries, and verify your integration with system features like Spotlight and Siri. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `f0985731687d5f2c45faecea4c890ed3a23aa3ff45cfcd2ff5321ec76a974895`.
- [DynamicPropertyPathCollection](https://developer.apple.com/documentation/appintentstesting/dynamicpropertypathcollection) - DynamicPropertyPathCollection: Indexed result items from an intent value query. Source sections include Instance Properties, Subscripts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `3c894ce1cbd8cca696c18f521d060f2c928bbcd917a966aa37f16c49799756d1`. Signatures: `struct DynamicPropertyPathCollection`.
- [AnyTransientAppEntity](https://developer.apple.com/documentation/appintentstesting/anytransientappentity) - AnyTransientAppEntity: A type-erased representation of a transient app entity that provides dynamic property access. Source sections include Identifying the entity type, Instance Methods, Subscripts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `b49557f112f3d7304f0c5605b26a5df809761d9bbb44544a24e8a584d7b2e347`. Signatures: `struct AnyTransientAppEntity`.
- [DynamicPropertyPath](https://developer.apple.com/documentation/appintentstesting/dynamicpropertypath) - DynamicPropertyPath: A type-safe, dynamic path to access nested intent values. Source sections include Instance Methods, Subscripts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `a9c2ee3233feace62f3281d5aec1ad3442d23a0e7222d5dd6c674e5024ffcebb`. Signatures: `struct DynamicPropertyPath`.
- [AnyAppIntent](https://developer.apple.com/documentation/appintentstesting/anyappintent) - AnyAppIntent: A type-erased, intermediate representation of an app intent for testing purposes. Source sections include Identifying the intent, Performing the intent, Subscripts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `d8e53680391a3daeb48f96fa059e0b8d8c4af908425c626820d71fb63085d62c`. Signatures: `struct AnyAppIntent`.
- [AppIntentTypeDefinition](https://developer.apple.com/documentation/appintentstesting/appintenttypedefinition) - AppIntentTypeDefinition: A protocol that associates a definition type with its corresponding instance type. Source sections include Associated Types, Instance Methods. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `7a20eb30ba405fe929d87bcd29432b8a9eca38b9503f9fb156296cc3ce91d55b`. Signatures: `protocol AppIntentTypeDefinition`.
- [items](https://developer.apple.com/documentation/appintentstesting/resolvedvaluequeryresult/items) - items: The results that the query returns. Availability: Beta availability is mentioned, but no platform version is published in the captured source. Limitation evidence: `beta-without-version`. Hash: `d49d1ec5b79304498d9a1dab1d1c42d778aa571249a9b06592e00248d8220418`. Signatures: `let items: DynamicPropertyPathCollection`.
- [init(typeIdentifier:value:)](https://developer.apple.com/documentation/appintentstesting/anyappenum/init(typeidentifier:value:)) - init(typeIdentifier:value:): Creates an enumeration with a typed raw value. Availability: Beta availability is mentioned, but no platform version is published in the captured source. Limitation evidence: `beta-without-version`. Hash: `45d467d3ea1c7639119b27c8d6ac1d8e48322b682859459de3b7eaa288422034`. Signatures: `init(typeIdentifier: String, value: any LosslessStringConvertible)`.
- [as(_:)](https://developer.apple.com/documentation/appintentstesting/anyappenum/as(_:)) - as(_:): Casts the raw value to the specified type. Availability: Beta availability is mentioned, but no platform version is published in the captured source. Limitation evidence: `beta-without-version`. Hash: `b93c51658d010d25443f6c572f6bf41d4e699d3d3666730c17f7cba549e26470`. Signatures: `func `as`<T>(T.Type) throws -> T`.

## WWDC Corpus Notes

- [Validate your App Intents adoption with AppIntentsTesting](https://developer.apple.com/videos/play/wwdc2026/295/) - Validate your App Intents adoption with AppIntentsTesting: public-safe WWDC distillation uses fixture AppIntent test case with resolved entity and parameter fixtures, expected result intent validation reports resolved output or explicit failure details, and fallback assertion missing entity fixtures fail without invoking app side effects. Source family: `wwdc`. Digest: `5472345481e57a603c476aaf8de1c96f0a7cfd4910f1f2a37ae61cfdd06b566f`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
