# Core Spotlight LLM Search Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 2 assigned topics

## Implementation Playbook

### Use stable index identifiers always

Every searchable item needs a durable identifier and domain policy that match app navigation, deletion, and permission revocation. Index churn makes grounding unreliable and hard to audit.

### Index fields for retrieval purpose safely

Choose attribute fields that support ranking, filtering, summaries, and safe citations. Do not index private full text just because it improves recall if a smaller metadata set is enough.

### Keep retrieval tools permission aware

A SpotlightSearchTool wrapper should enforce app permissions, user scope, result limits, and timeouts before results reach a model session. The model should not be the access-control layer.

### Ground answers with visible evidence

Model responses should point back to returned app entities, snippets, or result rows and decline or ask for refinement when search evidence is missing. Avoid unsupported synthesis from memory.

### Define fallback before model launch

Specify what happens for zero results, stale results, conflicting results, denied permissions, tool timeout, and model uncertainty. Fallbacks should protect trust more than they maximize answer volume.

### Make freshness and deletion testable

Treat reindexing, updates, and deletes as first-class workflows with observable checkpoints. A stale Core Spotlight index can become a privacy and correctness bug once it grounds model output.

### Expose pipeline diagnostics safely without content

Log query class, source, counts, latency, and fallback reason without storing raw private content. These diagnostics are enough to debug ranking and grounding while staying public-repo-safe.

## Workflow

1. Inventory app-owned content, user permissions, privacy domains, freshness requirements, deletion rules, and which indexed fields may be used for grounding.
2. Design Core Spotlight identifiers, domain boundaries, attribute sets, display metadata, and reindexing triggers before connecting the index to any model workflow.
3. Build a retrieval tool with query normalization, domain filtering, result limits, timeout behavior, and explicit handling for empty, stale, or low-confidence results.
4. Connect Foundation Models to the retrieval tool with instructions that require grounded answers, cited app entities, and fallback behavior when search evidence is insufficient.
5. Define ranking behavior using scored searchable items, source types, freshness, and app-specific signals, then document how ties and conflicts are resolved.
6. Implement deletion, permission revocation, and reindexing paths so model grounding cannot retrieve content the user removed or can no longer access.
7. Validate answer quality, privacy, latency, and fallback behavior with synthetic fixtures before enabling the feature on real user indexes.

## Verification Matrix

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
- Copying Apple documentation, WWDC transcript prose, or sample code into public playbooks instead of citing source families and writing original guidance.

## Source Reading Checklist

- Apple DocC Core Spotlight collection and searchable item, attribute set, domain identifier, deletion, and indexing source topics.
- Spotlight search tool collection group, SpotlightSearchTool, SpotlightSearchTool.Configuration, CoreSpotlightSource, and SearchSource topics.
- Making your indexed content available to Foundation Models and related Foundation Models tool-calling and safety source topics.
- SearchPipelineData, SearchPipelineDataType, SearchResultsTable, SearchTextResult, ScoredSearchableItem, SearchCount, and FileSource topics.
- WWDC corpus note for LLM search using Core Spotlight and Core Spotlight privacy, ranking, and grounding source families.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.

- [Spotlight search tool](https://developer.apple.com/documentation/CoreSpotlight/Spotlight-search-tool) - Spotlight search tool is tracked as a collectionGroup source for Core Spotlight LLM Search. Use the linked source to verify availability, API shape, and core-spotlight, llm-grounding, search-tool before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `caf9b1b70e07`.
- [Making your indexed content available to Foundation Models](https://developer.apple.com/documentation/CoreSpotlight/making-your-indexed-content-available-to-foundation-models) - Making your indexed content available to Foundation Models is tracked as a article source for Core Spotlight LLM Search. Use the linked source to verify availability, API shape, and core-spotlight, indexed-content, foundation-models before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `9ef69c31a865`.

## WWDC Corpus Notes

- [LLM search using Core Spotlight](https://developer.apple.com/documentation/CoreSpotlight/Spotlight-search-tool) - Distilled local WWDC corpus note for LLM search using Core Spotlight; use it for core-spotlight, search implementation context without copying transcript prose. Source family: `wwdc`. Digest: `e1d39d1fb444`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
