# Image Playground Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 52 assigned topics

## Implementation Playbook

### Keep creation user mediated

Open Image Playground from an explicit command, present visible concepts or source images, and require a review step before saving or sharing. Treat cancellation and no result as normal outcomes.

### Track generated media provenance

Store whether an asset is generated, imported, captured, segmented, or analyzed, plus the prompt concepts, source-image consent, generation timestamp, and export decisions needed for later review.

### Separate creation from perception

Use Image Playground for image creation, Vision for image facts or masks, Visual Intelligence for system search, and Foundation Models for language reasoning. Do not merge their result objects.

### Gate availability near presentation

Check availability before showing the creation command and again before presenting the sheet or controller. Provide a fallback state that does not imply generation is running when unavailable.

### Persist only reviewed output

Keep temporary source images and generated candidates scoped to the creation flow until the user accepts an output. Persist accepted assets with labels and discard unaccepted intermediates.

### Design export boundaries explicitly

When generated media can leave the app, carry labeling and provenance into share sheets, project files, metadata stores, and audit logs without embedding private prompts in public artifacts.

## Workflow

1. State the user action that opens Image Playground and the review decision that closes the flow before designing persistence, sharing, or downstream app behavior.
2. Verify platform, OS, and device availability for the selected Image Playground surface, then design unavailable, cancellation, and no-output states as first-class UI outcomes.
3. Model prompt concepts, selected source images, source-image consent, generation request state, produced asset identity, and export decisions as separate fields instead of one opaque image blob.
4. Choose SwiftUI sheet or controller presentation based on the host UI, navigation lifetime, and cancellation behavior, then keep presentation code separate from asset persistence.
5. Label generated media distinctly from imported photos, captured images, edited masks, thumbnails, and Vision analysis results anywhere the asset appears or is exported.
6. Keep source-image handling narrow: pass only user-selected media needed for the creative request, avoid background batch creation, and clear temporary inputs when the flow ends.
7. Record source URLs, semantic hashes, availability assumptions, and extraction coverage in implementation notes so future documentation refreshes can identify stale API expectations.

## Verification Matrix

- Exercise successful generation, cancellation, unavailable-device states, empty output, source-image removal, and repeated presentation from the same host view.
- Test imported source images, camera captures, edited images, generated outputs, and Vision masks together to confirm labels and provenance stay distinct in lists, previews, and exports.
- Run UI tests or manual simulator checks for SwiftUI sheet and controller dismissal paths so generation state does not leak into the next presentation.
- Review generated files, screenshots, fixtures, and logs to ensure they contain no Apple images, raw Apple documentation, raw WWDC transcript text, or private user media.
- Rerun the pipeline validation after source refreshes and confirm Image Playground rows still have source URLs, hashes, availability notes, and skill coverage.

## Anti-Patterns

- Using Image Playground as an unattended bulk generator, hidden background service, or generic remote image API without explicit user action and review.
- Saving every generated candidate, source prompt, or source image by default when the user only accepted one reviewed output or cancelled the flow.
- Mixing generated assets with imported photos, Vision masks, thumbnails, and analysis outputs without labels, provenance, export rules, or review states.
- Assuming Image Playground availability is identical across platforms, OS versions, simulator environments, and device capability classes without checking source metadata.
- Committing generated Apple-looking media, Apple screenshots, copied documentation prose, raw DocC JSON, or raw WWDC transcript content while testing the flow.

## Source Reading Checklist

