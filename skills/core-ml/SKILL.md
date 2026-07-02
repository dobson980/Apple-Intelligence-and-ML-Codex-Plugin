---
name: core-ml
description: "Core ML workflows for model integration, inputs and outputs, compute devices and plans, model encryption, state, tensors, deployment, and migration boundaries with Core AI."
---

# Core ML

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Use when integrating a .mlmodel or .mlpackage into an app through MLModel, generated model classes, or custom feature providers.
- Use when designing input and output mapping for feature providers, tensors, multi-array data, images, dictionaries, or batch prediction.
- Use when selecting compute devices, reviewing MLComputePlan output, or debugging CPU, GPU, Neural Engine, memory, and battery tradeoffs.
- Use when handling model encryption, stateful models, deployment packaging, or migration boundaries with Core AI .aimodel work.

## Required Source Reading

- Apple DocC Core ML collection topics for MLModel, MLModelConfiguration, MLFeatureProvider, MLBatchProvider, model descriptions, and prediction APIs.
- Core ML compute-device and compute-plan topics, including MLComputePlan, MLComputePlanCost, MLGPUComputeDevice, and related CPU, GPU, or Neural Engine placement metadata.
- Core ML model packaging and deployment topics for .mlmodel, .mlpackage, compiled model bundles, app thinning, model updates, and platform availability.
- Core ML encryption topics for generating model encryption keys, encrypting a model in an app, and validating runtime key-delivery behavior.

## Workflow

1. Identify the model artifact type, target platforms, deployment channel, and whether the work should remain Core ML or be evaluated for Core AI migration.
2. Inspect the model description before writing app code, including input names, output names, optional features, tensor ranks, image constraints, and state requirements.
3. Choose a prediction boundary: generated model class, direct MLModel calls, custom MLFeatureProvider, MLBatchProvider, or framework integration such as Vision.
4. Configure compute intentionally by reviewing MLModelConfiguration, allowed compute devices, compute plans, fallback behavior, and battery or thermal constraints.
5. Plan packaging and security, including .mlmodel/.mlpackage source handling, compiled artifacts, encryption, key access, app thinning, and model update lifecycle.
6. Write deterministic prediction fixtures for single and batch paths, then add shape, type, missing-feature, and state-reset checks before connecting UI behavior.
7. Document the Core AI migration boundary, including what would change in artifact format, runtime APIs, optimization tooling, and deployment risk.

## Verification

- Run `python3 -m json.tool sources/skill-playbooks/core-ml.json` and validate any edited source manifests before relying on regenerated Core ML references.
- Load the .mlmodel or .mlpackage on each target platform with the intended MLModelConfiguration and confirm the model description matches expected feature names and types.
- Run deterministic single-prediction fixtures and assert output keys, tensor shapes, numeric tolerances, missing-feature behavior, and user-visible error mapping.
- Run batch prediction fixtures with MLBatchProvider, checking output ordering, memory use, partial failures, and throughput versus the single-prediction path.
- Inspect compute plans or device placement on target hardware, then profile latency, peak memory, and thermal behavior for representative inputs.

## Anti-Patterns

- Do not hard-code feature names, tensor shapes, or class labels from a training notebook without checking the model description.
- Do not assume batch prediction is faster when batch creation, memory pressure, or ordering requirements dominate the workload.
- Do not force GPU or Neural Engine placement without profiling fallback behavior, memory pressure, and user-visible latency on target devices.
- Do not commit private model artifacts, encryption keys, raw Apple DocC JSON, copied Apple sample blocks, or WWDC transcript prose.
- Do not blur Core ML and Core AI migration work; changing artifact format and runtime API should be a separate reviewed decision.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
