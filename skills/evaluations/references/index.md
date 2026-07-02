# Evaluations Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 173 assigned topics
- `python-apple-fm-sdk`: 15 assigned topics

## Implementation Playbook

### Dataset contract before prompt changes

Define the behavior under test and dataset columns before editing prompts. Include inputs, expected outputs, allowed uncertainty, privacy labels, and source provenance so future changes can be reviewed consistently.

### Metrics mapped to concrete failures

Use separate metrics for schema validity, factual match, rubric score, refusal behavior, latency, and tool trajectory. Aggregating everything into one score hides the failure class that developers need to fix.

### Evaluator composition by risk level

Prefer deterministic evaluators for exact values, schemas, safety flags, and tool arguments. Add semantic or model-as-judge evaluators for subjective quality, and keep their rubrics versioned.

### Model-as-judge calibration workflow

Give the judge a narrow rubric, labeled calibration examples, and explicit tie or uncertainty behavior. Periodically compare judge outcomes with human review, especially after prompt or model changes.

### Prompt hill-climbing change control

Change one prompt variable at a time, run the development set, inspect regressions by slice, and only then run holdout. Keep rejected prompt variants and scores for future diagnosis.

### Tool-call trajectory evaluation design

Evaluate tool behavior before final text: selected tool, argument values, call order, retry behavior, denied actions, and expected no-call cases. Record final answer quality as a separate dimension.

### Swift Testing integration boundaries

Put small deterministic evals in Swift Testing for fast local feedback, and run larger stochastic or model-backed suites in CI or nightly jobs with explicit thresholds and artifact retention.

### Regression gates and release policy

Set pass thresholds before running candidates. Gate releases on critical slices, not only overall averages, and require an issue or waiver when accepting a regression for product reasons.

### Result analysis and dataset maintenance

Review failures by dataset slice, prompt version, model family, and tool path. Add new cases for real regressions, but do not edit holdout expected values just to make a candidate pass.

## Workflow

1. Write the behavior contract first: user task, acceptable answer, unacceptable answer, tool expectations, privacy limits, and release threshold.
2. Build datasets with representative, edge, adversarial, locale, accessibility, and privacy-redacted cases, then separate development and holdout sets.
3. Select metrics that match failure modes, such as exact fields, semantic quality, refusal behavior, latency, tool-call accuracy, and safety outcomes.
4. Create evaluators with deterministic checks where possible and model-as-judge rubrics only where deterministic assertions are insufficient.
5. Calibrate model-as-judge prompts with labeled examples, disagreement review, and a human fallback for ambiguous or high-risk failures.
6. Run a baseline before prompt changes, store prompt version, model or provider family, tool version, dataset version, and aggregate metrics.
7. Hill-climb prompts one change at a time on the development set, then run the untouched holdout set before accepting the candidate.
8. Evaluate tool calls as trajectories with expected tool names, arguments, order, retries, and side-effect eligibility separate from final prose.
9. Wire the evaluation suite into Swift Testing or CI with clear thresholds, trend reporting, artifacts, and an override process for known flakes.

## Verification Matrix

- Validate dataset schema, required columns, privacy labels, duplicate cases, missing expected values, and deterministic fixture ordering.
- Run baseline and candidate evaluations on the same dataset version, then compare aggregate metrics and per-slice regressions.
- Calibrate model-as-judge output against labeled examples and manually review disagreements, ties, and high-impact failures.
- Verify tool-call evaluators catch wrong tool name, wrong argument, missing call, extra call, bad order, and denied side-effect cases.
- Run Swift Testing integration locally and confirm CI or nightly gates fail when a seeded regression drops below threshold.
- Audit result artifacts to confirm they include prompt, dataset, model, metric, and evaluator versions without raw private payloads.
- Test prompt hill-climbing discipline by confirming holdout data remains untouched until the candidate prompt is selected.

## Anti-Patterns

- Editing prompts by intuition without a behavior contract, baseline score, dataset version, and predeclared pass threshold.
- Using model-as-judge as an uncalibrated oracle with no rubric, labeled examples, disagreement review, or human fallback.
- Collapsing tool-call correctness and final-answer quality into one score that cannot identify argument or trajectory regressions.
- Training decisions against the holdout set by repeatedly inspecting it during prompt hill-climbing.
- Using only synthetic or easy examples, then claiming the evaluation covers real user behavior and edge cases.
- Lowering regression gates after seeing a poor candidate result without recording a product rationale and owner.
- Publishing datasets or artifacts that contain personal data, secrets, raw transcripts, copied Apple prose, or sample-code blocks.

## Source Reading Checklist

- Evaluations collection and effective-evaluation topics: verify core concepts, availability, dataset shape, metrics, and pass thresholds.
- Dataset design, synthetic dataset, and Loader topics: verify sample coverage, fixture loading, generated data limits, and holdout rules.
- Language response evaluation topics: verify ScoreDimension, MetricsAggregator, EvaluationResult, expected columns, and response columns.
- Tool-call evaluation topics: verify ToolCallEvaluator, TrajectoryExpectation, expected tool arguments, order, and failure reporting.
- WWDC evaluations topics: verify prompt hill-climbing workflow, Swift Testing integration, model-as-judge calibration, and regression gates.

