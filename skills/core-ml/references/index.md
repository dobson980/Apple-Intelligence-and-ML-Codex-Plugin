# Core ML Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 571 assigned topics

## Implementation Playbook

### Model Boundary

Keep MLModel loading and configuration behind a small app-owned boundary. That boundary should own compiled model lookup, MLModelConfiguration, error mapping, and lifecycle decisions.

### Feature Provider Contract

Build feature providers from the model description, not from memory. Validate required feature names, optional values, image constraints, tensor ranks, and scalar types before prediction.

### Batch Prediction

Use MLBatchProvider when the workload is naturally batched and memory can absorb the input set. Verify ordering, partial failure handling, and throughput against single prediction baselines.

### Compute Planning

Treat compute devices and MLComputePlan results as deployment data. Compare latency, memory, and energy on target hardware before forcing a device or assuming Neural Engine placement.

### Encryption Lifecycle

For encrypted models, keep key generation, model encryption, key storage, and first-load failure behavior in one reviewed flow. Test fresh installs and denied-key scenarios explicitly.

### Stateful Prediction

When a model has state, make state creation, reuse, reset, and serialization boundaries explicit. Do not share state across users, documents, or sessions without a written reason.

### Tensor Discipline

Treat MLTensor, MLMultiArray, and image conversions as typed boundaries. Record shape, rank, layout, color space, normalization, and data ownership at the conversion point.

### Migration Boundary

Keep Core AI migration separate from Core ML maintenance. A migration plan should name the new .aimodel path, API replacement, validation fixtures, performance budget, and rollback path.

## Workflow

1. Identify the model artifact type, target platforms, deployment channel, and whether the work should remain Core ML or be evaluated for Core AI migration.
2. Inspect the model description before writing app code, including input names, output names, optional features, tensor ranks, image constraints, and state requirements.
3. Choose a prediction boundary: generated model class, direct MLModel calls, custom MLFeatureProvider, MLBatchProvider, or framework integration such as Vision.
4. Configure compute intentionally by reviewing MLModelConfiguration, allowed compute devices, compute plans, fallback behavior, and battery or thermal constraints.
5. Plan packaging and security, including .mlmodel/.mlpackage source handling, compiled artifacts, encryption, key access, app thinning, and model update lifecycle.
6. Write deterministic prediction fixtures for single and batch paths, then add shape, type, missing-feature, and state-reset checks before connecting UI behavior.
7. Document the Core AI migration boundary, including what would change in artifact format, runtime APIs, optimization tooling, and deployment risk.

## Verification Matrix

- Run `python3 -m json.tool sources/skill-playbooks/core-ml.json` and validate any edited source manifests before relying on regenerated Core ML references.
- Load the .mlmodel or .mlpackage on each target platform with the intended MLModelConfiguration and confirm the model description matches expected feature names and types.
- Run deterministic single-prediction fixtures and assert output keys, tensor shapes, numeric tolerances, missing-feature behavior, and user-visible error mapping.
- Run batch prediction fixtures with MLBatchProvider, checking output ordering, memory use, partial failures, and throughput versus the single-prediction path.
- Inspect compute plans or device placement on target hardware, then profile latency, peak memory, and thermal behavior for representative inputs.
- Validate encrypted and stateful model paths with fresh install, key-unavailable, state-reset, and app-update scenarios.

## Anti-Patterns

- Do not hard-code feature names, tensor shapes, or class labels from a training notebook without checking the model description.
- Do not assume batch prediction is faster when batch creation, memory pressure, or ordering requirements dominate the workload.
- Do not force GPU or Neural Engine placement without profiling fallback behavior, memory pressure, and user-visible latency on target devices.
- Do not commit private model artifacts, encryption keys, raw Apple DocC JSON, copied Apple sample blocks, or WWDC transcript prose.
- Do not blur Core ML and Core AI migration work; changing artifact format and runtime API should be a separate reviewed decision.

## Source Reading Checklist

