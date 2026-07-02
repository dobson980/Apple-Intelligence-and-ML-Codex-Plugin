---
name: apple-ai-performance-debugging
description: "Apple AI performance debugging workflows for Instruments, Foundation Models profiling, Core AI debugging, memory, latency, model size, and deployment guidance."
---

# Apple AI Performance Debugging

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Use when an Apple AI feature has latency, memory, energy, model size, or responsiveness problems that need measured diagnosis.
- Use when profiling Foundation Models, Core AI, or Core ML execution with Instruments, the FoundationModels instrument, or the Core AI debug gauge.
- Use when deciding whether caching, AOT compilation, model compression, background execution, or runtime device placement will improve user-visible behavior.
- Use when reviewing iOS and macOS resource behavior for model loading, generation, tool calls, inference, or long-running AI work.

## Required Source Reading

- Foundation Models performance and Instruments topics, especially the FoundationModels instrument, session timing, prompt handling, tool-call timing, and generation phases.
- Core AI inspecting, debugging, and profiling topics, including Core AI Debugger, Core AI debug gauge, specialization state, cache state, and runtime device placement.
- Core AI Optimization topics for model size, precision, caching, ahead-of-time compilation, and latency versus quality tradeoffs.
- Core ML compute-plan and compute-device topics for CPU, GPU, Neural Engine, memory, thermal, and fallback behavior when Core ML participates in the feature.

## Workflow

1. Define the user-visible budget first, including launch delay, first response, per-token or per-output latency, tool-call delay, peak memory, and acceptable background behavior.
2. Break the feature into phases before measuring: asset lookup, model load, prompt or input preparation, specialization, cache lookup, inference, generation, tool calls, and post-processing.
3. Capture a baseline on representative hardware with Instruments and framework-specific diagnostics, keeping simulator traces separate from device evidence.
4. Use the FoundationModels instrument, Core AI debug gauge, Core AI Debugger, MLComputePlan, or signposts to assign time and memory to a specific framework phase.
5. Compare cold-start, warm-cache, foreground, background, low-power, and memory-pressure scenarios before choosing caching, compression, AOT compile, or scheduling changes.
6. Apply one optimization at a time, record the trace and model-size delta, and keep quality, correctness, and privacy validation in the same review loop.
7. Write the final diagnosis as evidence: hardware, OS build, app build, model identity, trace type, before and after numbers, and remaining resource risks.

## Verification

- Run python3 -m json.tool on the playbook and any source manifest edits that mention performance debugging before relying on generated references.
- Capture an Instruments baseline on target hardware with enough duration to include model load, first result, steady-state work, and cleanup.
- Capture a framework-specific trace with the FoundationModels instrument, Core AI debug gauge, Core AI Debugger, or MLComputePlan data when that framework is in the path.
- Measure cold-start and warm-cache latency separately, including asset lookup, specialization, AOT compiled artifact use, first inference, and steady-state inference.
- Measure peak and retained memory, cache size, installed model size, and post-cleanup footprint under representative input sizes.

## Anti-Patterns

- Do not optimize prompt text, model format, or compute placement before a trace identifies the phase that owns the delay.
- Do not treat simulator traces, desktop-only traces, or one high-end device as proof of iOS and macOS production behavior.
- Do not merge model load, specialization, generation, tool calls, and UI rendering into one timer and call it inference latency.
- Do not move heavy AI work into background execution without checking platform lifecycle limits, cancellation, energy, and user expectations.
- Do not shrink or quantize a model without rechecking accuracy, safety behavior, cache effects, installed size, and rollback options.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