## Source Topics

- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.
- Showing 18 of 188 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Python Apple FM SDK](https://apple.github.io/python-apple-fm-sdk/) - Python Apple FM SDK is tracked as a root source for Python Apple FM SDK. Use the linked source to verify availability, API shape, and fm-cli, python-sdk, streaming, evaluation before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `1ed3131575c3`.
- [Evaluations](https://developer.apple.com/documentation/evaluations) - Evaluations is tracked as a collection source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Availability metadata present for macOS. Hash: `0dec3305e410`.
- [Book Tracker: Using Evaluations to evaluate an intelligent feature](https://developer.apple.com/documentation/evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature) - Book Tracker: Using Evaluations to evaluate an intelligent feature is tracked as a article source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0ac23882fc85`.
- [ToolCallEvaluator](https://developer.apple.com/documentation/evaluations/toolcallevaluator) - ToolCallEvaluator is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `8bc529c3e9b6`. Signatures: `struct ToolCallEvaluator`.
- [Generating synthetic datasets](https://developer.apple.com/documentation/evaluations/generating-synthetic-evaluation-datasets) - Generating synthetic datasets is tracked as a article source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `47f7e2f054b6`.
- [expectedColumn](https://developer.apple.com/documentation/evaluations/evaluation/expectedcolumn) - expectedColumn is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `286adc955a94`. Signatures: `var expectedColumn: ResultColumn<Self.Sample.ExpectedValue>`.
- [ScoreDimension](https://developer.apple.com/documentation/evaluations/scoredimension) - ScoreDimension is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `2145ef6f69e5`. Signatures: `struct ScoreDimension`.
- [Designing datasets to test your feature](https://developer.apple.com/documentation/evaluations/designing-evaluation-datasets) - Designing datasets to test your feature is tracked as a article source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `c6e0f3896166`.
- [Designing effective evaluations](https://developer.apple.com/documentation/evaluations/designing-effective-evaluations) - Designing effective evaluations is tracked as a article source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `20edb091df60`.
- [Evaluating language model responses](https://developer.apple.com/documentation/evaluations/evaluating-language-model-responses) - Evaluating language model responses is tracked as a article source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `2d2abbebcd1f`.
- [EvaluationResult](https://developer.apple.com/documentation/evaluations/evaluationresult) - EvaluationResult is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `0ad5b8bb15be`. Signatures: `struct EvaluationResult`.
- [Loader](https://developer.apple.com/documentation/evaluations/loader) - Loader is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `b0d4f963f6ae`. Signatures: `protocol Loader`.
- [responseColumn](https://developer.apple.com/documentation/evaluations/evaluation/responsecolumn) - responseColumn is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `22b3af523812`. Signatures: `var responseColumn: ResultColumn<Self.Subject>`.
- [EvaluationTrait](https://developer.apple.com/documentation/evaluations/evaluationtrait) - EvaluationTrait is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `5a4cc40408b1`. Signatures: `struct EvaluationTrait`.
- [MetricsAggregator](https://developer.apple.com/documentation/evaluations/metricsaggregator) - MetricsAggregator is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `1355fc6c0892`. Signatures: `struct MetricsAggregator`.
- [TrajectoryExpectation](https://developer.apple.com/documentation/evaluations/trajectoryexpectation) - TrajectoryExpectation is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `e6b54bf1b197`. Signatures: `struct TrajectoryExpectation`.
- [Evaluating tool-calling behavior](https://developer.apple.com/documentation/evaluations/evaluating-tool-calling-behavior) - Evaluating tool-calling behavior is tracked as a article source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `960c1dbfe10d`.
- [Evaluator](https://developer.apple.com/documentation/evaluations/evaluator) - Evaluator is tracked as a symbol source for Evaluations. Use the linked source to verify availability, API shape, and datasets, metrics, model-as-judge, prompt-optimization before applying this plugin guidance. Availability: Verify platform and OS availability in the linked source before implementation. Hash: `b101adb217b7`. Signatures: `struct Evaluator`.

## WWDC Corpus Notes

- [Create robust evaluations for agentic apps](https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature) - Distilled local WWDC corpus note for Create robust evaluations for agentic apps; use it for evaluations, metrics implementation context without copying transcript prose. Source family: `wwdc`. Digest: `8496702d8cf9`. Example language: `swift`. Files indexed: 3.
- [Improve your prompts by hill-climbing with Evaluations](https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature) - Distilled local WWDC corpus note for Improve your prompts by hill-climbing with Evaluations; use it for evaluations, metrics implementation context without copying transcript prose. Source family: `wwdc`. Digest: `07fa1028b47f`. Example language: `swift`. Files indexed: 3.
- [Meet the Evaluations framework](https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature) - Distilled local WWDC corpus note for Meet the Evaluations framework; use it for evaluations, metrics implementation context without copying transcript prose. Source family: `wwdc`. Digest: `09e8a53b5aaa`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
