# Source Quality Report

Generated: 2026-07-03T03:57:49Z

Public-safety status: pass
Overall quality status: pass-with-limits
Topic rows: 1607
Crawl errors: 0
Coverage status: pass
Expected example rows count: 247
Real examples count: 305
Rows missing required examples count: 0
Optional no-example limitation rows count: 1338
Synthetic/template examples count: 0
Generic WWDC example count: 0
Generic pitfalls count: 0
Generic content count: 0
Invalid symbol/signature count: 0
Hidden partial rows count: 0
Verified limitation rows count: 1464
Unresolved limitation rows count: 0
Real relationships count: 226
No-relationship limitation rows count: 1381
Example limitation rows count: 1338
Verified missing availability count: 955
Unresolved missing availability count: 0
Symbol extraction count: 1450
Parser limitation count: 6
WWDC quality count: 28/28

## OS26+/OS27 Focus

- OS26+/OS27 availability rows: 110
- Missing availability is reported as a verified limitation, not as passing coverage.

## Quality Scorecard By Skill

| Skill | Source roots covered | Topic rows | Rows with availability | Rows with symbols | Rows with examples (real) | Rows with relationships (real) | WWDC sessions mapped | Generic-content count | Limitation count |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `foundation-models` | 8 | 372 | 39 | 331 | 78 | 56 | 7 | 0 | 982 |
| `core-ai` | 6 | 137 | 14 | 122 | 21 | 18 | 3 | 0 | 373 |
| `core-ml` | 3 | 574 | 64 | 542 | 81 | 78 | 3 | 0 | 1531 |
| `python-apple-fm-sdk` | 4 | 18 | 0 | 7 | 16 | 0 | 1 | 0 | 47 |
| `app-intents-apple-intelligence` | 3 | 346 | 16 | 287 | 41 | 36 | 5 | 0 | 1004 |
| `visual-intelligence` | 4 | 267 | 3 | 214 | 26 | 25 | 1 | 0 | 800 |
| `evaluations` | 3 | 190 | 22 | 170 | 48 | 30 | 3 | 0 | 488 |
| `app-intents-testing` | 2 | 86 | 14 | 82 | 16 | 15 | 1 | 0 | 217 |
| `music-understanding` | 2 | 66 | 2 | 64 | 17 | 16 | 1 | 0 | 165 |
| `apple-ai-media-vision` | 5 | 129 | 9 | 125 | 28 | 26 | 2 | 0 | 328 |
| `image-playground` | 1 | 52 | 6 | 52 | 6 | 6 | 0 | 0 | 138 |
| `core-spotlight-llm-search` | 3 | 3 | 0 | 1 | 3 | 2 | 1 | 0 | 6 |
| `apple-ai-safety-security` | 2 | 347 | 39 | 323 | 56 | 54 | 2 | 0 | 916 |
| `apple-ai-performance-debugging` | 4 | 477 | 53 | 445 | 73 | 72 | 1 | 0 | 1265 |
| `apple-doc-refresh` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Real examples by skill

- `app-intents-apple-intelligence`: 44
- `app-intents-testing`: 17
- `apple-ai-media-vision`: 30
- `apple-ai-performance-debugging`: 73
- `apple-ai-safety-security`: 58
- `core-ai`: 24
- `core-ml`: 84
- `core-spotlight-llm-search`: 4
- `evaluations`: 66
- `foundation-models`: 96
- `image-playground`: 6
- `music-understanding`: 18
- `python-apple-fm-sdk`: 32
- `visual-intelligence`: 27

## Real examples by source family

- `apple-docc`: 226
- `python-apple-fm-sdk`: 30
- `wwdc`: 49

## Availability Status Counts

- `beta-mentioned`: 592
- `deprecated`: 2
- `metadata-present`: 58
- `not-published-in-source`: 955

## Platform Counts

- `Mac Catalyst`: 166
- `Xcode`: 7
- `iOS`: 166
- `iPadOS`: 166
- `macOS`: 151
- `tvOS`: 94
- `visionOS`: 160
- `watchOS`: 119

## Missing Availability

