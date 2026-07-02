---
name: core-ai
description: "Core AI workflows for OS27 runtime adoption, .aimodel assets, Core AI Torch and Optimization, specialization, caching, ahead-of-time compile, debugging, deployment, and Core ML migration boundaries."
---

# Core AI

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Use when adopting Core AI for an OS27 beta app path that targets .aimodel assets instead of an existing Core ML model package.
- Use when wiring AIModel, AIModelAsset, InferenceFunction, InferenceFunctionDescriptor, or NDArray data flow into Swift app code.
- Use when reviewing specialization, cache strategy, ahead-of-time compilation, or coreai-build output before deployment.
- Use when comparing Core AI Torch or Core AI Optimization authoring work with Core ML migration boundaries.

## Required Source Reading

- Apple DocC Core AI collection topics for AIModel, AIModelAsset, InferenceFunction, InferenceFunctionDescriptor, NDArray, NDArrayDescriptor, ComputeStream, and ComputeUnitKind.
- Apple DocC Core AI articles on integrating on-device AI models, managing model specialization and caching, and compiling Core AI models ahead of time.
- Core AI Debugger and Core AI profiling topics for runtime inspection, debug gauge behavior, artifact validation, and failure triage.
- Core AI Torch documentation for model authoring and export assumptions, plus Core AI Optimization documentation for optimization, caching, and AOT compile flow.

## Workflow

1. Classify the request as new .aimodel runtime work, model-authoring work, or migration from .mlmodel/.mlpackage, then state the user-visible capability and platform target.
2. Verify OS27 beta availability, framework names, entitlement or deployment assumptions, and generated source hashes before proposing concrete API names.
3. Choose the asset path first: define how the .aimodel reaches the app bundle or cache, how AIModelAsset is located, and what errors are visible to callers.
4. Define the inference contract before UI work: select the InferenceFunction, record input and output names, shapes, element types, and NDArray ownership expectations.
5. Plan specialization and cache strategy as separate phases, including cold-start behavior, warm-cache behavior, eviction, invalidation, and app-version changes.
6. Run coreai-build or the documented AOT compile flow for deployable artifacts, then keep generated output review separate from app logic changes.
7. Use Core AI Debugger, Core AI debug gauge, and Instruments to validate runtime behavior before changing model format, precision, or compute placement.

## Verification

- Run `python3 -m json.tool sources/skill-playbooks/core-ai.json` and validate any edited source manifests before relying on regenerated Core AI references.
- Run coreai-build or the documented compile command for each .aimodel target, capture warnings, and confirm the app consumes the compiled artifact expected for that platform.
- Exercise cold and warm inference paths with fixed NDArray or image fixtures, verifying input shapes, output shapes, error propagation, and cache reuse behavior.
- Inspect the model in Core AI Debugger and the Core AI debug gauge to confirm function selection, specialization state, memory footprint, and runtime device placement.
- Profile at least one cold-start and one warm-cache path with Instruments, separating asset load, specialization, compile, first inference, and steady-state inference time.

## Anti-Patterns

- Do not rename a stable Core ML path to Core AI without a concrete .aimodel delivery, runtime, and migration reason.
- Do not let UI code guess InferenceFunction names, NDArray shapes, or output semantics from a notebook or screenshot.
- Do not hide specialization or compilation cost inside the first user action unless the latency budget explicitly allows it.
- Do not treat Core AI Torch, Core AI Optimization, coreai-build, and app runtime APIs as one interchangeable toolchain layer.
- Do not commit raw Apple DocC JSON, copied WWDC transcript prose, Apple sample code blocks, Apple images, or private model artifacts.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
