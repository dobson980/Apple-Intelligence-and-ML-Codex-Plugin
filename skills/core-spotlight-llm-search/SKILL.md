---
name: core-spotlight-llm-search
description: "Core Spotlight LLM search workflows for making indexed app content available to Foundation Models and designing search tools for grounded answers."
---

# Core Spotlight LLM Search

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Making searchable app indexes available to Foundation Models so generated answers can be grounded in app-owned Core Spotlight content.
- Designing a privacy-safe SpotlightSearchTool or retrieval tool that searches app content without exposing private data beyond the user's authorization.
- Reviewing ranking, fallback, freshness, deletion, and explanation behavior for LLM-backed search answers before exposing them to users.
- Auditing Core Spotlight indexing schemas, stable identifiers, SearchPipelineData, and result tables that feed model tool calls.

## Required Source Reading

- Apple DocC Core Spotlight collection and searchable item, attribute set, domain identifier, deletion, and indexing source topics.
- Spotlight search tool collection group, SpotlightSearchTool, SpotlightSearchTool.Configuration, CoreSpotlightSource, and SearchSource topics.
- Making your indexed content available to Foundation Models and related Foundation Models tool-calling and safety source topics.
- SearchPipelineData, SearchPipelineDataType, SearchResultsTable, SearchTextResult, ScoredSearchableItem, SearchCount, and FileSource topics.

## Workflow

1. Inventory app-owned content, user permissions, privacy domains, freshness requirements, deletion rules, and which indexed fields may be used for grounding.
2. Design Core Spotlight identifiers, domain boundaries, attribute sets, display metadata, and reindexing triggers before connecting the index to any model workflow.
3. Build a retrieval tool with query normalization, domain filtering, result limits, timeout behavior, and explicit handling for empty, stale, or low-confidence results.
4. Connect Foundation Models to the retrieval tool with instructions that require grounded answers, cited app entities, and fallback behavior when search evidence is insufficient.
5. Define ranking behavior using scored searchable items, source types, freshness, and app-specific signals, then document how ties and conflicts are resolved.
6. Implement deletion, permission revocation, and reindexing paths so model grounding cannot retrieve content the user removed or can no longer access.
7. Validate answer quality, privacy, latency, and fallback behavior with synthetic fixtures before enabling the feature on real user indexes.

## Verification

- Run index lifecycle tests for create, update, delete, permission revocation, domain filtering, and app navigation from indexed identifiers.
- Run retrieval integration tests with synthetic Core Spotlight fixtures covering exact match, semantic match, no match, stale data, and conflicting results.
- Evaluate Foundation Models answers against returned search evidence and confirm the model declines, asks for clarification, or falls back when evidence is insufficient.
- Profile query latency, result count limits, memory use, and timeout behavior for cold indexes, large indexes, and filtered permission scopes.
- Audit logs, fixtures, generated reports, and repository artifacts to ensure no private content, raw Apple docs, WWDC transcript text, or Apple sample code is stored.

## Anti-Patterns

- Indexing secrets, raw private documents, or full content fields when a smaller metadata and identifier set would support safe retrieval.
- Letting the language model decide whether the user is allowed to see a result instead of enforcing permissions before tool results are returned.
- Answering from model prior knowledge when Core Spotlight returns no evidence, stale evidence, or evidence outside the user's authorized scope.
- Treating ranking as whatever order the index returns and never defining freshness, source priority, tie-breaking, or fallback behavior.
- Forgetting to delete or reindex items after user data changes, which can ground answers in removed, stale, or unauthorized content.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
