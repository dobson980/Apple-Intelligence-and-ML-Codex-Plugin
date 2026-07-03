# Core AI Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 130 assigned topics
- `apple-github`: 1 assigned topics
- `coreai-optimization`: 1 assigned topics
- `coreai-torch`: 1 assigned topics
- `ml-explore-github`: 1 assigned topics
- `wwdc`: 3 assigned topics

## Implementation Playbook

### Asset Boundary

Treat AIModelAsset as the boundary between delivery and execution. Resolve the .aimodel location, validate version and presence, surface AssetError cases, and only then construct AIModel or model-facing wrappers.

### Inference Contract

Model every InferenceFunction call as a typed contract. Keep function selection, input names, output names, shape checks, and descriptor validation together so UI code never guesses model layout.

### NDArray Hygiene

Create NDArray values from explicit shape, data type, and memory-lifetime decisions. Avoid implicit image, tensor, or buffer conversions unless the descriptor and ownership rules are verified.

### Specialization Cache

Decide whether specialization happens at install, first launch, first inference, or a prewarming phase. Pair that decision with an AIModelCache policy, invalidation key, disk budget, and telemetry.

### AOT Build Artifact

Make coreai-build or the documented ahead-of-time compile step a reproducible build artifact. Record tool version, source model identity, warnings, and the app target that consumes the result.

### Authoring Pipeline

Use Core AI Torch for authoring and export assumptions, then use Core AI Optimization for size, precision, caching, and compile decisions. Keep these Python-side choices separate from app runtime code.

### Beta Guardrails

For OS27 beta APIs, isolate Core AI usage behind narrow adapters, keep availability checks near call sites, and re-check source metadata before renaming symbols or promising migration stability.

## Workflow

1. Classify the request as new .aimodel runtime work, model-authoring work, or migration from .mlmodel/.mlpackage, then state the user-visible capability and platform target.
2. Verify OS27 beta availability, framework names, entitlement or deployment assumptions, and generated source hashes before proposing concrete API names.
3. Choose the asset path first: define how the .aimodel reaches the app bundle or cache, how AIModelAsset is located, and what errors are visible to callers.
4. Define the inference contract before UI work: select the InferenceFunction, record input and output names, shapes, element types, and NDArray ownership expectations.
5. Plan specialization and cache strategy as separate phases, including cold-start behavior, warm-cache behavior, eviction, invalidation, and app-version changes.
6. Run coreai-build or the documented AOT compile flow for deployable artifacts, then keep generated output review separate from app logic changes.
7. Use Core AI Debugger, Core AI debug gauge, and Instruments to validate runtime behavior before changing model format, precision, or compute placement.

## Verification Matrix

- Run `python3 -m json.tool sources/skill-playbooks/core-ai.json` and validate any edited source manifests before relying on regenerated Core AI references.
- Run coreai-build or the documented compile command for each .aimodel target, capture warnings, and confirm the app consumes the compiled artifact expected for that platform.
- Exercise cold and warm inference paths with fixed NDArray or image fixtures, verifying input shapes, output shapes, error propagation, and cache reuse behavior.
- Inspect the model in Core AI Debugger and the Core AI debug gauge to confirm function selection, specialization state, memory footprint, and runtime device placement.
- Profile at least one cold-start and one warm-cache path with Instruments, separating asset load, specialization, compile, first inference, and steady-state inference time.
- Review OS27 beta availability notes and generated semantic hashes immediately before finalizing code or guidance that names Core AI symbols.

## Anti-Patterns

- Do not rename a stable Core ML path to Core AI without a concrete .aimodel delivery, runtime, and migration reason.
- Do not let UI code guess InferenceFunction names, NDArray shapes, or output semantics from a notebook or screenshot.
- Do not hide specialization or compilation cost inside the first user action unless the latency budget explicitly allows it.
- Do not treat Core AI Torch, Core AI Optimization, coreai-build, and app runtime APIs as one interchangeable toolchain layer.
- Do not commit raw Apple DocC JSON, copied WWDC transcript prose, Apple sample code blocks, Apple images, or private model artifacts.

## Source Reading Checklist

