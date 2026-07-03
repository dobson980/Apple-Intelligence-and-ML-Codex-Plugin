# Apple AI Performance Debugging Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 475 assigned topics
- `coreai-optimization`: 1 assigned topics
- `wwdc`: 1 assigned topics

## Implementation Playbook

### Latency Budget

Set separate budgets for launch, model load, first useful output, steady-state output, and tool calls. A single average hides the phase that users actually feel.

### Trace Markers

Add lightweight signposts or equivalent timing markers around app-owned work so Instruments data can separate framework runtime from prompt building, decoding, I/O, and UI updates.

### FoundationModels Instrument

Use the FoundationModels instrument when diagnosing session, prompt, generation, and tool-call behavior. Compare trace phases with app signposts before changing prompt or tool design.

### Core AI Gauge

Use the Core AI debug gauge and Core AI Debugger to inspect specialization, cache use, device placement, and memory behavior before changing .aimodel packaging or optimization settings.

### Model Size Budget

Track model size as a runtime variable, not just a download concern. Record compressed size, installed size, compiled size, cache growth, and memory residency after first use.

### Background Work

For iOS, design background execution around declared system allowances and short resumable work. For macOS, still measure energy, memory pressure, and user-visible responsiveness.

### Regression Ledger

Keep a small table of hardware, OS build, app build, model identity, trace date, latency, peak memory, and model size so future optimization claims can be checked.

## Workflow

1. Define the user-visible budget first, including launch delay, first response, per-token or per-output latency, tool-call delay, peak memory, and acceptable background behavior.
2. Break the feature into phases before measuring: asset lookup, model load, prompt or input preparation, specialization, cache lookup, inference, generation, tool calls, and post-processing.
3. Capture a baseline on representative hardware with Instruments and framework-specific diagnostics, keeping simulator traces separate from device evidence.
4. Use the FoundationModels instrument, Core AI debug gauge, Core AI Debugger, MLComputePlan, or signposts to assign time and memory to a specific framework phase.
5. Compare cold-start, warm-cache, foreground, background, low-power, and memory-pressure scenarios before choosing caching, compression, AOT compile, or scheduling changes.
6. Apply one optimization at a time, record the trace and model-size delta, and keep quality, correctness, and privacy validation in the same review loop.
7. Write the final diagnosis as evidence: hardware, OS build, app build, model identity, trace type, before and after numbers, and remaining resource risks.

## Verification Matrix

- Run python3 -m json.tool on the playbook and any source manifest edits that mention performance debugging before relying on generated references.
- Capture an Instruments baseline on target hardware with enough duration to include model load, first result, steady-state work, and cleanup.
- Capture a framework-specific trace with the FoundationModels instrument, Core AI debug gauge, Core AI Debugger, or MLComputePlan data when that framework is in the path.
- Measure cold-start and warm-cache latency separately, including asset lookup, specialization, AOT compiled artifact use, first inference, and steady-state inference.
- Measure peak and retained memory, cache size, installed model size, and post-cleanup footprint under representative input sizes.
- Validate iOS background behavior and macOS resource behavior separately, including cancellation, suspension, low-power mode, memory pressure, and app lifecycle transitions.

## Anti-Patterns

- Do not optimize prompt text, model format, or compute placement before a trace identifies the phase that owns the delay.
- Do not treat simulator traces, desktop-only traces, or one high-end device as proof of iOS and macOS production behavior.
- Do not merge model load, specialization, generation, tool calls, and UI rendering into one timer and call it inference latency.
- Do not move heavy AI work into background execution without checking platform lifecycle limits, cancellation, energy, and user expectations.
- Do not shrink or quantize a model without rechecking accuracy, safety behavior, cache effects, installed size, and rollback options.

## Source Reading Checklist