- Image Playground collection topics for ImageCreator, ImagePlaygroundConcept, ImagePlaygroundOptions, ImagePlaygroundStyle, SwiftUI presentation, and UIKit/AppKit controller integration.
- Generated topic-index availability rows for Image Playground and adjacent media features, including source URLs, semantic hashes, framework names, and public-safe summaries.
- Apple AI media and vision references when a workflow also uses Vision segmentation, Visual Intelligence search, Foundation Models image inputs, or imported photo assets.
- Public-safety reports and extraction coverage before committing examples, generated media metadata, or screenshots that might accidentally include Apple images or private user content.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 52 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Image Playground](https://developer.apple.com/documentation/imageplayground) - Image Playground is tracked as a collection source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Availability metadata present for iOS, iPadOS, Mac Catalyst, macOS. Hash: `4aacf30976ac`.
- [ImageCreator](https://developer.apple.com/documentation/imageplayground/imagecreator) - ImageCreator is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `9a4a536b1124`. Signatures: `class ImageCreator`.
- [ImagePlaygroundStyle](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle) - ImagePlaygroundStyle is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `4883c0d76ea9`. Signatures: `struct ImagePlaygroundStyle`.
- [ImagePlaygroundOptions](https://developer.apple.com/documentation/imageplayground/imageplaygroundoptions) - ImagePlaygroundOptions is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `80662f295f2b`. Signatures: `struct ImagePlaygroundOptions`.
- [ImagePlaygroundConcept](https://developer.apple.com/documentation/imageplayground/imageplaygroundconcept) - ImagePlaygroundConcept is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `b30042378a61`. Signatures: `struct ImagePlaygroundConcept`.
- [ImagePlaygroundViewController](https://developer.apple.com/documentation/imageplayground/imageplaygroundviewcontroller) - ImagePlaygroundViewController is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `dddc70c8de6e`. Signatures: `class ImagePlaygroundViewController`.
- [images(for:style:options:limit:)](https://developer.apple.com/documentation/imageplayground/imagecreator/images(for:style:options:limit:)) - images(for:style:options:limit:) is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `5d5e6ca91042`. Signatures: `func images(for: [ImagePlaygroundConcept], style: ImagePlaygroundStyle, options: ImagePlaygroundOptions, limit: Int) -> some AsyncSequence<ImageCreator.CreatedImage, any Error>`.
- [ImageCreator.Error](https://developer.apple.com/documentation/imageplayground/imagecreator/error) - ImageCreator.Error is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `fa213b0ff9b4`.
- [availableStyles](https://developer.apple.com/documentation/imageplayground/imagecreator/availablestyles) - availableStyles is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `6303f70d7ffe`. Signatures: `let availableStyles: [ImagePlaygroundStyle]`.
- [ImageCreator.CreatedImage](https://developer.apple.com/documentation/imageplayground/imagecreator/createdimage) - ImageCreator.CreatedImage is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `c703d16d8fa3`. Signatures: `struct CreatedImage`.
- [init()](https://developer.apple.com/documentation/imageplayground/imagecreator/init()) - init() is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `eb52dfaa405f`. Signatures: `init() async throws`.
- [images(for:style:limit:)](https://developer.apple.com/documentation/imageplayground/imagecreator/images(for:style:limit:)) - images(for:style:limit:) is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `aee112f49758`. Signatures: `func images(for: [ImagePlaygroundConcept], style: ImagePlaygroundStyle, limit: Int) -> some AsyncSequence<ImageCreator.CreatedImage, any Error>`.
- [animation](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/animation) - animation is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `8be7b59ba106`. Signatures: `static let animation: ImagePlaygroundStyle`.
- [externalProvider](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/externalprovider) - externalProvider is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e185d53755f4`. Signatures: `static let externalProvider: ImagePlaygroundStyle`.
- [id](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/id) - id is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `a572d31aad09`. Signatures: `let id: String`.
- [sketch](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/sketch) - sketch is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `06a599694623`. Signatures: `static let sketch: ImagePlaygroundStyle`.
- [all](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/all) - all is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `5f5c00cc01d8`. Signatures: `static var all: [ImagePlaygroundStyle]`.
- [illustration](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/illustration) - illustration is tracked as a symbol source for Image Playground. Use the linked source to verify availability, API shape, and image-generation, media-workflows before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `9f58aa3b1577`. Signatures: `static let illustration: ImagePlaygroundStyle`.

## WWDC Corpus Notes

- No local WWDC sessions are assigned to this skill.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
