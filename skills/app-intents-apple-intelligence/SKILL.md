---
name: app-intents-apple-intelligence
description: "App Intents Apple Intelligence workflows for Siri, Shortcuts, Spotlight, App Schemas, entity and query design, and discoverability across Apple Intelligence surfaces."
---

# App Intents + Apple Intelligence

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Designing Siri, Shortcuts, or Spotlight actions that expose app features through App Intents and Apple Intelligence surfaces.
- Reviewing App Entities, entity queries, App Schemas, and result displays before making app data discoverable outside the app.
- Choosing between a system App Schema and a custom AppIntent while planning donations, discovery, and semantic availability behavior.
- Auditing long-running, background, GPU, or model-backed work that might be triggered from an intent or shortcut.

## Required Source Reading

- Apple DocC App Intents collection, App Intents updates, getting started, common data types, and deprecated symbols topics.
- App Entities, entity query, App enums, App Shortcuts, App extension, and hardware interaction topics in the App Intents family.
- Apple Intelligence and Siri AI, App Schemas integration, Siri availability, Shortcuts discovery, and Spotlight integration topics.
- Donating app data and actions to the system, donations and discovery, and making app entities available in Spotlight topics.

## Workflow

1. Identify the requested system surfaces, target platforms, OS range, privacy boundary, and whether each intent is meant for Siri, Shortcuts, Spotlight, Controls, or an app-only path.
2. Inventory the user-visible app nouns, identifiers, relationships, actions, side effects, and display needs before choosing AppEntity, EntityQuery, AppEnum, or AppIntent shapes.
3. Prefer an App Schema when the user task maps to a system domain; use a custom intent only when the app model or action does not fit the schema contract.
4. Define entity lookup, disambiguation, result summaries, and confirmation flows so Siri and Shortcuts can explain what will happen before side effects run.
5. Plan donations, phrases, shortcut metadata, Spotlight indexing, and discovery hooks as a release surface, then gate them by semantic availability and OS availability.
6. Keep long-running work resumable and cancellable; move heavy GPU, model, sync, or media processing to background-capable services and return progress or launch handoff intents.
7. Review privacy, authorization, and data minimization for every donated action, searchable entity, and system-visible result before widening discovery.

## Verification

- Run the app and intent extension builds for every supported platform and confirm availability annotations compile under the minimum OS versions.
- Use AppIntentsTesting to validate IntentDefinitions, entity query resolution, disambiguation cases, resolved results, and side-effect confirmation behavior.
- Exercise representative Siri phrases, Shortcuts actions, donated suggestions, and Spotlight entity results on devices or simulators with clean and upgraded app data.
- Profile intent launch, parameter resolution, and result rendering; separately profile any background, GPU, model, sync, or media job triggered by the intent.
- Verify privacy prompts, authorization failures, deleted entities, stale donations, and no-network states produce clear fallbacks without exposing private data.

## Anti-Patterns

- Publishing every internal command as a custom AppIntent instead of designing user-facing actions and App Entities around real tasks.
- Copying Apple sample code or WWDC transcript prose into the repo rather than linking source topics and writing original implementation guidance.
- Running heavy GPU, model, media, or sync work during Siri parameter resolution and making the user wait for an interactive intent to finish.
- Treating donations and discovery as one-time setup, then forgetting to update or delete donated actions when user data, permissions, or app state changes.
- Exposing unavailable or partially configured actions in Siri, Shortcuts, or Spotlight without semantic availability gates and clear fallback behavior.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