- Foundation Models performance and Instruments topics, especially the FoundationModels instrument, session timing, prompt handling, tool-call timing, and generation phases.
- Core AI inspecting, debugging, and profiling topics, including Core AI Debugger, Core AI debug gauge, specialization state, cache state, and runtime device placement.
- Core AI Optimization topics for model size, precision, caching, ahead-of-time compilation, and latency versus quality tradeoffs.
- Core ML compute-plan and compute-device topics for CPU, GPU, Neural Engine, memory, thermal, and fallback behavior when Core ML participates in the feature.
- Platform resource topics for iOS background execution, macOS energy behavior, memory pressure, app lifecycle, and work scheduling constraints.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 477 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Foundation Models](https://developer.apple.com/documentation/foundationmodels) - Foundation Models: Perform tasks with models that specialize in language understanding, structured output, and tool calling. Source sections include Essentials, Sessions and prompts, Prompt attachments. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `2e5ef7a9cc7f82cc473e8fa9f36613754179e33afb30498e5d1d3afe917439a0`.
- [LanguageModelSession.Profile](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/profile) - LanguageModelSession.Profile: A profile that contains dynamic instructions. Source sections include Creating a profile. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `96d8c396fb3da6445496b315f2c77c5cfb633d40678df1778e727feb8e116fbb`. Signatures: `struct Profile`.
- [LanguageModelExecutorGenerationChannel](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel) - LanguageModelExecutorGenerationChannel: A type you use to send model output deltas and updates to the framework. Source sections include Creating a channel instance, Sending an event, Accessing the event types. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `11d774a44572afb770bfc457e30775f0c1ac48161212c89ede617f4b4be38bd4`. Signatures: `struct LanguageModelExecutorGenerationChannel`.
- [ConvertibleToGeneratedContent](https://developer.apple.com/documentation/foundationmodels/convertibletogeneratedcontent) - ConvertibleToGeneratedContent: A type that can be converted to generated content. Source sections include Getting the generated content. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `bee6efd58d052b97b597e16058f910b762dfc8f2965df9513776d4c875e77841`. Signatures: `protocol ConvertibleToGeneratedContent`.
- [LanguageModelCapabilities](https://developer.apple.com/documentation/foundationmodels/languagemodelcapabilities) - LanguageModelCapabilities: A set of capabilities that a language model provides. Source sections include Creating an instance, Inspecting model capabilities. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `b1a02ec3ff9439eb7400fcb77767c40454bc166babdd0fc87c8b87de45b675d6`. Signatures: `struct LanguageModelCapabilities`.
- [Improving the safety of generative model output](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) - Improving the safety of generative model output: Create generative experiences that appropriately handle sensitive inputs and respect people. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `198aea71fd99d29436866bf6155f2b44726078e93abe207aafa557b2a972e9d8`.
- [LanguageModelSession](https://developer.apple.com/documentation/foundationmodels/languagemodelsession) - LanguageModelSession: An object that represents a session that interacts with a language model. Source sections include Creating a session, Creating a session with a dynamic profile, Preloading the model. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `e9d39bb7f99987d5ffe18da907ae7cdaf6312c49a7e26fdca86babc5cd0475ef`. Signatures: `class LanguageModelSession`.
- [DynamicInstructionsForEach](https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsforeach) - DynamicInstructionsForEach: source relationships list Creating an instance for Foundation Models implementation review. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `b596519934c7d770774b98b3db28edf328bd89a0801fbe7f6be1d658bf9c9910`. Signatures: `struct DynamicInstructionsForEach`.
- [Generating content and performing tasks with Foundation Models](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) - Generating content and performing tasks with Foundation Models: Enhance the experience in your app by prompting an on-device large language model. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `98d08d2912f37cd7cd1fef444363678db210a3f99142e701f4d79f9643ac9b56`.
- [Instructions](https://developer.apple.com/documentation/foundationmodels/instructions) - Instructions: Details you provide that define the model’s intended behavior on prompts. Source sections include Creating instructions. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `50ff2a8812d45ef9a25a5f970efe92b92c6ec5c6d71dbc99a44b0c07b09491d9`. Signatures: `struct Instructions`.
- [Origami: Crafting a dynamic tutorial for Apple Intelligence](https://developer.apple.com/documentation/foundationmodels/origami-crafting-a-dynamic-tutorial-for-apple-intelligence) - Origami: Crafting a dynamic tutorial for Apple Intelligence: Build interactive experiences with Foundation Models and Private Cloud Compute using multimodal prompts. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, Xcode. Availability evidence: `beta-mentioned`. Hash: `b95ae0c83c4f39bdf9b6382557b9691b1d18b841db86cd390e3b85b5f6ad32c7`.
- [Generating Swift data structures with guided generation](https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation) - Generating Swift data structures with guided generation: Create robust apps by describing output you want programmatically. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `67fe91f29018cfe0180624c4f6122f1baee80ba9e5d3be630346892a63ef0a2b`.
- [Managing the context window](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window) - Managing the context window: Optimize your app’s token usage when prompting a model with the Foundation Models framework. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `bee46c99bf5879e399df35e30e850c2efe6077b348844fdda3d8d1ae737052ad`.
- [ImageAttachmentContent](https://developer.apple.com/documentation/foundationmodels/imageattachmentcontent) - ImageAttachmentContent: A type that holds image data. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `a89de8cb57d3304be81c2eb431b4e759123b1e1fefec14584fee770eebbce386`. Signatures: `struct ImageAttachmentContent`.
- [LanguageModelExecutor](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutor) - LanguageModelExecutor: A protocol that defines the interface for responding to session requests. Source sections include Creating an executor, Prewarming the model, Handling the response. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `c1538252ab0db91c8c327400a349774102c7c2109781f295221d2102709e93ee`. Signatures: `protocol LanguageModelExecutor`.
- [Categorizing and organizing data with content tags](https://developer.apple.com/documentation/foundationmodels/categorizing-and-organizing-data-with-content-tags) - Categorizing and organizing data with content tags: Identify topics, actions, objects, and emotions in input text with a content tagging model. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `4769f073d8fdc6bfdb0ebc2d70f5672bce0a7a680ba383e49e847a7e22d714bd`.
- [AttachmentContent](https://developer.apple.com/documentation/foundationmodels/attachmentcontent) - AttachmentContent: A type that you use as the content of an attachment. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS, watchOS. Availability evidence: `beta-mentioned`. Hash: `21aa78a23d18f4658f895591252b2f3ab9991534fca74f7dad1b5a4081eb1082`. Signatures: `protocol AttachmentContent`.
- [Optimizing key-value caching in language model sessions](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions) - Optimizing key-value caching in language model sessions: Prevent repeated token processing by preserving the cached state across turns. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `59061fc78a42e65382dcb5c4b0547da347e20d0764f284e066e485b931e12859`.

## WWDC Corpus Notes

- [Debug and profile agentic app experiences with Instruments](https://developer.apple.com/videos/play/wwdc2026/243/) - Debug and profile agentic app experiences with Instruments: public-safe WWDC distillation uses fixture LanguageModelSession run captured with Instruments/signposts, expected result trace records latency and model-call boundaries, and fallback assertion profiling run records unavailable model state without issuing generation. Source family: `wwdc`. Digest: `0c1f4d548be34973c80f9a34908320e2f5ae123802dbccf2e340bb959441da41`. Example language: `none`. Files indexed: 2.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