- Apple DocC Core AI collection topics for AIModel, AIModelAsset, InferenceFunction, InferenceFunctionDescriptor, NDArray, NDArrayDescriptor, ComputeStream, and ComputeUnitKind.
- Apple DocC Core AI articles on integrating on-device AI models, managing model specialization and caching, and compiling Core AI models ahead of time.
- Core AI Debugger and Core AI profiling topics for runtime inspection, debug gauge behavior, artifact validation, and failure triage.
- Core AI Torch documentation for model authoring and export assumptions, plus Core AI Optimization documentation for optimization, caching, and AOT compile flow.
- Generated topic-index availability notes and source-family metadata for OS27 beta constraints before naming APIs in committed code.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 137 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Core AI](https://developer.apple.com/documentation/coreai) - Core AI: Run AI models in your app on Apple silicon. Source sections include Essentials, Inference, Multidimensional arrays. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `7d39aff475de3c0846f4db75287ed09b8127fdbd531e7171afbee886d57dbb09`.
- [SpecializationOptions](https://developer.apple.com/documentation/coreai/specializationoptions) - SpecializationOptions: source relationships list Using preset options, Initializers, Instance Properties for Core AI implementation review. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `8546f488bb83420a7adb0d67d1c054e4aebcb96e4e24a4fae0fb6254d58b519c`. Signatures: `struct SpecializationOptions`.
- [AIModelCache](https://developer.apple.com/documentation/coreai/aimodelcache) - AIModelCache: A cache that stores the specialized model artifacts for inference. Source sections include Structures, Initializers, Instance Methods. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `8bb3da303b9d22e83bf746f296ab9f360d6511241edaf98c8a00e705f8e083b2`. Signatures: `class AIModelCache`.
- [NDArrayDescriptor](https://developer.apple.com/documentation/coreai/ndarraydescriptor) - NDArrayDescriptor: A description of an array’s shape, scalar type, and memory layout expectations. Source sections include Inspecting descriptor properties, Instance Properties, Instance Methods. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `5eb94bff5869db95ce6925622183a53acfd392d4639a694b9061d46f17339f4c`. Signatures: `struct NDArrayDescriptor`.
- [ComputeUnitKind](https://developer.apple.com/documentation/coreai/computeunitkind) - ComputeUnitKind: A type of hardware compute unit available for model inference. Source sections include Defining compute unit types, Checking availability. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `f005e444482a222fe9108b0f46d84c3f8db880180d5e732f41e9fb420c45f608`. Signatures: `enum ComputeUnitKind`.
- [ComputeStream](https://developer.apple.com/documentation/coreai/computestream) - ComputeStream: A stream of work to be run asynchronously. Source sections include Initializers, Instance Methods. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `db23d4c2a3c6904b7814f17dabd29e6d9db5a4d93b3baa0d68c432287baf8c44`. Signatures: `class ComputeStream`.
- [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) - InferenceFunction: A function that performs inference on input values and produces output values. Source sections include Inspecting a function, Supporting types, Classes. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `26d5bd046cafc6ce285605baeafbfbd2ee1fa48c865ac0926efdcdd2ebf8962c`. Signatures: `struct InferenceFunction`.
- [Managing model specialization and caching](https://developer.apple.com/documentation/coreai/managing-model-specialization-and-caching) - Managing model specialization and caching: Configure model specialization, manage cached assets, and reduce your app’s storage footprint. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `cd50ffff08e9098b3fdbc59284e22635bac6e34209ec2111ded7d464df595fd3`.
- [Compiling Core AI models ahead of time](https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time) - Compiling Core AI models ahead of time: Reduce on-device specialization time by compiling Core AI models at build time. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `dbe93f39ec927d3f5f29b52d742771d2aeef6f885b3c33c8714e4d20125c0f5d`.
- [AIModel](https://developer.apple.com/documentation/coreai/aimodel) - AIModel: A specialized model for running inference on a device. Source sections include Creating a model, Loading inference functions, Specializing a model. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `c85b8fb4a8f7272bdc1ed6807ac1925a9fe00a7eebd9390c05dd282639677192`. Signatures: `struct AIModel`.
- [ImageDescriptor](https://developer.apple.com/documentation/coreai/imagedescriptor) - ImageDescriptor: A description of an image’s dimensions and pixel format. Source sections include Inspecting image properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `3e212326844b7e71d030a42b1aab6149321df20825f27076b539441c1c59c112`. Signatures: `struct ImageDescriptor`.
- [Integrating on-device AI models in your app with Core AI](https://developer.apple.com/documentation/coreai/integrating-on-device-ai-models-in-your-app-with-core-ai) - Integrating on-device AI models in your app with Core AI: Power your app’s intelligent features with an on-device AI model. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `0ae7a16e22bf1801aab7eb65a6687d697759e000cd064d2d8541f58b91c32145`.
- [NDArray](https://developer.apple.com/documentation/coreai/ndarray) - NDArray: A multidimensional array of scalar values used for model inference. Source sections include Creating an array, Inspecting an array, Accessing elements. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `1624e136d9455227a8d80763a669f35b6f868c07859bf639d222daeee23fa44e`. Signatures: `struct NDArray`.
- [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) - InferenceFunctionDescriptor: A description of an inference function’s signature. Source sections include Identifying the function, Describing inputs, Describing outputs. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `7285c8e41ecd658e3507865665393a8c8ba733480b825164ef91fc92428b09bb`. Signatures: `struct InferenceFunctionDescriptor`.
- [AssetError](https://developer.apple.com/documentation/coreai/asseterror) - AssetError: An error that occurs during model asset operations. Source sections include Inspecting error information, Creating errors, Defining error types. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `1aa73d7f4044faca5faa6bdcf08d6016b8b8141149f161f89d5a06fb95b3dedc`. Signatures: `struct AssetError`.
- [InferenceValue](https://developer.apple.com/documentation/coreai/inferencevalue) - InferenceValue: A value that an inference function accepts as input or produces as output. Source sections include Inspecting a value, Creating a value, Describing values. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `d904c3db68c66f2d5f98af7609427f7c7155efaad01049b54140fbab6e6a588b`. Signatures: `struct InferenceValue`.
- [Inspecting, debugging, and profiling Core AI models](https://developer.apple.com/documentation/coreai/inspecting-debugging-and-profiling-core-ai-models) - Inspecting, debugging, and profiling Core AI models: Investigate model behavior, monitor activity, and profile performance using the Core AI tools across Xcode and the Core AI Debugger app. Source sections include Runtime monitoring and analysis, Model inspection and validation. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `6dfc2860a417884965f7699ddd8a9761c300b6b01f3f774f380da10fc172dcf7`.
- [AIModelAsset](https://developer.apple.com/documentation/coreai/aimodelasset) - AIModelAsset: An unspecialized source model asset. Source sections include Loading an asset, Inspecting an asset, Modifying an asset. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, tvOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `375258bc3fa51d6c6fbe7b1fa03f3d2f8c16187994665beef25691e5c88de74c`. Signatures: `struct AIModelAsset`.

## WWDC Corpus Notes

- [Dive into Core AI model authoring and optimization](https://developer.apple.com/videos/play/wwdc2026/325/) - Dive into Core AI model authoring and optimization: public-safe WWDC distillation uses fixture Core AI model asset loaded with declared input and output contract, expected result Core AI inference returns typed output or model-unavailable fallback, and fallback assertion missing model asset fails before runtime inference. Source family: `wwdc`. Digest: `d48590645320f1e016b5b09932b23c293a69826ef1b9b7b635cb15784b8d65a0`. Example language: `swift`. Files indexed: 3.
- [Integrate on-device AI models into your app using Core AI](https://developer.apple.com/videos/play/wwdc2026/326/) - Integrate on-device AI models into your app using Core AI: public-safe WWDC distillation uses fixture Core AI model asset loaded with declared input and output contract, expected result Core AI inference returns typed output or model-unavailable fallback, and fallback assertion missing model asset fails before runtime inference. Source family: `wwdc`. Digest: `92d5027be3c3b3debf88ae864c0fd5e27d1418435ef6a13b424ea4c96d3cb889`. Example language: `swift`. Files indexed: 3.
- [Meet Core AI](https://developer.apple.com/videos/play/wwdc2026/324/) - Meet Core AI: public-safe WWDC distillation uses fixture Core AI model asset loaded with declared input and output contract, expected result Core AI inference returns typed output or model-unavailable fallback, and fallback assertion missing model asset fails before runtime inference. Source family: `wwdc`. Digest: `2d6f1d1a8f23e31ec33b5bbc741f49b4127050c722e4df1720a577be812a3d48`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
