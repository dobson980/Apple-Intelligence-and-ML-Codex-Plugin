# Evaluations Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- `apple-docc`: 172 assigned topics
- `python-apple-fm-sdk`: 15 assigned topics
- `wwdc`: 3 assigned topics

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
- Showing 18 of 190 assigned topic rows. Use the full generated index for exhaustive source selection.

- [Python Apple FM SDK](https://apple.github.io/python-apple-fm-sdk/) - Python Apple FM SDK: Python Apple FM SDK source page covering Foundation Models SDK for Python Documentation #, Requirements #, Quick Start #, Documentation Contents # workflows and API checks. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `sphinx-docs-no-platform-table`. Hash: `8687af631133c3404f9205316052fa6de3c040078735fc6021ffd513e09a704e`. Signatures: `pip install apple-fm-sdk`.
- [Evaluations](https://developer.apple.com/documentation/evaluations) - Evaluations: Measure the quality of your app’s intelligence-powered features. Source sections include Essentials, Datasets, Metrics and evaluators. Availability: Platform metadata: macOS. Availability evidence: `beta-mentioned`. Hash: `8625ba104ffe912cad09e766b4b3e8f418b4438e15df827d5bc160f7ffddac5f`.
- [Book Tracker: Using Evaluations to evaluate an intelligent feature](https://developer.apple.com/documentation/evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature) - Book Tracker: Using Evaluations to evaluate an intelligent feature: Measure and improve the quality of your app’s intelligence-powered features using the Evaluations framework. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, Xcode. Availability evidence: `beta-mentioned`. Hash: `5beed873be0c4c3996c9363fc7ab0ed6eb683a32b7c95e85991ca392307ef0f7`.
- [ToolCallEvaluator](https://developer.apple.com/documentation/evaluations/toolcallevaluator) - ToolCallEvaluator: An evaluator that verifies agentic tool calls against an expected trajectory. Source sections include Initializers, Instance Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `1c42a3980decbbd1afa9549fa29199337b278579974243afebb63614d0dbd068`. Signatures: `struct ToolCallEvaluator`.
- [Generating synthetic datasets](https://developer.apple.com/documentation/evaluations/generating-synthetic-evaluation-datasets) - Generating synthetic datasets: Expand a small set of manually written evaluation samples into a larger dataset. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `186c08e6f63318c63de373e4267d8d1a512f0e4eb01a3cbb70bbd793d328a063`.
- [expectedColumn](https://developer.apple.com/documentation/evaluations/evaluation/expectedcolumn) - expectedColumn: A typed column descriptor for the expected values in the detailed DataFrame. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `918ab5e8ac2445e102e96e8a372386068178b50ee4f00c11e73288b518852748`. Signatures: `var expectedColumn: ResultColumn<Self.Sample.ExpectedValue>`.
- [ScoreDimension](https://developer.apple.com/documentation/evaluations/scoredimension) - ScoreDimension: A named scoring dimension for a model judge evaluator. Source sections include Defining scales, Initializers, Instance Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `bb59732fb50a822cb7f469932ddf1a54b7e476eb582b298ac316ba6b81043f2e`. Signatures: `struct ScoreDimension`.
- [Designing datasets to test your feature](https://developer.apple.com/documentation/evaluations/designing-evaluation-datasets) - Designing datasets to test your feature: Build categorized test datasets that reflect the full range of real-world use of your feature. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `babbf2a4f62b315f1e707b3f0b9a97c8b9ba3ceda87dbecbbe86f4ea18c0ca24`.
- [Designing effective evaluations](https://developer.apple.com/documentation/evaluations/designing-effective-evaluations) - Designing effective evaluations: Design evaluations that tell you how well your feature works, why it fails, and where to focus next. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `8ba21a057535a8e2858ca39344f894e21c6be59e2c6123350194abd15e566b65`.
- [Evaluating language model responses](https://developer.apple.com/documentation/evaluations/evaluating-language-model-responses) - Evaluating language model responses: Build an evaluation that runs your intelligence-powered feature against samples and scores each response. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `68addf306ce564e02eff557f89f48866e44d84cafb9026f1422312d967bda0b1`.
- [EvaluationResult](https://developer.apple.com/documentation/evaluations/evaluationresult) - EvaluationResult: The results of running a model evaluation. Source sections include Accessing results, Formatting results, Saving and loading results. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `8bcfebecf26ba776e63ee24d3f011e58e7f44a698e227718130425880ba8f307`. Signatures: `struct EvaluationResult`.
- [Loader](https://developer.apple.com/documentation/evaluations/loader) - Loader: A protocol for types that supply a dataset for evaluation. Source sections include Loaders, Associated Types, Instance Properties. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `164aa0c521b7e56b5e4b912121a73d606fb60dd1a94be120d0aea5714f7e505b`. Signatures: `protocol Loader`.
- [responseColumn](https://developer.apple.com/documentation/evaluations/evaluation/responsecolumn) - responseColumn: A typed column descriptor for the model responses in the detailed DataFrame. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `56c1740d21727fe7caef0324a691cdf1f72c4ca61ef0987c07e5566f0376fd93`. Signatures: `var responseColumn: ResultColumn<Self.Subject>`.
- [EvaluationTrait](https://developer.apple.com/documentation/evaluations/evaluationtrait) - EvaluationTrait: A test trait that runs an evaluation and records the result as attachments. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `9c2c02d9a7a84f4a9ea11bbe55079ce8497029d890ceb3c713e0a84a05bc0447`. Signatures: `struct EvaluationTrait`.
- [MetricsAggregator](https://developer.apple.com/documentation/evaluations/metricsaggregator) - MetricsAggregator: A utility for computing aggregate statistics from evaluation metrics. Source sections include Computing standard aggregations, Computing variability, Computing custom aggregations. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `858a8f2a75c94b7d8e37289b54d590f057be6d92ca75df71c1d4d1285b2c8949`. Signatures: `struct MetricsAggregator`.
- [TrajectoryExpectation](https://developer.apple.com/documentation/evaluations/trajectoryexpectation) - TrajectoryExpectation: The expected pattern of tool calls for an evaluation. Source sections include Creating a single-tool expectation, Creating multi-tool expectations, Combining expectations. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `c768a593d5cdb6b485c07ffd72ab0ef2884e0f394c33cf6f7e420f41ff1d2ccb`. Signatures: `struct TrajectoryExpectation`.
- [Evaluating tool-calling behavior](https://developer.apple.com/documentation/evaluations/evaluating-tool-calling-behavior) - Evaluating tool-calling behavior: Analyze your model’s tool calls against expected trajectories, argument values, and call ordering. Availability: No Apple-published per-topic availability was found in captured DocC metadata, prose availability text, or source-root inherited metadata during this refresh. Limitation evidence: `article-without-per-topic-availability`. Hash: `57c3dcb817b5f9ba9e77e828bc72965256381e51af60567ecfc60319709a0035`.
- [Evaluator](https://developer.apple.com/documentation/evaluations/evaluator) - Evaluator: A closure-based evaluator. Source sections include Initializers. Availability: Platform metadata: iOS, iPadOS, Mac Catalyst, macOS, visionOS. Availability evidence: `beta-mentioned`. Hash: `26bc345187b504e0af22428e364045713f82ed7304ab849bec631770f7ea38de`. Signatures: `struct Evaluator`.

## WWDC Corpus Notes

- [Create robust evaluations for agentic apps](https://developer.apple.com/videos/play/wwdc2026/299/) - Create robust evaluations for agentic apps: public-safe WWDC distillation uses fixture evaluation dataset row with prompt, tool, and expected rubric fields, expected result evaluation metric records pass/fail output with review notes, and fallback assertion missing dataset or model access records an unavailable evaluation result. Source family: `wwdc`. Digest: `69d0c86f059b056cc831ea7ce9da2536c5d2cded554c66fe8bee330b063ef235`. Example language: `swift`. Files indexed: 3.
- [Improve your prompts by hill-climbing with Evaluations](https://developer.apple.com/videos/play/wwdc2026/335/) - Improve your prompts by hill-climbing with Evaluations: public-safe WWDC distillation uses fixture evaluation dataset row with prompt, tool, and expected rubric fields, expected result evaluation metric records pass/fail output with review notes, and fallback assertion missing dataset or model access records an unavailable evaluation result. Source family: `wwdc`. Digest: `dc0b16897b7bd8c84cde1e0351fffdd5dfc7673b81fb72c48cd6c965fb1efb54`. Example language: `swift`. Files indexed: 3.
- [Meet the Evaluations framework](https://developer.apple.com/videos/play/wwdc2026/298/) - Meet the Evaluations framework: public-safe WWDC distillation uses fixture evaluation dataset row with prompt, tool, and expected rubric fields, expected result evaluation metric records pass/fail output with review notes, and fallback assertion missing dataset or model access records an unavailable evaluation result. Source family: `wwdc`. Digest: `3bf7d83f469529aa000ac8c54e10e86936e7940c7ef84cf5c9506775e1434f1d`. Example language: `swift`. Files indexed: 3.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
