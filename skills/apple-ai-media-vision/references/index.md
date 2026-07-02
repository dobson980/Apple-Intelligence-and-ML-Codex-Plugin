# Apple AI Media Vision Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 128 assigned topics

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
- Showing 18 of 128 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Visual Intelligence](https://developer.apple.com/documentation/visualintelligence) - Visual Intelligence: collection metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS. Hash: `2619775a555c`.
- [SemanticContentDescriptor](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor) - SemanticContentDescriptor: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `fd6fb1766216`. Signatures: `struct SemanticContentDescriptor`.
- [Integrating your app with visual intelligence](https://developer.apple.com/documentation/visualintelligence/integrating-your-app-with-visual-intelligence) - Integrating your app with visual intelligence: article metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `1b80be38cfb8`.
- [labels](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/labels) - labels: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `3f3b0e21ca9a`. Signatures: `let labels: [String]`.
- [pixelBuffer](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/pixelbuffer) - pixelBuffer: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `48fa2f2eb571`. Signatures: `var pixelBuffer: CVReadOnlyPixelBuffer?`.
- [SemanticContentDescriptor.ValueType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/valuetype) - SemanticContentDescriptor.ValueType: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `f37e2c744bec`.
- [SemanticContentDescriptor.Specification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/specification) - SemanticContentDescriptor.Specification: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `5b9a39ac2a7f`.
- [SemanticContentDescriptor.UnwrappedType](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/unwrappedtype) - SemanticContentDescriptor.UnwrappedType: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `cae1a75122b4`.
- [defaultResolverSpecification](https://developer.apple.com/documentation/visualintelligence/semanticcontentdescriptor/defaultresolverspecification) - defaultResolverSpecification: symbol metadata for Visual Intelligence; tags semantic-content, image-search. Availability: Availability absent in metadata. Hash: `dc431a0bc91d`. Signatures: `static var defaultResolverSpecification: some ResolverSpecification`.
- [Music Understanding](https://developer.apple.com/documentation/musicunderstanding) - Music Understanding: collection metadata for Music Understanding; tags audio-analysis, tempo. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Hash: `ca2d91272a18`.
- [MusicUnderstandingSession.RangedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/rangedvalue) - MusicUnderstandingSession.RangedValue: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `9fe524bfeb94`. Signatures: `struct RangedValue`.
- [PaceResult](https://developer.apple.com/documentation/musicunderstanding/paceresult) - PaceResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `0ae4f442e81f`. Signatures: `struct PaceResult`.
- [MusicUnderstandingSession.SessionResult](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/sessionresult) - MusicUnderstandingSession.SessionResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `795cdec53f41`. Signatures: `struct SessionResult`.
- [LoudnessResult](https://developer.apple.com/documentation/musicunderstanding/loudnessresult) - LoudnessResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `b831bccf1d59`. Signatures: `struct LoudnessResult`.
- [AnalysisType](https://developer.apple.com/documentation/musicunderstanding/analysistype) - AnalysisType: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `36383d45bb45`. Signatures: `struct AnalysisType`.
- [InstrumentActivityResult](https://developer.apple.com/documentation/musicunderstanding/instrumentactivityresult) - InstrumentActivityResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `42778b216e28`. Signatures: `struct InstrumentActivityResult`.
- [RhythmResult](https://developer.apple.com/documentation/musicunderstanding/rhythmresult) - RhythmResult: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `6aa3073d5997`. Signatures: `struct RhythmResult`.
- [MusicUnderstandingSession.TimedValue](https://developer.apple.com/documentation/musicunderstanding/musicunderstandingsession/timedvalue) - MusicUnderstandingSession.TimedValue: symbol metadata for Music Understanding; tags audio-analysis, tempo. Availability: Availability absent in metadata. Hash: `7ee4f5055056`. Signatures: `struct TimedValue`.

## WWDC Corpus Notes

- Create high-quality images using Image Playground - Content-derived cues for Create high-quality images using Image Playground: adopt image playground swiftui; func imageplaygroundsheet; binding bool; image nil; some view. Use Create high-quality images using Image Playground to plan vision, media work around adopt image playground swiftui, func imageplaygroundsheet. Source family: `wwdc`. Digest: `25620d9b96ea`. Example language: `swift`. Files indexed: 2.
- [What’s new in image understanding](https://developer.apple.com/documentation/Vision/segmenting-objects-using-taps-scribbles-or-rectangles) - Content-derived cues for What’s new in image understanding: segment images; generate segmentation mask object; let handler imagerequesthandler; let request generateiterativesegmentationrequest; let observation try await. Use What’s new in image understanding to plan vision, media work around segment images, generate segmentation mask object. Source family: `wwdc`. Digest: `36f5e4df9023`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
