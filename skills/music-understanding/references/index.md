# Music Understanding Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 66 assigned topics

## Implementation Playbook

### Scope MusicUnderstandingSession to feature intent

Start from the specific media behavior, not the framework menu. A clip browser may need tempo and loudness, while a notation aid may need beat timing and key. Targeted analysis reduces work and makes result review easier.

### Wrap AVAsset and provider setup behind adapters

Keep asset loading, URL lifetime checks, security-scoped access, duration reads, and audio-provider construction in a small service. UI code should request analysis by asset identity rather than opening media files directly.

### Represent timed and ranged music signals explicitly

Store timed values and ranged values with their timebase, confidence, and originating analysis type. Avoid flattening beat, key, loudness, and instrument activity into plain labels that cannot drive timelines.

### Stream loudness without blocking the playback path

Treat streaming loudness as a producer feeding a bounded UI model. Throttle display updates, preserve cancellation, and keep analysis work separate from the audio engine or player that users are controlling.

### Separate analysis cache from live media state

Persist completed results by stable asset fingerprint and analysis options, not by the current player item. Playback position, trim ranges, and edits can reference the cache without forcing reanalysis on every interaction.

### Gate results by availability and confidence

Expose result confidence, platform availability, and partial-result status to downstream features. For user-facing claims such as key or instrument activity, design review states and fallback language for uncertain output.

## Workflow

1. Define the product question first: decide whether the feature needs tempo, key, beat grid, loudness envelope, instrument activity, structure, or a smaller targeted subset.
2. Prepare the AVAsset or audio provider behind a narrow adapter that validates duration, sample access, permissions, background eligibility, and stable source identity.
3. Create a MusicUnderstandingSession with the smallest useful analysis type set, then keep session ownership outside transient view state so cancellation is deliberate.
4. Collect beat, key, tempo, loudness, instrument, and structure results into domain models that preserve timestamps, ranges, confidence, and source asset metadata.
5. For loudness-driven UI, consume streaming loudness updates progressively and coalesce them for display so playback controls remain responsive under long assets.
6. Handle cancellation, MusicUnderstanding errors, unsupported assets, and partial results as first-class states that the media app can retry, cache, or explain.
7. Cache completed analysis by asset identity and relevant analysis options, then invalidate when the source file, analysis target, or OS availability changes.

## Verification Matrix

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

## Source Reading Checklist

- MusicUnderstanding DocC collection and MusicUnderstandingSession symbol topics for current availability, session lifecycle, cancellation, and result sequence behavior.
- AVFoundation AVAsset and audio provider setup topics for asset loading, file lifetimes, permissions, timing, background execution, and unsupported media formats.
- MusicUnderstanding result topics for RhythmResult, KeyResult, PaceResult, LoudnessResult, InstrumentActivityResult, StructureResult, TimedValue, and RangedValue.
- Music Understanding WWDC session summary and media visualization article topics for app-facing analysis patterns, using only distilled notes and original wording.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 66 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Music Understanding](https://developer.apple.com/documentation/musicunderstanding) - Music Understanding: collection metadata for Music Understanding; tags audio-analysis, tempo. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Hash: `ca2d91272a18`.
- [MusicUnderstandingSession.RangedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue) - MusicUnderstandingSession.RangedValue: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `9fe524bfeb94`. Signatures: `struct RangedValue`.
- [PaceResult](https://developer.apple.com/documentation/musicunderstanding/paceresult) - PaceResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `0ae4f442e81f`. Signatures: `struct PaceResult`.
- [MusicUnderstandingSession.SessionResult](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/sessionresult) - MusicUnderstandingSession.SessionResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `795cdec53f41`. Signatures: `struct SessionResult`.
- [LoudnessResult](https://developer.apple.com/documentation/musicunderstanding/loudnessresult) - LoudnessResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `b831bccf1d59`. Signatures: `struct LoudnessResult`.
- [AnalysisType](https://developer.apple.com/documentation/musicunderstanding/analysistype) - AnalysisType: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `36383d45bb45`. Signatures: `struct AnalysisType`.
- [InstrumentActivityResult](https://developer.apple.com/documentation/musicunderstanding/instrumentactivityresult) - InstrumentActivityResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `42778b216e28`. Signatures: `struct InstrumentActivityResult`.
- [RhythmResult](https://developer.apple.com/documentation/musicunderstanding/rhythmresult) - RhythmResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `6aa3073d5997`. Signatures: `struct RhythmResult`.
- [MusicUnderstandingSession.TimedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/timedvalue) - MusicUnderstandingSession.TimedValue: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `7ee4f5055056`. Signatures: `struct TimedValue`.
- [loudnessResults](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/loudnessresults) - loudnessResults: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `0ef28f880d6e`. Signatures: `var loudnessResults: some Sendable & AsyncSequence<LoudnessResult, any Error>`.
- [KeyResult](https://developer.apple.com/documentation/musicunderstanding/keyresult) - KeyResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `ee0a0b4e4d56`. Signatures: `struct KeyResult`.
- [cancel()](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/cancel()) - cancel(): symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `d3070464bea1`. Signatures: `func cancel() async`.
- [MusicUnderstandingSession](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession) - MusicUnderstandingSession: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `e8b430f42720`.
- [MusicUnderstandingError](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingerror) - MusicUnderstandingError: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `07ed4c92cda8`.
- [StructureResult](https://developer.apple.com/documentation/musicunderstanding/structureresult) - StructureResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `d9dfe7896db5`. Signatures: `struct StructureResult`.
- [Creating visuals with Music Understanding analysis results](https://developer.apple.com/documentation/musicunderstanding/create-visuals-using-musicunderstanding-analysis-results) - Creating visuals with Music Understanding analysis re...: article metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `6c0761479be8`.
- [value](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue/value) - value: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `86e469202ee7`. Signatures: `let value: Value`.
- [encode(to:)](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue/encode(to:)) - encode(to:): symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `a3aff5f9d805`. Signatures: `func encode(to: any Encoder) throws`.

## WWDC Corpus Notes

- [Meet the Music Understanding framework](https://developer.apple.com/documentation/MusicUnderstanding/create-visuals-using-musicunderstanding-analysis-results) - Content-derived cues for Meet the Music Understanding framework: init session; import musicunderstanding; switch result; let url; let asset avurlasset. Use Meet the Music Understanding framework to plan audio, music work around init session, import musicunderstanding. Source family: `wwdc`. Digest: `de60113b98a8`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
