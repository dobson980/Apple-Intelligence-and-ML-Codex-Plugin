---
name: evaluations
description: "Evaluations workflows for datasets, metrics, model-as-judge checks, tool-call evaluation, prompt hill-climbing, and Swift Testing integration."
---

# Evaluations

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Design datasets, metrics, and evaluators for an Apple Intelligence feature before changing prompts or model configuration.
- Add model-as-judge checks with rubrics, calibration examples, and human-review fallbacks for language model responses.
- Evaluate tool-calling behavior separately from final-answer prose, including tool names, arguments, order, and side effects.
- Integrate evaluation results with Swift Testing, CI regression gates, and release decisions for prompt-sensitive workflows.

## Required Source Reading

- Evaluations collection and effective-evaluation topics: verify core concepts, availability, dataset shape, metrics, and pass thresholds.
- Dataset design, synthetic dataset, and Loader topics: verify sample coverage, fixture loading, generated data limits, and holdout rules.
- Language response evaluation topics: verify ScoreDimension, MetricsAggregator, EvaluationResult, expected columns, and response columns.
- Tool-call evaluation topics: verify ToolCallEvaluator, TrajectoryExpectation, expected tool arguments, order, and failure reporting.

## Workflow

1. Write the behavior contract first: user task, acceptable answer, unacceptable answer, tool expectations, privacy limits, and release threshold.
2. Build datasets with representative, edge, adversarial, locale, accessibility, and privacy-redacted cases, then separate development and holdout sets.
3. Select metrics that match failure modes, such as exact fields, semantic quality, refusal behavior, latency, tool-call accuracy, and safety outcomes.
4. Create evaluators with deterministic checks where possible and model-as-judge rubrics only where deterministic assertions are insufficient.
5. Calibrate model-as-judge prompts with labeled examples, disagreement review, and a human fallback for ambiguous or high-risk failures.
6. Run a baseline before prompt changes, store prompt version, model or provider family, tool version, dataset version, and aggregate metrics.
7. Hill-climb prompts one change at a time on the development set, then run the untouched holdout set before accepting the candidate.

## Verification

- Validate dataset schema, required columns, privacy labels, duplicate cases, missing expected values, and deterministic fixture ordering.
- Run baseline and candidate evaluations on the same dataset version, then compare aggregate metrics and per-slice regressions.
- Calibrate model-as-judge output against labeled examples and manually review disagreements, ties, and high-impact failures.
- Verify tool-call evaluators catch wrong tool name, wrong argument, missing call, extra call, bad order, and denied side-effect cases.
- Run Swift Testing integration locally and confirm CI or nightly gates fail when a seeded regression drops below threshold.

## Anti-Patterns

- Editing prompts by intuition without a behavior contract, baseline score, dataset version, and predeclared pass threshold.
- Using model-as-judge as an uncalibrated oracle with no rubric, labeled examples, disagreement review, or human fallback.
- Collapsing tool-call correctness and final-answer quality into one score that cannot identify argument or trajectory regressions.
- Training decisions against the holdout set by repeatedly inspecting it during prompt hill-climbing.
- Using only synthetic or easy examples, then claiming the evaluation covers real user behavior and edge cases.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
