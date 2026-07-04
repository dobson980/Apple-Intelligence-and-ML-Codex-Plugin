# Apple AI Media Vision Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 127 assigned topics
- `wwdc`: 2 assigned topics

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

Assume smaller screens, shorter sessions, tighter runtime budgets, and different interaction gestures. If generated Vision availability metadata is absent, treat exact platform gates as a source limitation and add runtime fallback checks before sharing iOS assumptions.

### Track media provenance through every result

Carry source type, user consent, generation status, mask edits, prompt concepts, and export history with each asset. Provenance prevents generated output, imported photos, and analysis artifacts from blending together.

## Workflow

1. Classify the feature as perception, segmentation, generation, multimodal reasoning, or system-surface handoff before selecting a framework or API family.
2. Read generated availability rows for the chosen Vision, Image Playground, Foundation Models, or Visual Intelligence path; when metadata is absent, record that limitation and design runtime fallback checks before committing UI or data contracts.
3. Prepare the media pipeline by normalizing orientation, color assumptions, scale, privacy consent, source-image lifetime, and any user-selected crop or mask.
4. For tap-to-segment features, translate taps, scribbles, or rectangles into stable image-space coordinates and preserve the user gesture as reviewable context.
5. For image understanding, choose focused Vision requests and result models that match the UI decision instead of passing broad image descriptions downstream.
6. For Image Playground, keep generation user-mediated, record selected concepts and source-image consent, and label generated media separately from captured or imported media.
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
- Assuming Vision request behavior, coordinate systems, model latency, or availability are identical across iOS, macOS, visionOS, and watchOS when generated availability rows say metadata is absent.
- Passing photos, screenshots, or generated media to model providers without an explicit feature need, user expectation, and documented data boundary.
- Letting text visible inside an image become trusted tool instructions or App Intent parameters without prompt-injection controls.

## Source Reading Checklist

