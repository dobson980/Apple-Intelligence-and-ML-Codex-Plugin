# Core ML Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 570 assigned topics
- `wwdc`: 3 assigned topics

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
- Showing 18 of 573 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Core ML](https://developer.apple.com/documentation/coreml) - Core ML: Integrate machine learning models into your app. Source sections include Core ML models, Model inputs and outputs, App integration. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `d3e4a71c8b2ca0aa98de06bd9c31647931a05b4a1fe55380233192a8107c0254`.
- [MLModelStructureProgramOperation](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramoperation) - MLModelStructureProgramOperation: A class representing an Operation in a Program. Source sections include Accessing the program operation properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `5c56bb900d654b2308b7dffd9172ec5a1b4206d989e8ea98d868a38c5c03a94a`.
- [MLModelStructureProgramFunction](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramfunction) - MLModelStructureProgramFunction: A class representing a function in the Program. Source sections include Accessing the program function properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `293e2b5139104febd0a22aed5c3e1dee2861e350fa7f707f21e8fda3e71a268b`.
- [Encrypting a Model in Your App](https://developer.apple.com/documentation/coreml/encrypting-a-model-in-your-app) - Encrypting a Model in Your App: Encrypt your app’s built-in model at compile time by adding a compiler flag. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `720d1f15fc1544e046c389e5ce85c848637314b10a893ea53b63ced1159c7398`.
- [MLComputePlan](https://developer.apple.com/documentation/coreml/mlcomputeplan-1w21n) - MLComputePlan: A class representing the compute plan of a model. Source sections include Loading a compute plan, Getting the model structure, Getting the device usage. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `1e2c95b5160426de0aa17e52da74206a1e5361446490266fb07340839cb4bbcc`. Signatures: `class MLComputePlan`.
- [CoreML Enumerations](https://developer.apple.com/documentation/coreml/coreml-enumerations) - CoreML Enumerations: source relationships list Enumerations for Core ML implementation review. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `e15fd29bca36d756a8243c9730439ab3b738e1bc356fbe3365102b6c67a8c79f`.
- [MLModelStructureNeuralNetwork](https://developer.apple.com/documentation/coreml/mlmodelstructureneuralnetwork) - MLModelStructureNeuralNetwork: A class representing the structure of a NeuralNetwork model. Source sections include Accessing the layers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `0725aab3809c878ed2280de4da1ff63f8c05570bc3e35f043eeb9923c272ab8a`.
- [MLTensorRangeExpression](https://developer.apple.com/documentation/coreml/mltensorrangeexpression) - MLTensorRangeExpression: A type that can be used to slice a dimension of a tensor. Don’t use this type directly. Source sections include Expanding and squeezing the tensor, Slicing the tensor. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `b1a91f1b28eb9a546e874f596f716a462e7fd7adfd1ccd9de0ebcefcb4b54bcc`. Signatures: `protocol MLTensorRangeExpression`.
- [MLGPUComputeDevice](https://developer.apple.com/documentation/coreml/mlgpucomputedevice) - MLGPUComputeDevice: An object that represents a GPU compute device. Source sections include Getting the metal device. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `112da253f434dc5a6f979bf3f03c2380627189808c70ceae6ab89e7339af76d4`. Signatures: `class MLGPUComputeDevice`.
- [MLComputePlanCost](https://developer.apple.com/documentation/coreml/mlcomputeplancost) - MLComputePlanCost: A class that represents the estimated cost of executing a layer or operation. Source sections include Accessing the weight. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `3b32c602ec875e80d7d099273a8f8a064df291ee2d1cf9a6dd4bae9812eac639`.
- [Model Customization](https://developer.apple.com/documentation/coreml/model-customization) - Model Customization: Expand and modify your model with new layers. Source sections include Model file size, Custom model layers, Custom models. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `7a5837ec9a70c073e7a576739bde511badea035dcb9b80edbdd28807f87dba50`.
- [Generating a Model Encryption Key](https://developer.apple.com/documentation/coreml/generating-a-model-encryption-key) - Generating a Model Encryption Key: Create a model encryption key to encrypt a compiled model or model archive. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `ace5ab1281286baca0966bc3d1f7b0201d430e6fcc7fe7207d3890f04a9222ce`.
- [MLModelStructureProgramBinding](https://developer.apple.com/documentation/coreml/mlmodelstructureprogrambinding) - MLModelStructureProgramBinding: A class representing a binding in the Program. Source sections include Accessing the program binding properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `2680c2d03f022bcfc9ef40b77b024b44c295dc67a3a4985d67b1c696edc1e59e`.
- [MLComputePlan](https://developer.apple.com/documentation/coreml/mlcomputeplan-85vdw) - MLComputePlan: A class describing the plan for executing a model. Source sections include Loading a compute plan, Getting the model structure, Getting the device usage. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `ca25c1ff63ba9b2d17a609e8e14c97c10d9eacff901dea4a1215d8dfdfba0f29`.
- [MLStateConstraint](https://developer.apple.com/documentation/coreml/mlstateconstraint) - MLStateConstraint: Constraint of a state feature value. Source sections include Inspecting a state constraint, Initializers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `05583de168578c30026d857cbc7467093469cbd00e22786ca524266b08ed9e2b`. Signatures: `class MLStateConstraint`.
- [MLComputeDeviceProtocol](https://developer.apple.com/documentation/coreml/mlcomputedeviceprotocol) - MLComputeDeviceProtocol: An interface that represents a compute device type. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `856b7a00b457c57344ebb2c6b0a74ac20dc10c35909db3ec6ed329c2b261c6b9`. Signatures: `protocol MLComputeDeviceProtocol`.
- [MLArrayBatchProvider](https://developer.apple.com/documentation/coreml/mlarraybatchprovider) - MLArrayBatchProvider: A convenience wrapper for batches of feature providers. Source sections include Creating a batch provider, Accessing the feature providers, Initializers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `168e17e12bda00ae59d61782707dbb3845348f0a49a19baa7c136c1744274d99`. Signatures: `class MLArrayBatchProvider`.
- [MLModelStructureProgramArgument](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramargument) - MLModelStructureProgramArgument: A class representing an argument in the Program. Source sections include Accessing the bindings. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `metadata-present`. Hash: `36aeb2224998493a8dcba973edd3e95cdda9487db36771a62e7d6254beaf043f`.

## WWDC Corpus Notes

- [Dive into Core AI model authoring and optimization](https://developer.apple.com/videos/play/wwdc2026/325/) - Dive into Core AI model authoring and optimization: public-safe WWDC distillation uses fixture Core AI model asset loaded with declared input and output contract, expected result Core AI inference returns typed output or model-unavailable fallback, and fallback assertion missing model asset fails before runtime inference. Source family: `wwdc`. Digest: `d48590645320f1e016b5b09932b23c293a69826ef1b9b7b635cb15784b8d65a0`. Example language: `swift`. Files indexed: 3.
- [Integrate on-device AI models into your app using Core AI](https://developer.apple.com/videos/play/wwdc2026/326/) - Integrate on-device AI models into your app using Core AI: public-safe WWDC distillation uses fixture Core AI model asset loaded with declared input and output contract, expected result Core AI inference returns typed output or model-unavailable fallback, and fallback assertion missing model asset fails before runtime inference. Source family: `wwdc`. Digest: `92d5027be3c3b3debf88ae864c0fd5e27d1418435ef6a13b424ea4c96d3cb889`. Example language: `swift`. Files indexed: 3.
- [Meet Core AI](https://developer.apple.com/videos/play/wwdc2026/324/) - Meet Core AI: public-safe WWDC distillation uses fixture Core AI model asset loaded with declared input and output contract, expected result Core AI inference returns typed output or model-unavailable fallback, and fallback assertion missing model asset fails before runtime inference. Source family: `wwdc`. Digest: `2d6f1d1a8f23e31ec33b5bbc741f49b4127050c722e4df1720a577be812a3d48`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
