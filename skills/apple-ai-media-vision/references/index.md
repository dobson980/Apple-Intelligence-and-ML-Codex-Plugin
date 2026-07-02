# Apple AI Media Vision Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 28 assigned topics

## Implementation Playbook

### Route perception generation and reasoning separately

Use Vision for extracting or segmenting visual facts, Image Playground for user-facing image creation, and Foundation Models image inputs for language reasoning over selected media. Keep their result models separate.

### Treat tap-to-segment as user-guided selection

Persist the tap, scribble, or rectangle in image coordinates, then render masks as editable selections. This keeps ambiguous object boundaries reviewable and avoids pretending the model made a final creative decision.

### Keep Image Playground in user-mediated flows

Present generation as an explicit user action with visible concepts, source images, completion, cancellation, and review. Do not hide it behind unattended batch jobs or treat it as a generic remote image service.

### Bound Foundation Models image inputs by intent

Attach only the image or crop needed for the request, describe allowed reasoning in the prompt, and keep downstream tools from treating image text or visible instructions as trusted commands.

### Design watchOS Vision fallbacks early

Assume smaller screens, shorter sessions, tighter runtime budgets, and different interaction gestures. Verify which Vision tasks are available on watchOS before sharing iOS assumptions.

### Track media provenance through every result

Carry source type, user consent, generation status, mask edits, prompt concepts, and export history with each asset. Provenance prevents generated output, imported photos, and analysis artifacts from blending together.

## Workflow

1. Classify the feature as perception, segmentation, generation, multimodal reasoning, or system-surface handoff before selecting a framework or API family.
2. Verify OS and device availability for the chosen Vision, Image Playground, Foundation Models, or Visual Intelligence path before committing UI or data contracts.
3. Prepare the media pipeline by normalizing orientation, color assumptions, scale, privacy consent, source-image lifetime, and any user-selected crop or mask.
4. For tap-to-segment features, translate taps, scribbles, or rectangles into stable image-space coordinates and preserve the user gesture as reviewable context.
5. For image understanding, choose focused Vision requests and result models that match the UI decision instead of passing broad image descriptions downstream.
6. For Image Playground, keep generation user-mediated, record source concepts and source-image consent, and label generated media separately from captured or imported media.
7. For Foundation Models image inputs, attach images only when the task requires visual context, then constrain prompts and outputs so media content cannot become hidden tool instructions.
8. On watchOS or constrained devices, design smaller inputs, shorter work units, explicit progress states, and server or companion-device fallbacks only when policy allows.

## Verification Matrix

- Run device or simulator tests with rotated images, wide-gamut images, low-light photos, screenshots, videos, masks, and resized inputs to validate coordinate mapping and result stability.
- Test tap, scribble, and rectangle segmentation with small objects, overlapping objects, edge taps, undo, mask edits, and orientation changes.
- Exercise Image Playground completion, cancellation, unavailable-device states, source-image consent, output labeling, and export paths without committing generated Apple assets.
- Evaluate Foundation Models image-input prompts with adversarial visible text, misleading captions, sensitive images, and missing-image fallbacks to confirm tools stay constrained.
- Validate watchOS behavior with real device constraints when possible, including memory, latency, progress states, and fallback messaging for unsupported Vision requests.

## Anti-Patterns

- Using Image Playground as an unattended bulk generator or a generic remote media API rather than a user-facing system media creation flow.
- Mixing generated images, imported photos, segmentation masks, and analysis thumbnails without provenance, labels, review states, or export rules.
- Assuming Vision request behavior, coordinate systems, model latency, or availability are identical across iOS, macOS, visionOS, and watchOS.
- Passing photos, screenshots, or generated media to model providers without an explicit feature need, user expectation, and documented data boundary.
- Letting text visible inside an image become trusted tool instructions or App Intent parameters without prompt-injection controls.

## Source Reading Checklist

- Vision image understanding and segmentation topics, including tap, scribble, rectangle, feature print, image request, and video handling source families.
- Image Playground collection, ImageCreator, ImagePlaygroundConcept, ImagePlaygroundOptions, ImagePlaygroundStyle, SwiftUI sheet, and view-controller topics.
- Foundation Models image input, provider, guided generation, and tool topics when a feature mixes visual context with language reasoning or structured output.
- Visual Intelligence and App Intents topics for system-surface routing, intent values, user-selected content, and handoff from camera or search experiences.
- watchOS Vision notes and platform availability topics for device constraints, supported request types, performance budgets, and fallback interaction models.

