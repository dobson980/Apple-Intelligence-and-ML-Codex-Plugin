---
name: apple-ai-safety-security
description: "Apple AI safety and security workflows for prompt and tool risks, confirmations, side effects, privacy boundaries, Private Cloud Compute, on-device decisions, and provider choices."
---

# Apple AI Safety Security

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Add tool calling, App Intent execution, file access, messaging, payments, search, or other side-effecting actions to an Apple AI or Foundation Models feature.
- Review prompt-injection risk in apps that ground model output on user documents, indexed content, web results, images, email, notes, calendar data, or media metadata.
- Choose and document data boundaries among on-device execution, Private Cloud Compute, custom providers, app servers, and third-party services.
- Harden agentic features before release by testing confirmations, user-data handling, tool authority, audit logs, App Intent safety, and recovery from unsafe outputs.

## Required Source Reading

- Foundation Models sessions, tools, providers, guided generation, and Private Cloud Compute topics for current execution boundaries and model interaction contracts.
- Apple security and WWDC agentic-feature mitigation topics for prompt injection, tool risks, side effects, user confirmation, and secure app architecture.
- App Intents and App Intents Testing topics for action exposure, entity resolution, system invocation, parameter validation, and repeatable safety tests.
- Apple privacy, permission, and user-data handling source families for sensitive data minimization, consent, logging limits, and reviewable storage decisions.

## Workflow

1. Inventory assets before implementation: prompts, system instructions, user data, retrieved content, tools, App Intents, external providers, and every possible side effect.
2. Classify each model call by boundary: on-device, Private Cloud Compute, custom provider, app server, or third-party service, then document what data crosses that boundary.
3. Separate trusted developer instructions from untrusted user, web, indexed, image, or document content so prompt-injection attempts cannot redefine policies or tool rules.
4. Design tools with least privilege, typed schemas, read-only defaults, dry-run modes, idempotency where possible, and explicit authority checks before side effects.
5. Require user confirmation for irreversible, costly, private, externally visible, or safety-sensitive actions, and show the concrete effect rather than a vague approval prompt.
6. Minimize user data in prompts, tool payloads, logs, crash reports, and analytics; redact or hash identifiers unless the feature genuinely requires raw values.
7. Test App Intents and shortcuts with invalid entities, ambiguous parameters, unavailable state, repeated invocation, and attempts to smuggle instructions through content fields.

## Verification

- Run a prompt-injection test suite with malicious web pages, notes, files, image text, search results, and media metadata that try to override system instructions or call tools.
- Exercise every tool in dry-run, success, failure, timeout, duplicate request, denied permission, and malformed-parameter modes, then verify no unintended side effect occurred.
- UI-test confirmation flows for destructive, costly, externally visible, privacy-sensitive, and App Intent actions, including cancel paths and repeated invocations.
- Review prompts, tool payloads, logs, crash reports, analytics, and persistence for sensitive data leakage, unnecessary retention, and raw identifiers.
- Verify provider-boundary routing by forcing on-device unavailable states, Private Cloud Compute paths, custom-provider paths, and offline modes with expected disclosure and fallback behavior.

## Anti-Patterns

- Letting retrieved documents, website text, image text, or user content override developer instructions, tool policies, provider choice, or confirmation requirements.
- Allowing tools to send, delete, publish, purchase, message, schedule, or expose private data without a concrete user confirmation and auditable outcome.
- Treating on-device execution, Private Cloud Compute, custom providers, and app servers as interchangeable privacy boundaries.
- Logging full prompts, raw files, contact details, payment data, private images, or tool payloads when compact audit metadata would answer the review question.
- Publishing broad App Intent actions with vague names, weak parameter validation, hidden side effects, or no tests for shortcut and system-surface invocation.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
