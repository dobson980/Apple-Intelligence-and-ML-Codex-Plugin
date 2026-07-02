---
name: foundation-models
description: "Foundation Models workflows for Apple Intelligence sessions, prompts, guided generation, Generable types, tools, multimodal input, dynamic profiles, Private Cloud Compute, custom providers, context, safety, and performance."
---

# Foundation Models

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Design a Swift feature that uses LanguageModelSession with explicit prompts, transcript policy, and a context-window budget.
- Review guided generation that uses @Generable, schemas, or generated content before structured output drives app state.
- Choose among on-device Foundation Models, Private Cloud Compute, or a custom provider for a privacy-sensitive workflow.
- Add multimodal image inputs, dynamic profiles, feedback logging, or Instruments profiling to an Apple Intelligence experience.

## Required Source Reading

- Foundation Models collection topics: verify LanguageModelSession, Instructions, transcripts, context-window management, and availability notes.
- Guided-generation topics: verify @Generable, ConvertibleToGeneratedContent, generated content schemas, constraints, and output safety.
- Tool and agentic app topics: verify tool-call lifecycle, LanguageModelExecutor, generation channels, and side-effect boundaries.
- WWDC Foundation Models topics: verify dynamic instructions, profiles, multimodal image attachments, custom providers, and profiling themes.

## Workflow

1. Identify the target OS, SDK, device class, entitlement assumptions, privacy boundary, latency budget, and test surface before choosing APIs.
2. Define the LanguageModelSession boundary around one user task, with stable instructions, prompt inputs, transcript retention, and reset rules.
3. Budget the context window by accounting for user input, prior turns, retrieved facts, tool results, image attachments, and schema overhead.
4. Choose free-form generation, guided generation, or tool use based on the downstream consumer and the cost of malformed output.
5. Model guided generation with small @Generable types or schemas, explicit optional fields, and app-side validation before state changes.
6. Define tools as narrow capabilities with typed inputs, authorization checks, dry-run behavior where useful, and auditable failure paths.
7. Select dynamic profiles and instructions only from observable app context, then document fallback behavior when capabilities are absent.

## Verification

- Build with the target SDK and verify all Foundation Models symbols, availability checks, and fallback paths compile for the supported OS range.
- Run prompt fixtures for happy path, refusal or safety path, long transcript, missing capability, and malformed guided-generation output.
- Unit test @Generable or schema decoding with missing fields, extra fields, boundary values, and app-side validation failures.
- Exercise tool calls with invalid arguments, denied authorization, cancellation, repeated invocation, and side-effect confirmation flows.
- Test context-window behavior by replaying long sessions, summarization boundaries, large tool outputs, and multimodal image attachments.

## Anti-Patterns

- Letting a LanguageModelSession accumulate unbounded transcripts until old context silently degrades quality or leaks unrelated user intent.
- Treating guided generation schema conformance as proof that the generated value is true, authorized, or safe to store.
- Executing tool calls directly from model output without argument validation, user authorization, rate limits, or recovery paths.
- Hiding the difference between on-device execution, Private Cloud Compute, and custom providers behind one undocumented code path.
- Using dynamic profiles as privilege switches that can be selected by untrusted prompt text instead of trusted application state.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