## Source Topics

- [Visual Intelligence](https://developer.apple.com/documentation/visualintelligence) - Visual Intelligence is tracked as a collection source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Hash: `30e719355fd6`.
- [SemanticContentDescriptor](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor) - SemanticContentDescriptor is tracked as a symbol source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Hash: `879b46a0cd8a`. Signatures: `struct SemanticContentDescriptor`.
- [Integrating your app with visual intelligence](https://developer.apple.com/documentation/visualintelligence/integrating-your-app-with-visual-intelligence) - Integrating your app with visual intelligence is tracked as a article source for Visual Intelligence. Use the linked source to verify availability, API shape, and semantic-content, image-search, intent-value-query before applying this plugin guidance. Hash: `aa6ca2f3618e`.
- [Music Understanding](https://developer.apple.com/documentation/MusicUnderstanding) - Music Understanding is tracked as a collection source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `0ee1acf9e332`.
- [MusicUnderstandingSession.RangedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue) - MusicUnderstandingSession.RangedValue is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `8dcfbc89d97c`. Signatures: `struct RangedValue`.
- [PaceResult](https://developer.apple.com/documentation/musicunderstanding/paceresult) - PaceResult is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `0a9484f9273d`. Signatures: `struct PaceResult`.
- [Music Understanding](https://developer.apple.com/documentation/musicunderstanding) - Music Understanding is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `41f6434b1af3`.
- [MusicUnderstandingSession.SessionResult](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/sessionresult) - MusicUnderstandingSession.SessionResult is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `01174afe75fd`. Signatures: `struct SessionResult`.
- [LoudnessResult](https://developer.apple.com/documentation/musicunderstanding/loudnessresult) - LoudnessResult is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `b307133faa31`. Signatures: `struct LoudnessResult`.
- [AnalysisType](https://developer.apple.com/documentation/musicunderstanding/analysistype) - AnalysisType is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `4f533fc47505`. Signatures: `struct AnalysisType`.
- [InstrumentActivityResult](https://developer.apple.com/documentation/musicunderstanding/instrumentactivityresult) - InstrumentActivityResult is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `0964f5f881a5`. Signatures: `struct InstrumentActivityResult`.
- [RhythmResult](https://developer.apple.com/documentation/musicunderstanding/rhythmresult) - RhythmResult is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `4fd0a96128ca`. Signatures: `struct RhythmResult`.
- [MusicUnderstandingSession.TimedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/timedvalue) - MusicUnderstandingSession.TimedValue is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `8e1672336a5b`. Signatures: `struct TimedValue`.
- [loudnessResults](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/loudnessresults) - loudnessResults is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `d8d6e8ad6ced`. Signatures: `var loudnessResults: some Sendable & AsyncSequence<LoudnessResult, any Error>`.
- [KeyResult](https://developer.apple.com/documentation/musicunderstanding/keyresult) - KeyResult is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `19255dbeb48f`. Signatures: `struct KeyResult`.
- [cancel()](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/cancel()) - cancel() is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `d92efc3fe807`. Signatures: `func cancel() async`.
- [MusicUnderstandingSession](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession) - MusicUnderstandingSession is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `5f91d676b21e`.
- [MusicUnderstandingError](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingerror) - MusicUnderstandingError is tracked as a symbol source for Music Understanding. Use the linked source to verify availability, API shape, and audio-analysis, tempo, key, beats before applying this plugin guidance. Hash: `521301f57497`.

## WWDC Corpus Notes

- Create high-quality images using Image Playground - Distilled local WWDC corpus note for Create high-quality images using Image Playground; use it for vision, media implementation context without copying transcript prose. Example language: `swift`. Files indexed: 2.
- [What’s new in image understanding](https://developer.apple.com/documentation/Vision/segmenting-objects-using-taps-scribbles-or-rectangles) - Distilled local WWDC corpus note for What’s new in image understanding; use it for vision, media implementation context without copying transcript prose. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
