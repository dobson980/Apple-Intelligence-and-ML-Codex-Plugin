# Music Understanding Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 65 assigned topics
- `wwdc`: 1 assigned topics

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

- [Music Understanding](https://developer.apple.com/documentation/musicunderstanding) - Music Understanding: Analyze audio content and extract music information. Source sections include Essentials, Audio analysis, Content results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `2849c23d6ec607d81353d9564d061bcbed3729517a6830c67a5ee645b5e43fab`.
- [MusicUnderstandingSession.RangedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue) - MusicUnderstandingSession.RangedValue: A structure that pairs a value over a time range. Source sections include Getting the time range, Getting the value, Initializers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `fc1d3d2312e47cbcfa3619138a5fbc4a6c9630bf573d860d880b05addbb87384`. Signatures: `struct RangedValue`.
- [PaceResult](https://developer.apple.com/documentation/musicunderstanding/paceresult) - PaceResult: A pace analysis results for the song. Source sections include Getting the range. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `29b1923a8c389d6cea344b270416022ad70509f7393536e49e1884f7e681c0d9`. Signatures: `struct PaceResult`.
- [MusicUnderstandingSession.SessionResult](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/sessionresult) - MusicUnderstandingSession.SessionResult: The aggregated results for all analysis types that a music understanding session performs. Source sections include Getting music understanding session results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `035f03f0ef214113061bbbac3976b767c0f114a1f395b957458f582124482414`. Signatures: `struct SessionResult`.
- [LoudnessResult](https://developer.apple.com/documentation/musicunderstanding/loudnessresult) - LoudnessResult: A structure that contains perceptual loudness measurements for a song, including integrated, momentary, short-term, and peak values. Source sections include Getting loudness results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `56dd4d9835f2bffeb8e565a4633a4d0270f6586f18cf66a305ac37b91843338a`. Signatures: `struct LoudnessResult`.
- [AnalysisType](https://developer.apple.com/documentation/musicunderstanding/analysistype) - AnalysisType: The analysis type for each session. Source sections include Types of analysis. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `1fabad22b2e8303566c41ee5362d1b3f80fad06234a187274bedb358fd11f9c6`. Signatures: `struct AnalysisType`.
- [InstrumentActivityResult](https://developer.apple.com/documentation/musicunderstanding/instrumentactivityresult) - InstrumentActivityResult: A structure containing the activity levels and detected time ranges for instruments in a song. Source sections include Structures, Instance Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `17e76ad05ed8d3f3890e778a21a07c21e814890b13fb559f46839123a428496b`. Signatures: `struct InstrumentActivityResult`.
- [RhythmResult](https://developer.apple.com/documentation/musicunderstanding/rhythmresult) - RhythmResult: A structure that describes a song’s rhythm results in terms of beats, bars, and beats per minute (BPM). Source sections include Types of rhythm results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `f7c8cba9da0f696dc2f23860c382dcbdeae133a2d7d49a17d68a2051b1fbe633`. Signatures: `struct RhythmResult`.
- [MusicUnderstandingSession.TimedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/timedvalue) - MusicUnderstandingSession.TimedValue: A structure that pairs a value with a time. Source sections include Getting the time, Getting the value, Initializers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `eaab2a1b445410de7c01f05b41b85df2ceec1323098deddad9b1d2e1faa8b026`. Signatures: `struct TimedValue`.
- [loudnessResults](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/loudnessresults) - loudnessResults: An async sequence that yields loudness analysis results as they become available. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `fd8fc07eff6a630a80c1a1c7b31f26550816e90beb8491386f969b5f7f735a98`. Signatures: `var loudnessResults: some Sendable & AsyncSequence<LoudnessResult, any Error>`.
- [KeyResult](https://developer.apple.com/documentation/musicunderstanding/keyresult) - KeyResult: A value describing the musical key detected over a time range. Source sections include Getting key result ranges, Getting the mode of the musical key, Getting the notes of a key. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `3bc28076ef48fd6f53b1e5856abf27da925c94d11e93e160c15635884a2256a5`. Signatures: `struct KeyResult`.
- [cancel()](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/cancel()) - cancel(): Cancels any ongoing analysis. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `01f2fd1353ca3b0746133ce4849bc0f6d02c55a59a242b6dfd3284a08a371ffc`. Signatures: `func cancel() async`.
- [MusicUnderstandingSession](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession) - MusicUnderstandingSession: An object that performs music analysis on an audio source and provides the results. Source sections include Creating a session, Performing an analysis, Getting analysis results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `d991eb45eb93a6574ffe130aaef21a5c16e6dc6a17c2b6a17efc18a1bc765fe4`.
- [MusicUnderstandingError](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingerror) - MusicUnderstandingError: An error that occurs during a music understanding session. Source sections include Types of error cases. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `e172c8ae472d64d7dcbe204a2372b29e9f5fdf6e1c75b251dcff48df0e07e65f`. Signatures: `enum MusicUnderstandingError`.
- [StructureResult](https://developer.apple.com/documentation/musicunderstanding/structureresult) - StructureResult: A song’s structural boundary information, including sections, segments, and phrases. Source sections include Instance Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `49f26a8d152338da064a5c923cf47c90abe7a14e0936eb6a332ef720b3a8ac06`. Signatures: `struct StructureResult`.
- [Creating visuals with Music Understanding analysis results](https://developer.apple.com/documentation/musicunderstanding/create-visuals-using-musicunderstanding-analysis-results) - Creating visuals with Music Understanding analysis results: Create a multiplatform app that presents analysis results from the Music Understanding framework. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, Xcode. Availability evidence: `beta-mentioned`. Hash: `b32a03a8c98448b9ba9b5a8a188d659fb015838bba29d2f842fb3661e3f2ac56`.
- [value](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue/value) - value: The value associated with the time range. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `bce2f57cfc643c9bbe4d82f86a9b4f3c10d0cf7c6b5bf7b17dae9fe018dbb576`. Signatures: `let value: Value`.
- [encode(to:)](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue/encode(to:)) - encode(to:): Encodes the ranged value into the given encoder. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `aed0b467f9b8f5592a0e662b435a87796fe93eabf99a6307511d06331e4c313f`. Signatures: `func encode(to: any Encoder) throws`.

## WWDC Corpus Notes

- [Meet the Music Understanding framework](https://developer.apple.com/videos/play/wwdc2026/253/) - Meet the Music Understanding framework: public-safe WWDC distillation uses fixture MusicUnderstanding analysis request with bounded audio provider input, expected result analysis returns requested music signals or unavailable response, and fallback assertion unsupported audio input returns an unavailable analysis result. Source family: `wwdc`. Digest: `b380889a9b26bd45e7943fac80bd2d0a9a17ae0533b91df6911d2eea598a5221`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
