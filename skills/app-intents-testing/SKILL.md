---
name: app-intents-testing
description: "AppIntentsTesting workflows for intent definitions, entity and query validation, annotations, resolved-result checks, and regression coverage."
---

# AppIntentsTesting

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Adding AppIntentsTesting coverage for new or changed App Intents before exposing them through Siri, Shortcuts, Spotlight, or Visual Intelligence.
- Validating IntentDefinitions, entity queries, resolved values, resolved results, annotations, and parameter metadata in repeatable tests.
- Creating fixture-backed test-only intents or intermediate types that let intent behavior be verified without hitting production stores.
- Building regression coverage for Siri and Spotlight discovery after changing App Entities, App Schemas, donations, or result display contracts.

## Required Source Reading

- Apple DocC AppIntentsTesting collection and Testing your App Intents code topics for supported test APIs and availability.
- IntentDefinitions, AnyAppIntent, AppIntentTypeDefinition, AnyAppEnum, and IntentValuePropertiesCallable symbol topics.
- ResolvedValueQueryResult, ResolvedIntentResult, AnyEntityQuery, AnyAppEntity, and AnyTransientAppEntity symbol topics.
- ViewAnnotation, DynamicPropertyPath, DynamicPropertyPathCollection, and annotation-related intermediate type topics.

## Workflow

1. Load the app or intent module definitions and enumerate public intents, schemas, entities, enums, parameters, annotations, and result types that form the system contract.
2. Build a test matrix that covers happy paths, ambiguous input, missing entities, permission failure, deleted data, unavailable surfaces, and localized display values.
3. Create fixture stores and test-only intents or intermediate types so tests use realistic app nouns without depending on production databases or live services.
4. Validate entity queries by identifier, search text, synonyms, suggested results, and empty result behavior before testing intent execution.
5. Assert resolved values, ResolvedValueQueryResult, ResolvedIntentResult, annotations, and result displays at the same boundary Siri or Shortcuts will consume.
6. Add regression checks for Siri phrases, Shortcuts metadata, Spotlight entity exposure, donations, and Visual Intelligence handoffs when those surfaces use the intent.
7. Keep tests public-repo-safe by using synthetic fixtures, original examples, and source topic names instead of copied Apple samples or transcript text.

## Verification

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

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