- Vision image understanding and segmentation topics, including tap, scribble, rectangle, feature print, image request, and video handling source families.
- Image Playground collection, ImageCreator, ImagePlaygroundConcept, ImagePlaygroundOptions, ImagePlaygroundStyle, SwiftUI sheet, and view-controller topics.
- Foundation Models image input, provider, guided generation, and tool topics when a feature mixes visual context with language reasoning or structured output.
- Visual Intelligence and App Intents topics for system-surface routing, intent values, user-selected content, and handoff from camera or search experiences.
- watchOS Vision notes, generated availability rows, and source limitations for device constraints, supported request types, performance budgets, and fallback interaction models.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 129 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Visual Intelligence](https://developer.apple.com/documentation/visualintelligence) - Visual Intelligence: Include your app’s content in search results that visual intelligence provides. Source sections include Essentials, Search integration, App Intents essentials. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS. Availability evidence: `beta-mentioned`. Hash: `e94c0791d1c8b09c0b7bad05d751b2dc3f9ef2bfc18bdd375cda7e026b31584a`.
- [SemanticContentDescriptor](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor) - SemanticContentDescriptor: A type that represents a scene that visual intelligence captures, for example, a screenshot, photo, or photo and video stream. Source sections include Accessing semantic content, Protocol conformance. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `d38a49e84bb1c7741f827e2d1415db1a41143ddc8ce69acd7c388d04c805152d`. Signatures: `struct SemanticContentDescriptor`.
- [Integrating your app with visual intelligence](https://developer.apple.com/documentation/visualintelligence/integrating-your-app-with-visual-intelligence) - Integrating your app with visual intelligence: Enable people to find app content that matches their surroundings or objects onscreen with visual intelligence. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `4d74ba63e6e659d67c0f207a7ca4dda158bc25c35287da0b472f96226cb16ff9`.
- [labels](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/labels) - labels: A list of labels that visual intelligence uses to classify items onscreen or in visual intelligence camera. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `76b38b6ed050e013c3abb95642ce8d59954269849d2c3a6fece39da2ed9e246d`. Signatures: `let labels: [String]`.
- [pixelBuffer](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/pixelbuffer) - pixelBuffer: The pixel buffer that visual intelligence captures. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `aedb07cab7ee86f83f8db3c477be5e9ec4e913f51bb56b4967dbc74fb0d230b4`. Signatures: `var pixelBuffer: CVReadOnlyPixelBuffer?`.
- [SemanticContentDescriptor.ValueType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/valuetype) - SemanticContentDescriptor.ValueType: A type that represents the value of a semantic content descriptor. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `deb33db610510093aad83ce527f699f488516f869476116bdd48346d27ae0b44`. Signatures: `typealias ValueType`.
- [SemanticContentDescriptor.Specification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/specification) - SemanticContentDescriptor.Specification: A type that specifies how the system resolves a semantic content descriptor. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `c7abe580199da105ce657bbdd6bf22b66688e6f0b53ef5a0f0590da62964551b`. Signatures: `typealias Specification`.
- [SemanticContentDescriptor.UnwrappedType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/unwrappedtype) - SemanticContentDescriptor.UnwrappedType: A type that represents the unwrapped value of a semantic content descriptor. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `e8b844d3f7a3a568e96476259fcdf0158328c78158b4acf8be9cdf934c7f8496`. Signatures: `typealias UnwrappedType`.
- [defaultResolverSpecification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/defaultresolverspecification) - defaultResolverSpecification: A default implementation of an internal type that the App Intents framework uses to convert data values with resolvers. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `6527328f3a40bcd5722e8f6f351c00895a20589f3f91e0d469c3b386ad200869`. Signatures: `static var defaultResolverSpecification: some ResolverSpecification`.
- [Music Understanding](https://developer.apple.com/documentation/musicunderstanding) - Music Understanding: Analyze audio content and extract music information. Source sections include Essentials, Audio analysis, Content results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `2849c23d6ec607d81353d9564d061bcbed3729517a6830c67a5ee645b5e43fab`.
- [MusicUnderstandingSession.RangedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue) - MusicUnderstandingSession.RangedValue: A structure that pairs a value over a time range. Source sections include Getting the time range, Getting the value, Initializers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `fc1d3d2312e47cbcfa3619138a5fbc4a6c9630bf573d860d880b05addbb87384`. Signatures: `struct RangedValue`.
- [PaceResult](https://developer.apple.com/documentation/musicunderstanding/paceresult) - PaceResult: A pace analysis results for the song. Source sections include Getting the range. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `29b1923a8c389d6cea344b270416022ad70509f7393536e49e1884f7e681c0d9`. Signatures: `struct PaceResult`.
- [MusicUnderstandingSession.SessionResult](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/sessionresult) - MusicUnderstandingSession.SessionResult: The aggregated results for all analysis types that a music understanding session performs. Source sections include Getting music understanding session results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `035f03f0ef214113061bbbac3976b767c0f114a1f395b957458f582124482414`. Signatures: `struct SessionResult`.
- [LoudnessResult](https://developer.apple.com/documentation/musicunderstanding/loudnessresult) - LoudnessResult: A structure that contains perceptual loudness measurements for a song, including integrated, momentary, short-term, and peak values. Source sections include Getting loudness results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `56dd4d9835f2bffeb8e565a4633a4d0270f6586f18cf66a305ac37b91843338a`. Signatures: `struct LoudnessResult`.
- [AnalysisType](https://developer.apple.com/documentation/musicunderstanding/analysistype) - AnalysisType: The analysis type for each session. Source sections include Types of analysis. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `1fabad22b2e8303566c41ee5362d1b3f80fad06234a187274bedb358fd11f9c6`. Signatures: `struct AnalysisType`.
- [InstrumentActivityResult](https://developer.apple.com/documentation/musicunderstanding/instrumentactivityresult) - InstrumentActivityResult: A structure containing the activity levels and detected time ranges for instruments in a song. Source sections include Structures, Instance Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `17e76ad05ed8d3f3890e778a21a07c21e814890b13fb559f46839123a428496b`. Signatures: `struct InstrumentActivityResult`.
- [RhythmResult](https://developer.apple.com/documentation/musicunderstanding/rhythmresult) - RhythmResult: A structure that describes a song’s rhythm results in terms of beats, bars, and beats per minute (BPM). Source sections include Types of rhythm results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `f7c8cba9da0f696dc2f23860c382dcbdeae133a2d7d49a17d68a2051b1fbe633`. Signatures: `struct RhythmResult`.
- [MusicUnderstandingSession.TimedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/timedvalue) - MusicUnderstandingSession.TimedValue: A structure that pairs a value with a time. Source sections include Getting the time, Getting the value, Initializers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Limitation evidence: `platform-present-without-version`. Hash: `eaab2a1b445410de7c01f05b41b85df2ceec1323098deddad9b1d2e1faa8b026`. Signatures: `struct TimedValue`.

## WWDC Corpus Notes

- [Create high-quality images using Image Playground](https://developer.apple.com/videos/play/wwdc2026/375/) - Create high-quality images using Image Playground: public-safe WWDC distillation uses fixture ImagePlaygroundConcept with text or source-image input, expected result generation flow is available or hidden behind an availability fallback, and fallback assertion Image Playground availability is checked before showing generation controls. Source family: `wwdc`. Digest: `5ddca5387082d9a133e91db20dc48d2a2f5a998d2d202b635d4601b2c7498147`. Example language: `swift`. Files indexed: 2.
- [What’s new in image understanding](https://developer.apple.com/videos/play/wwdc2026/237/) - What’s new in image understanding: public-safe WWDC distillation uses fixture image understanding request with bounded visual input, expected result image analysis returns structured observations or unavailable fallback, and fallback assertion unsupported image input returns an explicit unavailable result. Source family: `wwdc`. Digest: `2ae5bc8e0a20e02ef5e1d622f2bce0eb585d13091ff1f945b15464a182d5a909`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
