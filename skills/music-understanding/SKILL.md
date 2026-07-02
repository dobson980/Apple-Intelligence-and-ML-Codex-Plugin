---
name: music-understanding
description: "Music Understanding workflows for sessions, analysis types, beat, key, tempo, loudness, instrument results, and audio provider patterns."
---

# Music Understanding

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Build an app feature that analyzes an AVAsset or audio provider with MusicUnderstandingSession before presenting tempo, key, beat, loudness, or instrument cues.
- Review a media workflow that needs targeted analysis for only the signals the UI, search index, export pipeline, or accessibility feature actually consumes.
- Design streaming or progressive loudness displays where analysis updates should arrive without blocking playback, scrubbing, timeline editing, or export controls.
- Map beat, key, tempo, structure, loudness, and instrument activity into typed app models for music creation, media browsing, visualization, or sync features.

## Required Source Reading

- MusicUnderstanding DocC collection and MusicUnderstandingSession symbol topics for current availability, session lifecycle, cancellation, and result sequence behavior.
- AVFoundation AVAsset and audio provider setup topics for asset loading, file lifetimes, permissions, timing, background execution, and unsupported media formats.
- MusicUnderstanding result topics for RhythmResult, KeyResult, PaceResult, LoudnessResult, InstrumentActivityResult, StructureResult, TimedValue, and RangedValue.
- Music Understanding WWDC session summary and media visualization article topics for app-facing analysis patterns, using only distilled notes and original wording.

## Workflow

1. Define the product question first: decide whether the feature needs tempo, key, beat grid, loudness envelope, instrument activity, structure, or a smaller targeted subset.
2. Prepare the AVAsset or audio provider behind a narrow adapter that validates duration, sample access, permissions, background eligibility, and stable source identity.
3. Create a MusicUnderstandingSession with the smallest useful analysis type set, then keep session ownership outside transient view state so cancellation is deliberate.
4. Collect beat, key, tempo, loudness, instrument, and structure results into domain models that preserve timestamps, ranges, confidence, and source asset metadata.
5. For loudness-driven UI, consume streaming loudness updates progressively and coalesce them for display so playback controls remain responsive under long assets.
6. Handle cancellation, MusicUnderstanding errors, unsupported assets, and partial results as first-class states that the media app can retry, cache, or explain.
7. Cache completed analysis by asset identity and relevant analysis options, then invalidate when the source file, analysis target, or OS availability changes.

## Verification

- Run unit tests for the AVAsset or provider adapter with local files, unavailable files, short clips, long tracks, unsupported formats, and permission-denied inputs.
- Run integration analysis on controlled audio fixtures with known tempo, key, beat spacing, loudness changes, and instrument activity, then compare tolerances rather than exact perfection.
- Exercise streaming loudness while playing, pausing, scrubbing, and dismissing the view to confirm cancellation, throttling, and UI responsiveness under long audio.
- Profile representative tracks with Instruments or XCTest metrics to catch CPU, memory, and main-thread work before analysis runs in a user-facing media workflow.
- Validate cache invalidation by changing the source asset, requested analysis set, trim range assumptions, and OS availability gates, then confirm stale results are not reused.

## Anti-Patterns

- Running every MusicUnderstanding analysis type by default when the feature needs only one or two signals.
- Blocking playback, scrubbing, timeline scrolling, or export progress until full-track analysis has completed.
- Treating beat, key, tempo, loudness, or instrument results as absolute truth without confidence handling or user correction paths.
- Starting analysis directly from SwiftUI view lifecycle events without stable ownership, cancellation, or duplicate-work protection.
- Copying Apple documentation prose, raw WWDC transcript text, Apple images, or large Apple sample code blocks into public repo playbooks or examples.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
