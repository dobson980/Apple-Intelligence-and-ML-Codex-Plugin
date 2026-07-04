---
name: apple-ai-media-vision
description: "Apple AI media and vision workflows for Vision image understanding, Image Playground, image inputs, tap-to-segment, and media features that do not fit only Visual Intelligence."
---

# Apple AI Media Vision

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Build image understanding, tap-to-segment, object selection, feature-print matching, or visual media features that use Vision or adjacent Apple AI frameworks.
- Choose between Vision, Visual Intelligence, Image Playground, and Foundation Models image inputs for a media task with different perception, reasoning, and generation goals.
- Review an image or media-generation workflow for user consent, source-image handling, generated-output labeling, captured availability metadata, and boundaries around automated creation.
- Adapt a Vision-backed feature to watchOS or another constrained platform where input size, interaction style, runtime budget, and missing availability metadata must be handled explicitly.

## Required Source Reading

- Vision image understanding and segmentation topics, including tap, scribble, rectangle, feature print, image request, and video handling source families.
- Image Playground collection, ImageCreator, ImagePlaygroundConcept, ImagePlaygroundOptions, ImagePlaygroundStyle, SwiftUI sheet, and view-controller topics.
- Foundation Models image input, provider, guided generation, and tool topics when a feature mixes visual context with language reasoning or structured output.
- Visual Intelligence and App Intents topics for system-surface routing, intent values, user-selected content, and handoff from camera or search experiences.

## Workflow

1. Classify the feature as perception, segmentation, generation, multimodal reasoning, or system-surface handoff before selecting a framework or API family.
2. Read generated availability rows for the chosen Vision, Image Playground, Foundation Models, or Visual Intelligence path; when metadata is absent, record that limitation and design runtime fallback checks before committing UI or data contracts.
3. Prepare the media pipeline by normalizing orientation, color assumptions, scale, privacy consent, source-image lifetime, and any user-selected crop or mask.
4. For tap-to-segment features, translate taps, scribbles, or rectangles into stable image-space coordinates and preserve the user gesture as reviewable context.
5. For image understanding, choose focused Vision requests and result models that match the UI decision instead of passing broad image descriptions downstream.
6. For Image Playground, keep generation user-mediated, record selected concepts and source-image consent, and label generated media separately from captured or imported media.
7. For Foundation Models image inputs, attach images only when the task requires visual context, then constrain prompts and outputs so media content cannot become hidden tool instructions.

## Verification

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

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
