# Apple AI Performance Debugging Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 477 assigned topics
- `coreai-optimization`: 1 assigned topics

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
- Showing 18 of 478 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Foundation Models](https://developer.apple.com/documentation/foundationmodels) - Foundation Models is tracked as a collection source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Availability metadata present for iOS, iPadOS, Mac Catalyst, macOS. Hash: `32a124b6221f`.
- [LanguageModelSession.Profile](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/profile) - LanguageModelSession.Profile is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `6074dee8d4a2`. Signatures: `struct Profile`.
- [LanguageModelExecutorGenerationChannel](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationchannel) - LanguageModelExecutorGenerationChannel is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e3a7bc7c0ac0`. Signatures: `struct LanguageModelExecutorGenerationChannel`.
- [ConvertibleToGeneratedContent](https://developer.apple.com/documentation/foundationmodels/convertibletogeneratedcontent) - ConvertibleToGeneratedContent is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `d304e6d817f1`. Signatures: `protocol ConvertibleToGeneratedContent`.
- [LanguageModelCapabilities](https://developer.apple.com/documentation/foundationmodels/languagemodelcapabilities) - LanguageModelCapabilities is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `51aec26058d1`. Signatures: `struct LanguageModelCapabilities`.
- [Improving the safety of generative model output](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) - Improving the safety of generative model output is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `b02eadcd47f5`.
- [LanguageModelSession](https://developer.apple.com/documentation/foundationmodels/languagemodelsession) - LanguageModelSession is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `2aaef6a1ae91`. Signatures: `class LanguageModelSession`.
- [DynamicInstructionsForEach](https://developer.apple.com/documentation/foundationmodels/dynamicinstructionsforeach) - DynamicInstructionsForEach is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `4f47f6d04dbf`. Signatures: `struct DynamicInstructionsForEach`.
- [Generating content and performing tasks with Foundation Models](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) - Generating content and performing tasks with Foundation Models is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e40a51547106`.
- [Instructions](https://developer.apple.com/documentation/foundationmodels/instructions) - Instructions is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `67b18da4ef55`. Signatures: `struct Instructions`.
- [Origami: Crafting a dynamic tutorial for Apple Intelligence](https://developer.apple.com/documentation/foundationmodels/origami-crafting-a-dynamic-tutorial-for-apple-intelligence) - Origami: Crafting a dynamic tutorial for Apple Intelligence is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `c650aad1b310`.
- [Generating Swift data structures with guided generation](https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation) - Generating Swift data structures with guided generation is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `a17937f107ff`.
- [Managing the context window](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window) - Managing the context window is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `2d5219a55d48`.
- [ImageAttachmentContent](https://developer.apple.com/documentation/foundationmodels/imageattachmentcontent) - ImageAttachmentContent is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `6242c5a37764`. Signatures: `struct ImageAttachmentContent`.
- [LanguageModelExecutor](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutor) - LanguageModelExecutor is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0faf306eb45b`. Signatures: `protocol LanguageModelExecutor`.
- [Categorizing and organizing data with content tags](https://developer.apple.com/documentation/foundationmodels/categorizing-and-organizing-data-with-content-tags) - Categorizing and organizing data with content tags is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `42a31e0251ff`.
- [AttachmentContent](https://developer.apple.com/documentation/foundationmodels/attachmentcontent) - AttachmentContent is tracked as a symbol source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0c93f79e7ef4`. Signatures: `protocol AttachmentContent`.
- [Optimizing key-value caching in language model sessions](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions) - Optimizing key-value caching in language model sessions is tracked as a article source for Foundation Models. Use the linked source to verify availability, API shape, and sessions, guided-generation, tools, pcc before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `618379d1e30e`.

## WWDC Corpus Notes

- [Debug and profile agentic app experiences with Instruments](https://developer.apple.com/documentation/FoundationModels/analyzing-the-runtime-performance-of-your-foundation-models-app) - Distilled local WWDC corpus note for Debug and profile agentic app experiences with Instruments; use it for performance, debugging implementation context without copying transcript prose. Source family: `wwdc`. Digest: `8404ec0c693e`. Example language: `none`. Files indexed: 2.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
