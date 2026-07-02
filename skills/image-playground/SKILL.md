---
name: image-playground
description: "Image Playground workflows for user-mediated image creation, concepts, source-image consent, SwiftUI sheets, view controllers, generated media provenance, availability, and export review."
---

# Image Playground

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Build an Image Playground flow where a person explicitly starts image creation, reviews output, handles cancellation, and decides whether generated media should be saved or shared.
- Design data contracts for generated images, prompt concepts, source-image consent, output labels, review state, and export history in an Apple-platform app.
- Separate Image Playground from Vision analysis, Visual Intelligence search, or Foundation Models reasoning when a media feature mixes creation, perception, and language decisions.
- Review platform availability, SwiftUI sheet behavior, view-controller presentation, and unavailable-device fallbacks before committing user-facing image generation UI.

## Required Source Reading

- Image Playground collection topics for ImageCreator, ImagePlaygroundConcept, ImagePlaygroundOptions, ImagePlaygroundStyle, SwiftUI presentation, and UIKit/AppKit controller integration.
- Generated topic-index availability rows for Image Playground and adjacent media features, including source URLs, semantic hashes, framework names, and public-safe summaries.
- Apple AI media and vision references when a workflow also uses Vision segmentation, Visual Intelligence search, Foundation Models image inputs, or imported photo assets.
- Public-safety reports and extraction coverage before committing examples, generated media metadata, or screenshots that might accidentally include Apple images or private user content.

## Workflow

1. State the user action that opens Image Playground and the review decision that closes the flow before designing persistence, sharing, or downstream app behavior.
2. Verify platform, OS, and device availability for the selected Image Playground surface, then design unavailable, cancellation, and no-output states as first-class UI outcomes.
3. Model prompt concepts, selected source images, source-image consent, generation request state, produced asset identity, and export decisions as separate fields instead of one opaque image blob.
4. Choose SwiftUI sheet or controller presentation based on the host UI, navigation lifetime, and cancellation behavior, then keep presentation code separate from asset persistence.
5. Label generated media distinctly from imported photos, captured images, edited masks, thumbnails, and Vision analysis results anywhere the asset appears or is exported.
6. Keep source-image handling narrow: pass only user-selected media needed for the creative request, avoid background batch creation, and clear temporary inputs when the flow ends.
7. Record source URLs, semantic hashes, availability assumptions, and extraction coverage in implementation notes so future documentation refreshes can identify stale API expectations.

## Verification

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

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