- Apple DocC Core ML collection topics for MLModel, MLModelConfiguration, MLFeatureProvider, MLBatchProvider, model descriptions, and prediction APIs.
- Core ML compute-device and compute-plan topics, including MLComputePlan, MLComputePlanCost, MLGPUComputeDevice, and related CPU, GPU, or Neural Engine placement metadata.
- Core ML model packaging and deployment topics for .mlmodel, .mlpackage, compiled model bundles, app thinning, model updates, and platform availability.
- Core ML encryption topics for generating model encryption keys, encrypting a model in an app, and validating runtime key-delivery behavior.
- Core ML tensor and state topics for MLTensor, MLMultiArray, MLStateConstraint, stateful prediction contracts, and migration boundaries with Core AI.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 571 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Core ML](https://developer.apple.com/documentation/coreml) - Core ML: collection metadata for Core ML; tags model-integration, compute-devices. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Hash: `41963e83c8a3`.
- [MLModelStructureProgramOperation](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramoperation) - MLModelStructureProgramOperation: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `031c1d1ba1e5`.
- [MLModelStructureProgramFunction](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramfunction) - MLModelStructureProgramFunction: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `896bfa61a7db`.
- [Encrypting a Model in Your App](https://developer.apple.com/documentation/coreml/encrypting-a-model-in-your-app) - Encrypting a Model in Your App: article metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `4df4e6f872ed`.
- [MLComputePlan](https://developer.apple.com/documentation/coreml/mlcomputeplan-1w21n) - MLComputePlan: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `cfba03bc68e9`. Signatures: `class MLComputePlan`.
- [CoreML Enumerations](https://developer.apple.com/documentation/coreml/coreml-enumerations) - CoreML Enumerations: article metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `c5e19a22a4f8`.
- [MLModelStructureNeuralNetwork](https://developer.apple.com/documentation/coreml/mlmodelstructureneuralnetwork) - MLModelStructureNeuralNetwork: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `6a2e88250a71`.
- [MLTensorRangeExpression](https://developer.apple.com/documentation/coreml/mltensorrangeexpression) - MLTensorRangeExpression: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `b5344585e529`. Signatures: `protocol MLTensorRangeExpression`.
- [MLGPUComputeDevice](https://developer.apple.com/documentation/coreml/mlgpucomputedevice) - MLGPUComputeDevice: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `f17e187fe505`. Signatures: `class MLGPUComputeDevice`.
- [MLComputePlanCost](https://developer.apple.com/documentation/coreml/mlcomputeplancost) - MLComputePlanCost: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `7b901c209ae5`.
- [Model Customization](https://developer.apple.com/documentation/coreml/model-customization) - Model Customization: article metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `77d78c8f161a`.
- [Generating a Model Encryption Key](https://developer.apple.com/documentation/coreml/generating-a-model-encryption-key) - Generating a Model Encryption Key: article metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `bb987bd9509b`.
- [MLModelStructureProgramBinding](https://developer.apple.com/documentation/coreml/mlmodelstructureprogrambinding) - MLModelStructureProgramBinding: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `a1aab6cc435d`.
- [MLComputePlan](https://developer.apple.com/documentation/coreml/mlcomputeplan-85vdw) - MLComputePlan: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `5f0f87005fc6`.
- [MLStateConstraint](https://developer.apple.com/documentation/coreml/mlstateconstraint) - MLStateConstraint: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `992997c2e2b7`. Signatures: `class MLStateConstraint`.
- [MLComputeDeviceProtocol](https://developer.apple.com/documentation/coreml/mlcomputedeviceprotocol) - MLComputeDeviceProtocol: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `75457f272c7d`. Signatures: `protocol MLComputeDeviceProtocol`.
- [MLArrayBatchProvider](https://developer.apple.com/documentation/coreml/mlarraybatchprovider) - MLArrayBatchProvider: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `4844c5208718`. Signatures: `class MLArrayBatchProvider`.
- [MLModelStructureProgramArgument](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramargument) - MLModelStructureProgramArgument: symbol metadata for Core ML; tags model-integration, compute-devices. Availability: Availability absent in metadata. Hash: `f381dd5cd264`.

## WWDC Corpus Notes

- No local WWDC sessions are assigned to this skill.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
