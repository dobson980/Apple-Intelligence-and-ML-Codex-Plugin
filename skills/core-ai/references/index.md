# Core AI Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 132 assigned topics
- `apple-github`: 1 assigned topics
- `coreai-optimization`: 1 assigned topics
- `coreai-torch`: 1 assigned topics
- `ml-explore-github`: 1 assigned topics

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
- Showing 18 of 136 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Core AI](https://developer.apple.com/documentation/coreai) - Core AI: collection metadata for Core AI; tags aimodel, runtime. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, tvOS, visionOS. Hash: `9ed7cb851cb5`.
- [SpecializationOptions](https://developer.apple.com/documentation/coreai/specializationoptions) - SpecializationOptions: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `d432a5f34a72`. Signatures: `struct SpecializationOptions`.
- [AIModelCache](https://developer.apple.com/documentation/coreai/aimodelcache) - AIModelCache: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `afedefadb954`. Signatures: `class AIModelCache`.
- [NDArrayDescriptor](https://developer.apple.com/documentation/coreai/ndarraydescriptor) - NDArrayDescriptor: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `e89c7f33c1a8`. Signatures: `struct NDArrayDescriptor`.
- [ComputeUnitKind](https://developer.apple.com/documentation/coreai/computeunitkind) - ComputeUnitKind: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `4db5338d2ef1`.
- [ComputeStream](https://developer.apple.com/documentation/coreai/computestream) - ComputeStream: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `cbb89132ed3d`. Signatures: `class ComputeStream`.
- [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) - InferenceFunction: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `af1a262a9376`. Signatures: `struct InferenceFunction`.
- [Managing model specialization and caching](https://developer.apple.com/documentation/coreai/managing-model-specialization-and-caching) - Managing model specialization and caching: article metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `620bbf7cb7be`.
- [Compiling Core AI models ahead of time](https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time) - Compiling Core AI models ahead of time: article metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `ad549d3df9eb`.
- [AIModel](https://developer.apple.com/documentation/coreai/aimodel) - AIModel: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `460ea7bc156e`. Signatures: `struct AIModel`.
- [ImageDescriptor](https://developer.apple.com/documentation/coreai/imagedescriptor) - ImageDescriptor: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `8ed98eb5f4d7`. Signatures: `struct ImageDescriptor`.
- [Integrating on-device AI models in your app with Core AI](https://developer.apple.com/documentation/coreai/integrating-on-device-ai-models-in-your-app-with-core-ai) - Integrating on-device AI models in your app with Core AI: article metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `e6ba644f19bb`.
- [NDArray](https://developer.apple.com/documentation/coreai/ndarray) - NDArray: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `27f10fad7282`. Signatures: `struct NDArray`.
- [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) - InferenceFunctionDescriptor: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `840f2d6d95fa`. Signatures: `struct InferenceFunctionDescriptor`.
- [AssetError](https://developer.apple.com/documentation/coreai/asseterror) - AssetError: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `b8b7902d48e1`. Signatures: `struct AssetError`.
- [InferenceValue](https://developer.apple.com/documentation/coreai/inferencevalue) - InferenceValue: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `00af70be5b97`. Signatures: `struct InferenceValue`.
- [Inspecting, debugging, and profiling Core AI models](https://developer.apple.com/documentation/coreai/inspecting-debugging-and-profiling-core-ai-models) - Inspecting, debugging, and profiling Core AI models: article metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `dc603441693c`.
- [AIModelAsset](https://developer.apple.com/documentation/coreai/aimodelasset) - AIModelAsset: symbol metadata for Core AI; tags aimodel, runtime. Availability: Availability absent in metadata. Hash: `e00af52642b4`. Signatures: `struct AIModelAsset`.

## WWDC Corpus Notes

- [Dive into Core AI model authoring and optimization](https://apple.github.io/coreai-torch/main/) - Content-derived cues for Dive into Core AI model authoring and optimization: define export pytorch model; import torch; define simple model; class mlp; def init. Use Dive into Core AI model authoring and optimization to plan core-ai, runtime work around define export pytorch model, import torch. Source family: `wwdc`. Digest: `bf2db80f1b07`. Example language: `swift`. Files indexed: 3.
- [Integrate on-device AI models into your app using Core AI](https://apple.github.io/coreai-torch/main/) - Content-derived cues for Integrate on-device AI models into your app using Core AI: load run sam3 image; import coreaiimagesegmenter; let segmenter try await; let response try await; let mask response. Use Integrate on-device AI models into your app using Cor... to plan core-ai, runtime work around load run sam3 image, import coreaiimagesegmenter. Source family: `wwdc`. Digest: `7b2008ed638e`. Example language: `swift`. Files indexed: 3.
- [Meet Core AI](https://apple.github.io/coreai-torch/main/) - Content-derived cues for Meet Core AI: name ben engineer core; today giving introduction core; showing how add intelligent; advancing faster than ever; new models capabilities previously. Use Meet Core AI to plan core-ai, runtime work around name ben engineer core, today giving introduction core. Source family: `wwdc`. Digest: `aeb6c46368b7`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
