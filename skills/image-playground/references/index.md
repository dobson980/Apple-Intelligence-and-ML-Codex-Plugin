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

- [Image Playground](https://developer.apple.com/documentation/imageplayground) - Image Playground: Present a system interface to generate images based on descriptive information. Source sections include SwiftUI presentation, UIKit and AppKit presentation, Programmatic creation. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `metadata-present`. Hash: `8dc4f77ebcdbf6d1e3aafd166d7d29073661ee407031ad12c0c3e3f1bdfdb6fd`.
- [ImageCreator](https://developer.apple.com/documentation/imageplayground/imagecreator) - ImageCreator: Generates images programmatically from the description and style information you specify. Source sections include Creating the object, Generating images, Instance Methods. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `deprecated`. Hash: `41a1da5546c81c5820abe4ddb86cafec96c94791cf47cd785e28922e3661cdd3`. Signatures: `class ImageCreator`.
- [ImagePlaygroundStyle](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle) - ImagePlaygroundStyle: Style options that determine the appearance of generated images. Source sections include Getting the style options, Getting the style identifier, Type Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `metadata-present`. Hash: `5bfde7c8f9d23bcd651003bfa4e0025408adccbb1866649ba4522d8e33bbef1a`. Signatures: `struct ImagePlaygroundStyle`.
- [ImagePlaygroundOptions](https://developer.apple.com/documentation/imageplayground/imageplaygroundoptions) - ImagePlaygroundOptions: A type that stores the options that affect the image-generation process. Source sections include Structures, Initializers, Instance Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `metadata-present`. Hash: `ade8ae586bf673b1901ad2216d18f87024ab4c7f1e286c6a87c0c732d3ee7be4`. Signatures: `struct ImagePlaygroundOptions`.
- [ImagePlaygroundConcept](https://developer.apple.com/documentation/imageplayground/imageplaygroundconcept) - ImagePlaygroundConcept: Text elements that specify the content to include in the image. Source sections include Describing the image. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `metadata-present`. Hash: `8aa9a64dd16991fb5d7696c09aca033b4f9e4741f0563d7083c263ee71f14d73`. Signatures: `struct ImagePlaygroundConcept`.
- [ImagePlaygroundViewController](https://developer.apple.com/documentation/imageplayground/imageplaygroundviewcontroller) - ImagePlaygroundViewController: Displays a standard system interface to generate images from the provided input. Source sections include Creating the view controller, Processing a generated image, Specifying the configuration of the playground. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `metadata-present`. Hash: `8b030ef781758ec0bbe13121055eb13678348e76912b495dc127ede0cac2ed3d`. Signatures: `class ImagePlaygroundViewController`.
- [images(for:style:options:limit:)](https://developer.apple.com/documentation/imageplayground/imagecreator/images(for:style:options:limit:)) - images(for:style:options:limit:): Creates one or more images from the provided description and style information and returns the results asynchronously. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `9fa4fe4003b9258399472fc6680b54936f3b4f40aafd002116d0bfab10245006`. Signatures: `func images(for: [ImagePlaygroundConcept], style: ImagePlaygroundStyle, options: ImagePlaygroundOptions, limit: Int) -> some AsyncSequence<ImageCreator.CreatedImage, any Error>`.
- [ImageCreator.Error](https://developer.apple.com/documentation/imageplayground/imagecreator/error) - ImageCreator.Error: Errors that can occur during the image generation process. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `b50730b4cb7b678623c10f3b103cff785a616ecb5f7ed6010a7f76d89697c1d7`. Signatures: `enum Error`.
- [availableStyles](https://developer.apple.com/documentation/imageplayground/imagecreator/availablestyles) - availableStyles: The set of styles you can apply to the images you create. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `326da7ecf296a088f7cfd555eedf56c302ad02bdddaba8b246ab1ba4f02e7ec9`. Signatures: `let availableStyles: [ImagePlaygroundStyle]`.
- [ImageCreator.CreatedImage](https://developer.apple.com/documentation/imageplayground/imagecreator/createdimage) - ImageCreator.CreatedImage: A structure that stores a programmatically generated image. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `d0e5206fd01ee57029cc74947934712233b574262a2c01e930ef60ab7d9cc47f`. Signatures: `struct CreatedImage`.
- [init()](https://developer.apple.com/documentation/imageplayground/imagecreator/init()) - init(): Creates a new image creator object for you to use in your app. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `f046dc8c444ed1286a7884673c1d0bfd98582913bbe0e36d8a272b0a60b48436`. Signatures: `init() async throws`.
- [images(for:style:limit:)](https://developer.apple.com/documentation/imageplayground/imagecreator/images(for:style:limit:)) - images(for:style:limit:): Starts the creation of images based on the description and style information you provide. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `6cc06e17ba180f1c8edc24d0ab41d74426abe8640b847605030132ece2acef72`. Signatures: `func images(for: [ImagePlaygroundConcept], style: ImagePlaygroundStyle, limit: Int) -> some AsyncSequence<ImageCreator.CreatedImage, any Error>`.
- [animation](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/animation) - animation: An option that yields animated images. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `1a9204230bf25800bf4a6300ce7a1a4090b759683f2f5d19fd337b527f321a57`. Signatures: `static let animation: ImagePlaygroundStyle`.
- [externalProvider](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/externalprovider) - externalProvider: An option that yields images in a style provided by an external provider. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `5df6fa9380fa4c3606cfd37edd03e3a52bb2dfea01b030f6a06d7fb01b49b824`. Signatures: `static let externalProvider: ImagePlaygroundStyle`.
- [id](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/id) - id: A text-based description of the style option. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `e890fcc85898dfc8998c4f1466a86f7c5ac816001e1a54eede341d7a660ed5dc`. Signatures: `let id: String`.
- [sketch](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/sketch) - sketch: An option that yields images in the style of a hand-drawn sketch. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `70d84082b76d8fe1d0eca332fb76f3a65ec3cfbfce715f5983169aad8b3b304d`. Signatures: `static let sketch: ImagePlaygroundStyle`.
- [all](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/all) - all: An option that allows the creation of images in any style. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `094215491349537272f25e67159ef77dcc2b5760fd680770a7c12414f9d727c5`. Signatures: `static var all: [ImagePlaygroundStyle]`.
- [illustration](https://developer.apple.com/documentation/imageplayground/imageplaygroundstyle/illustration) - illustration: An option that yields images in a 2D cartoon style. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `no-platform-table-in-docc`. Hash: `2259024c83f02c43985579a68ad413d7d3c6ab67d3eb22593e2bfdb1a388d965`. Signatures: `static let illustration: ImagePlaygroundStyle`.

## WWDC Corpus Notes

- No local WWDC sessions are assigned to this skill.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