- Verified missing availability rows: 955
- Unresolved missing availability rows: 0
- [Encrypting a Model in Your App](https://developer.apple.com/documentation/coreml/encrypting-a-model-in-your-app) -> `core-ml`
- [CoreML Enumerations](https://developer.apple.com/documentation/coreml/coreml-enumerations) -> `core-ml`
- [Model Customization](https://developer.apple.com/documentation/coreml/model-customization) -> `core-ml`
- [Generating a Model Encryption Key](https://developer.apple.com/documentation/coreml/generating-a-model-encryption-key) -> `core-ml`
- [Getting a Core ML Model](https://developer.apple.com/documentation/coreml/getting-a-core-ml-model) -> `core-ml`
- [Making Predictions with a Sequence of Inputs](https://developer.apple.com/documentation/coreml/making-predictions-with-a-sequence-of-inputs) -> `core-ml`
- [Model Personalization](https://developer.apple.com/documentation/coreml/model-personalization) -> `core-ml`
- [Model Integration Samples](https://developer.apple.com/documentation/coreml/model-integration-samples) -> `core-ml`
- [Downloading and Compiling a Model on the User’s Device](https://developer.apple.com/documentation/coreml/downloading-and-compiling-a-model-on-the-user-s-device) -> `core-ml`
- [Updating a Model File to a Model Package](https://developer.apple.com/documentation/coreml/updating-a-model-file-to-a-model-package) -> `core-ml`
- [outputs](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramoperation/outputs) -> `core-ml`
- [operatorName](https://developer.apple.com/documentation/coreml/mlmodelstructureprogramoperation/operatorname) -> `core-ml`

## Per-skill blockers

- `foundation-models`: 0 quality blockers, 0 unresolved availability rows
- `core-ai`: 0 quality blockers, 0 unresolved availability rows
- `core-ml`: 0 quality blockers, 0 unresolved availability rows
- `python-apple-fm-sdk`: 0 quality blockers, 0 unresolved availability rows
- `app-intents-apple-intelligence`: 0 quality blockers, 0 unresolved availability rows
- `visual-intelligence`: 0 quality blockers, 0 unresolved availability rows
- `evaluations`: 0 quality blockers, 0 unresolved availability rows
- `app-intents-testing`: 0 quality blockers, 0 unresolved availability rows
- `music-understanding`: 0 quality blockers, 0 unresolved availability rows
- `apple-ai-media-vision`: 0 quality blockers, 0 unresolved availability rows
- `image-playground`: 0 quality blockers, 0 unresolved availability rows
- `core-spotlight-llm-search`: 0 quality blockers, 0 unresolved availability rows
- `apple-ai-safety-security`: 0 quality blockers, 0 unresolved availability rows
- `apple-ai-performance-debugging`: 0 quality blockers, 0 unresolved availability rows
- `apple-doc-refresh`: 0 quality blockers, 0 unresolved availability rows

## Top rows needing human audit

- `documentation-coreml-encrypting-a-model-in-your-app` Encrypting a Model in Your App: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-coreml-enumerations` CoreML Enumerations: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'pass'}
- `documentation-coreml-model-customization` Model Customization: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'pass'}
- `documentation-coreml-generating-a-model-encryption-key` Generating a Model Encryption Key: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-getting-a-core-ml-model` Getting a Core ML Model: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-integrating-a-core-ml-model-into-your-app` Integrating a Core ML Model into Your App: quality={'summary': 'pass', 'availability': 'pass', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-making-predictions-with-a-sequence-of-inputs` Making Predictions with a Sequence of Inputs: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-model-personalization` Model Personalization: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'pass'}
- `documentation-coreml-model-integration-samples` Model Integration Samples: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-downloading-and-compiling-a-model-on-the-user-s-device` Downloading and Compiling a Model on the User’s Device: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-updating-a-model-file-to-a-model-package` Updating a Model File to a Model Package: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'pass', 'relationships': 'pass', 'symbols': 'limitation'}
- `documentation-coreml-mlmodelstructureprogramoperation-outputs` outputs: quality={'summary': 'pass', 'availability': 'limitation', 'examples': 'limitation', 'relationships': 'limitation', 'symbols': 'pass'}

## Stale Or Partial Coverage

- Missing roots: 0
- Error roots: 0
- Partial roots: 0

## Known Limitations


- Freshness remains a review prompt; rerun the stable pipeline before relying on beta API names.

## Public-Safety Status

- Public-safety audit scans committable files for forbidden raw source paths, raw DocC-like JSON, WWDC transcript-like files, suspicious Apple asset names, large copied code blocks, oversized files, and secret-like patterns.
- Generated fact surfaces contain URLs, hashes, counts, ownership, availability notes, and original summaries only.
