---
name: visual-intelligence
description: "Visual Intelligence workflows for semantic content search, IntentValueQuery, cross-platform image search, App Intents entities, and system-store integrations."
---

# Visual Intelligence

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Integrating an app with Visual Intelligence so captured, selected, or system-provided visual context can find app-owned results.
- Designing semantic content search with IntentValueQuery, SemanticContentDescriptor, VisualSearchResult, App Entities, and OpenIntent navigation.
- Reviewing iOS, iPadOS, and macOS differences for Visual Intelligence entry points, permissions, result display, and app handoff behavior.
- Connecting Visual Intelligence to system-store or app-store data while preserving privacy, freshness, ranking, and bounded search behavior.

## Required Source Reading

- Apple DocC Visual Intelligence collection, Visual Intelligence updates, and Integrating your app with visual intelligence topics.
- SemanticContentDescriptor, VisualSearchResult, semantic content search, IntentValueQuery, and image search symbol or article topics.
- App Intents, Creating your first app intent, Adopting App Intents to support system experiences, and OpenIntent source topics.
- Platform availability notes for iOS, iPadOS, macOS, and any system-store integration topics used by the target app.

## Workflow

1. Identify the visual entry point, input type, platform, permission state, system-store boundary, and user task before designing the semantic search contract.
2. Define the SemanticContentDescriptor fields, app entity result type, display summary, ranking signals, and privacy filters before implementing IntentValueQuery.
3. Implement bounded IntentValueQuery behavior that can search by semantic cues, text, identifiers, and app metadata without scanning unbounded private stores.
4. Map VisualSearchResult values to App Entities and OpenIntent destinations so the system result can open the exact app screen or action the user expects.
5. Handle iOS, iPadOS, and macOS differences explicitly, including unsupported entry points, permission prompts, result presentation, and fallback navigation.
6. Integrate system-store data only through permitted identifiers and minimal metadata, then define freshness, deletion, and revocation behavior for indexed results.
7. Validate relevance, latency, privacy, and no-result behavior before broadening search scope or adding richer visual descriptors.

## Verification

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

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
