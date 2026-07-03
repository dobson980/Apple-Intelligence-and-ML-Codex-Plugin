# WWDC Public-Safe Index

Generated from local public-safe WWDC notes, resource links, hashes, and original distillations. Raw transcripts and copied sample code are intentionally omitted.

## Apple Intelligence Group Lab

- Video: https://developer.apple.com/videos/play/wwdc2026/8011/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: Apple Intelligence Group Lab.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `AppIntent`; digest pinned.
- Takeaways:
  - Apple Intelligence Group Lab: fixture LanguageModelSession prompt with bounded app context; route foundation-models, apple-intelligence.
  - Apple Intelligence Group Lab: expected model session returns structured or streamed output or unavailable fallback.
  - Apple Intelligence Group Lab: fallback SystemLanguageModel availability is checked before session execution.
  - Apple Intelligence Group Lab: regression Foundation Models session output contract; keep indexed local resources, session notes, and digest together.
- Code examples: not indexed
- Digest: `725209ddc1b153851ee397ec50b5e6a05273746a243e2a9cee4711dbd426a482`

## Best practices for integrating visual intelligence in your app

- Video: https://developer.apple.com/videos/play/wwdc2026/297/
- Owning skill: `visual-intelligence`
- Secondary skills: none
- APIs/concepts: CoreSpotlight, CSSearchableItem, IntentValueQuery, VisualIntelligence, MusicUnderstanding, MusicAnalysis
- Resources: Best practices for integrating visual intelligence in your app/Best practices for integrating visual intelligence in your app.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `visual-intelligence`: fixture visual-intelligence query built from app-provided visual context; expected bounded result or explicit unavailable response; fallback visual intelligence unavailable state returns a bounded response; target visual-intelligence result routing; API `CoreSpotlight`; digest pinned.
- Takeaways:
  - Best practices for integrating visual: fixture visual-intelligence query built from app-provided visual context; route visual-intelligence, semantic-content.
  - Best practices for integrating visual: expected bounded result or explicit unavailable response.
  - Best practices for integrating visual: fallback visual intelligence unavailable state returns a bounded response.
  - Best practices for integrating visual: regression visual-intelligence result routing; keep indexed local resources, swift examples, and digest together.
- Code examples: present
- Digest: `785ec907e5f7a028fbcc1dd6c44a71bd4e1a9cc3c883121785e8a98aa4dd8589`

## Bring an LLM provider to the Foundation Models framework

- Video: https://developer.apple.com/videos/play/wwdc2026/339/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: PrivateCloudCompute, FoundationModels, LanguageModelSession, SystemLanguageModel, MLModel, MLComputePlan
- Resources: https://github.com/apple/coreai-models, https://github.com/ml-explore/mlx-swift-lm
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture custom provider routing a Foundation Models prompt to a selected backend; expected streamed model response or provider-unavailable fallback; fallback selected backend unavailability is reported before prompt execution; target custom Foundation Models provider routing; API `PrivateCloudCompute`; digest pinned.
- Takeaways:
  - Bring an LLM provider to the Foundation Models: fixture custom provider routing a Foundation Models prompt to a selected backend; route foundation-models, apple-intelligence.
  - Bring an LLM provider to the Foundation Models: expected streamed model response or provider-unavailable fallback.
  - Bring an LLM provider to the Foundation Models: fallback selected backend unavailability is reported before prompt execution.
  - Bring an LLM provider to the Foundation Models: regression custom Foundation Models provider routing; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `b9484e19ce87816e207ef6ed8a912271cea19c8d737770bcc8d52038bcc69506`

## Build agentic app experiences with the Foundation Models framework

- Video: https://developer.apple.com/videos/play/wwdc2026/242/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: Instruments, os_signpost, LanguageModelSession, FoundationModels, SystemLanguageModel, MLModel
- Resources: https://developer.apple.com/documentation/FoundationModels/composing-dynamic-sessions-with-instructions-and-profiles
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `Instruments`; digest pinned.
- Takeaways:
  - Build agentic app experiences with the: fixture LanguageModelSession prompt with bounded app context; route foundation-models, apple-intelligence.
  - Build agentic app experiences with the: expected model session returns structured or streamed output or unavailable fallback.
  - Build agentic app experiences with the: fallback SystemLanguageModel availability is checked before session execution.
  - Build agentic app experiences with the: regression Foundation Models session output contract; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `57005e8c7827015857955d0e59b5621275cf531c8904703d1dbd4ce147f34feb`

## Build AI-powered scripts with the fm CLI and Python SDK

- Video: https://developer.apple.com/videos/play/wwdc2026/334/
- Owning skill: `python-apple-fm-sdk`
- Secondary skills: none
- APIs/concepts: apple_fm_sdk, fm CLI, LanguageModelSession, FoundationModels, SystemLanguageModel, Tool
- Resources: https://github.com/apple/python-apple-fm-sdk, https://apple.github.io/python-apple-fm-sdk/
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `python`: fixture Python SDK or fm CLI session prompt with bounded fixture data; expected script records streamed response or environment-unavailable fallback; fallback missing local model support exits with an explicit unavailable result; target Python Foundation Models automation output; API `apple_fm_sdk`; digest pinned.
- Takeaways:
  - Build AI-powered scripts with the fm CLI and: fixture Python SDK or fm CLI session prompt with bounded fixture data; route python, fm-cli.
  - Build AI-powered scripts with the fm CLI and: expected script records streamed response or environment-unavailable fallback.
  - Build AI-powered scripts with the fm CLI and: fallback missing local model support exits with an explicit unavailable result.
  - Build AI-powered scripts with the fm CLI and: regression Python Foundation Models automation output; keep linked Apple resources, swift+python examples, and digest together.
- Code examples: present
- Digest: `3070f58683a1d11ff30be7b8d13299889f7ba687f2e3347c307473cc7af615e9`

## Build intelligent Siri experiences with App Schemas

- Video: https://developer.apple.com/videos/play/wwdc2026/240/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: https://developer.apple.com/documentation/AppIntents/integrating-your-messaging-app-with-apple-intelligence, https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system, https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight, https://developer.apple.com/documentation/AppIntents/making-actions-and-content-discoverable-by-apple-intelligence
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppEntity and AppIntent schema resolution case; expected Siri resolves the entity and invokes the intended action; fallback schema resolution failure returns unavailable or disambiguation handling; target App Schema entity resolution and action invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - Build intelligent Siri experiences with App: fixture AppEntity and AppIntent schema resolution case; route app-intents, siri.
  - Build intelligent Siri experiences with App: expected Siri resolves the entity and invokes the intended action.
  - Build intelligent Siri experiences with App: fallback schema resolution failure returns unavailable or disambiguation handling.
  - Build intelligent Siri experiences with App: regression App Schema entity resolution and action invocation; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `79f541324c73eac8d40eef795f1051f9e96db129ff297db5a8e6981e8dd56362`

## Build with the new Apple Foundation Model on Private Cloud Compute

- Video: https://developer.apple.com/videos/play/wwdc2026/319/
- Owning skill: `apple-ai-safety-security`
- Secondary skills: none
- APIs/concepts: PrivateCloudCompute, FoundationModels, LanguageModelSession, SystemLanguageModel, ImagePlayground, Vision
- Resources: https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `safety`: fixture Foundation Models request routed by on-device or Private Cloud policy; expected response records selected execution route or unavailable fallback; fallback unavailable route returns explicit fallback before sending request; target Foundation Models execution-route selection; API `PrivateCloudCompute`; digest pinned.
- Takeaways:
  - Build with the new Apple Foundation Model on: fixture Foundation Models request routed by on-device or Private Cloud policy; route safety, privacy.
  - Build with the new Apple Foundation Model on: expected response records selected execution route or unavailable fallback.
  - Build with the new Apple Foundation Model on: fallback unavailable route returns explicit fallback before sending request.
  - Build with the new Apple Foundation Model on: regression Foundation Models execution-route selection; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `e163049e41b2c7084d3c451c866cc2ba34baa0483e4f2b29db56e97ac025bcff`

## Code Along - Make your app available to Siri

- Video: https://developer.apple.com/videos/play/wwdc2026/344/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut
- Resources: https://developer.apple.com/documentation/AppIntents/integrating-your-calendar-app-with-apple-intelligence, https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system, https://developer.apple.com/documentation/AppIntents/donations-and-discovery, https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture calendar-style App Intent donation and shortcut exposure; expected system surface can discover the action and handle unavailable state; fallback shortcut exposure is hidden or unavailable when app context is missing; target Siri donation and shortcut discoverability; API `AppIntent`; digest pinned.
- Takeaways:
  - Code Along - Make your app available to Siri: fixture calendar-style App Intent donation and shortcut exposure; route app-intents, siri.
  - Code Along - Make your app available to Siri: expected system surface can discover the action and handle unavailable state.
  - Code Along - Make your app available to Siri: fallback shortcut exposure is hidden or unavailable when app context is missing.
  - Code Along - Make your app available to Siri: regression Siri donation and shortcut discoverability; keep linked Apple resources, session notes, and digest together.
- Code examples: not indexed
- Digest: `2d15f5287425f56947ec3aeff35ebb6ee64201f8fd46ce195b944bc4ceb6edc0`

## Coding Intelligence, Machine Learning & AI Group Lab

- Video: https://developer.apple.com/videos/play/wwdc2026/8121/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: Coding Intelligence, Machine Learning & AI Group Lab.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `Evaluations`; digest pinned.
- Takeaways:
  - Coding Intelligence, Machine Learning & AI: fixture LanguageModelSession prompt with bounded app context; route foundation-models, apple-intelligence.
  - Coding Intelligence, Machine Learning & AI: expected model session returns structured or streamed output or unavailable fallback.
  - Coding Intelligence, Machine Learning & AI: fallback SystemLanguageModel availability is checked before session execution.
  - Coding Intelligence, Machine Learning & AI: regression Foundation Models session output contract; keep indexed local resources, session notes, and digest together.
- Code examples: not indexed
- Digest: `7c504a19abea9406803cb1bf676c9a0fbf5e1b376223327396e7a92aff5bdfc5`

## Create high-quality images using Image Playground

- Video: https://developer.apple.com/videos/play/wwdc2026/375/
- Owning skill: `apple-ai-media-vision`
- Secondary skills: none
- APIs/concepts: ImagePlayground, ImagePlaygroundConcept, Vision, VisualIntelligence, IntentValueQuery
- Resources: Create high-quality images using Image Playground/Create high-quality images using Image Playground.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `vision`: fixture ImagePlaygroundConcept with text or source-image input; expected generation flow is available or hidden behind an availability fallback; fallback Image Playground availability is checked before showing generation controls; target Image Playground concept input availability; API `ImagePlayground`; digest pinned.
- Takeaways:
  - Create high-quality images using Image: fixture ImagePlaygroundConcept with text or source-image input; route vision, media.
  - Create high-quality images using Image: expected generation flow is available or hidden behind an availability fallback.
  - Create high-quality images using Image: fallback Image Playground availability is checked before showing generation controls.
  - Create high-quality images using Image: regression Image Playground concept input availability; keep indexed local resources, swift examples, and digest together.
- Code examples: present
- Digest: `6bb6e859b6c8969cc4e1f0b9bf58d0c567477a3a4801bf472e8653c0a21646f7`

## Create robust evaluations for agentic apps

- Video: https://developer.apple.com/videos/play/wwdc2026/299/
- Owning skill: `evaluations`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, Tool, ToolCall
- Resources: https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature, https://developer.apple.com/documentation/Evaluations/generating-synthetic-evaluation-datasets, https://developer.apple.com/documentation/Evaluations/evaluating-tool-calling-behavior, https://developer.apple.com/documentation/Evaluations/scoring-with-model-as-judge-evaluators
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `evaluations`: fixture evaluation dataset row with prompt, tool, and expected rubric fields; expected evaluation metric records pass/fail output with review notes; fallback missing dataset or model access records an unavailable evaluation result; target agentic evaluation metric stability; API `Evaluations`; digest pinned.
- Takeaways:
  - Create robust evaluations for agentic apps: fixture evaluation dataset row with prompt, tool, and expected rubric fields; route evaluations, metrics.
  - Create robust evaluations for agentic apps: expected evaluation metric records pass/fail output with review notes.
  - Create robust evaluations for agentic apps: fallback missing dataset or model access records an unavailable evaluation result.
  - Create robust evaluations for agentic apps: regression agentic evaluation metric stability; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `a4d3f32e50f8f4986217f8ece13642317bfc4c885eb8b44f94b8aa59f0cd199a`

## Create UI prototypes using agents in Xcode

- Video: https://developer.apple.com/videos/play/wwdc2026/227/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: FoundationModels, LanguageModelSession, SystemLanguageModel, MLModel, MLComputePlan, ModelDeployment
- Resources: Create UI prototypes using agents in Xcode/Create UI prototypes using agents in Xcode.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture SwiftUI preview generated from a bounded app screen request; expected preview renders with real content fixture or records missing-context fallback; fallback prototype request records missing context instead of fabricating UI data; target Xcode agent SwiftUI preview fixture; API `FoundationModels`; digest pinned.
- Takeaways:
  - Create UI prototypes using agents in Xcode: fixture SwiftUI preview generated from a bounded app screen request; route foundation-models, apple-intelligence.
  - Create UI prototypes using agents in Xcode: expected preview renders with real content fixture or records missing-context fallback.
  - Create UI prototypes using agents in Xcode: fallback prototype request records missing context instead of fabricating UI data.
  - Create UI prototypes using agents in Xcode: regression Xcode agent SwiftUI preview fixture; keep indexed local resources, session notes, and digest together.
- Code examples: not indexed
- Digest: `c35aa44cad0d48c771733be355cb0af2c7200305ab5e81967e6797d4c2c9d8b9`

## Debug and profile agentic app experiences with Instruments

- Video: https://developer.apple.com/videos/play/wwdc2026/243/
- Owning skill: `apple-ai-performance-debugging`
- Secondary skills: none
- APIs/concepts: Instruments, os_signpost, LanguageModelSession, FoundationModels, SystemLanguageModel, MLModel
- Resources: https://developer.apple.com/documentation/FoundationModels/analyzing-the-runtime-performance-of-your-foundation-models-app
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `performance`: fixture LanguageModelSession run captured with Instruments/signposts; expected trace records latency and model-call boundaries; fallback profiling run records unavailable model state without issuing generation; target Instruments trace boundaries for LanguageModelSession; API `Instruments`; digest pinned.
- Takeaways:
  - Debug and profile agentic app experiences with: fixture LanguageModelSession run captured with Instruments/signposts; route performance, debugging.
  - Debug and profile agentic app experiences with: expected trace records latency and model-call boundaries.
  - Debug and profile agentic app experiences with: fallback profiling run records unavailable model state without issuing generation.
  - Debug and profile agentic app experiences with: regression Instruments trace boundaries for LanguageModelSession; keep linked Apple resources, session notes, and digest together.
- Code examples: not indexed
- Digest: `534e0c770833c1b337469b97713396a00cd4a880ebef8b516a92121fbcf3b85e`

## Discover new capabilities in the App Intents framework

- Video: https://developer.apple.com/videos/play/wwdc2026/345/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut, CoreSpotlight, CSSearchableItem, IntentValueQuery
- Resources: https://developer.apple.com/documentation/AppIntents/adopting-app-intents-to-support-system-experiences, https://developer.apple.com/documentation/AppIntents
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppIntent action with AppEntity resolution fixture; expected system surface resolves the action result or unavailable state; fallback unavailable app context is reported before side effects; target App Intent system-surface invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - Discover new capabilities in the App Intents: fixture AppIntent action with AppEntity resolution fixture; route app-intents, siri.
  - Discover new capabilities in the App Intents: expected system surface resolves the action result or unavailable state.
  - Discover new capabilities in the App Intents: fallback unavailable app context is reported before side effects.
  - Discover new capabilities in the App Intents: regression App Intent system-surface invocation; keep linked Apple resources, session notes, and digest together.
- Code examples: not indexed
- Digest: `55e8bf67712e113b342aacb4357d2fce5e82bf3a5c262243473ff169d443b5d5`

## Dive into Core AI model authoring and optimization

- Video: https://developer.apple.com/videos/play/wwdc2026/325/
- Owning skill: `core-ai`
- Secondary skills: `core-ml`
- APIs/concepts: CoreAI, AIModel, AIModelAsset, InferenceFunction, SpecializationOptions, AIModelCache
- Resources: https://apple.github.io/coreai-torch/main/, https://apple.github.io/coreai-torch/main/coreai-core/, https://apple.github.io/coreai-optimization/, https://developer.apple.com/documentation/CoreAI/inspecting-debugging-and-profiling-core-ai-models
- OS relevance: OS27 relevance is source-backed where Core AI runtime or authoring workflows are discussed.
- Workflow: Prototype `core-ai`: fixture Core AI model asset loaded with declared input and output contract; expected Core AI inference returns typed output or model-unavailable fallback; fallback missing model asset fails before runtime inference; target Core AI model-loading and inference boundary; API `CoreAI`; digest pinned.
- Takeaways:
  - Dive into Core AI model authoring and: fixture Core AI model asset loaded with declared input and output contract; route core-ai, runtime.
  - Dive into Core AI model authoring and: expected Core AI inference returns typed output or model-unavailable fallback.
  - Dive into Core AI model authoring and: fallback missing model asset fails before runtime inference.
  - Dive into Core AI model authoring and: regression Core AI model-loading and inference boundary; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `09a9df1c1c01bbe4fd44e2e15ee842e16858ead26eaed2fc0e20edcbf0d988a8`

## Explore advanced App Intents features for Siri and Apple Intelligence

- Video: https://developer.apple.com/videos/play/wwdc2026/343/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut
- Resources: https://developer.apple.com/documentation/AppIntentsTesting, https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system, https://developer.apple.com/documentation/AppIntents/donations-and-discovery, https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppIntent action with AppEntity resolution fixture; expected system surface resolves the action result or unavailable state; fallback unavailable app context is reported before side effects; target App Intent system-surface invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - Explore advanced App Intents features for Siri: fixture AppIntent action with AppEntity resolution fixture; route app-intents, siri.
  - Explore advanced App Intents features for Siri: expected system surface resolves the action result or unavailable state.
  - Explore advanced App Intents features for Siri: fallback unavailable app context is reported before side effects.
  - Explore advanced App Intents features for Siri: regression App Intent system-surface invocation; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `01d8b43925fe90bdcbe6ce9dafef5122dd3974d93011ffd1a70b0b085205b513`

## Improve your prompts by hill-climbing with Evaluations

- Video: https://developer.apple.com/videos/play/wwdc2026/335/
- Owning skill: `evaluations`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature, https://developer.apple.com/documentation/Evaluations/designing-effective-model-judges, https://developer.apple.com/documentation/Evaluations/designing-evaluation-criteria
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `evaluations`: fixture evaluation dataset row with prompt, tool, and expected rubric fields; expected evaluation metric records pass/fail output with review notes; fallback missing dataset or model access records an unavailable evaluation result; target agentic evaluation metric stability; API `Evaluations`; digest pinned.
- Takeaways:
  - Improve your prompts by hill-climbing with: fixture evaluation dataset row with prompt, tool, and expected rubric fields; route evaluations, metrics.
  - Improve your prompts by hill-climbing with: expected evaluation metric records pass/fail output with review notes.
  - Improve your prompts by hill-climbing with: fallback missing dataset or model access records an unavailable evaluation result.
  - Improve your prompts by hill-climbing with: regression agentic evaluation metric stability; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `d63b04d185344a8aa14d1ead9a931079b40a94dca8a3c1773f51384a989cf823`

## Integrate on-device AI models into your app using Core AI

- Video: https://developer.apple.com/videos/play/wwdc2026/326/
- Owning skill: `core-ai`
- Secondary skills: `core-ml`
- APIs/concepts: CoreAI, AIModel, AIModelAsset, InferenceFunction, SpecializationOptions, AIModelCache
- Resources: https://apple.github.io/coreai-torch/main/, https://apple.github.io/coreai-torch/main/coreai-core/, https://apple.github.io/coreai-optimization/, https://developer.apple.com/documentation/CoreAI
- OS relevance: OS27 relevance is source-backed where Core AI runtime or authoring workflows are discussed.
- Workflow: Prototype `core-ai`: fixture Core AI model asset loaded with declared input and output contract; expected Core AI inference returns typed output or model-unavailable fallback; fallback missing model asset fails before runtime inference; target Core AI model-loading and inference boundary; API `CoreAI`; digest pinned.
- Takeaways:
  - Integrate on-device AI models into your app: fixture Core AI model asset loaded with declared input and output contract; route core-ai, runtime.
  - Integrate on-device AI models into your app: expected Core AI inference returns typed output or model-unavailable fallback.
  - Integrate on-device AI models into your app: fallback missing model asset fails before runtime inference.
  - Integrate on-device AI models into your app: regression Core AI model-loading and inference boundary; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `1ebd220e56e486906f94497221a5f14862c0bbc2d7898aba03570a9bf82fe58c`

## LLM search using Core Spotlight

- Video: https://developer.apple.com/videos/play/wwdc2026/246/
- Owning skill: `core-spotlight-llm-search`
- Secondary skills: none
- APIs/concepts: CoreSpotlight, CSSearchableItem, IntentValueQuery, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: https://developer.apple.com/documentation/CoreSpotlight/Spotlight-search-tool, https://developer.apple.com/documentation/CoreSpotlight/making-your-indexed-content-available-to-foundation-models
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `core-spotlight`: fixture Core Spotlight indexed item query grounded by app-owned content; expected search tool returns cited indexed results or no-result fallback; fallback empty or unavailable index returns a bounded no-result response; target Core Spotlight grounded-search behavior; API `CoreSpotlight`; digest pinned.
- Takeaways:
  - LLM search using Core Spotlight: fixture Core Spotlight indexed item query grounded by app-owned content; route core-spotlight, search.
  - LLM search using Core Spotlight: expected search tool returns cited indexed results or no-result fallback.
  - LLM search using Core Spotlight: fallback empty or unavailable index returns a bounded no-result response.
  - LLM search using Core Spotlight: regression Core Spotlight grounded-search behavior; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `39df24118d78fa825a7bbabcea5123bcb730ca830d37974b646ba7ac4ab5be63`

## Machine Learning & AI Group Lab

- Video: https://developer.apple.com/videos/play/wwdc2026/8016/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: Machine Learning & AI Group Lab.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `Evaluations`; digest pinned.
- Takeaways:
  - Machine Learning & AI Group Lab: fixture LanguageModelSession prompt with bounded app context; route foundation-models, apple-intelligence.
  - Machine Learning & AI Group Lab: expected model session returns structured or streamed output or unavailable fallback.
  - Machine Learning & AI Group Lab: fallback SystemLanguageModel availability is checked before session execution.
  - Machine Learning & AI Group Lab: regression Foundation Models session output contract; keep indexed local resources, session notes, and digest together.
- Code examples: not indexed
- Digest: `5bf9bcd8017a94f68d3196a98fd0812719ca243be42834956b8affa7e51925e8`

## Meet Core AI

- Video: https://developer.apple.com/videos/play/wwdc2026/324/
- Owning skill: `core-ai`
- Secondary skills: `core-ml`
- APIs/concepts: CoreAI, AIModel, AIModelAsset, InferenceFunction, SpecializationOptions, AIModelCache
- Resources: https://apple.github.io/coreai-torch/main/, https://apple.github.io/coreai-torch/main/coreai-core/, https://apple.github.io/coreai-optimization/, https://developer.apple.com/documentation/CoreAI
- OS relevance: OS27 relevance is source-backed where Core AI runtime or authoring workflows are discussed.
- Workflow: Prototype `core-ai`: fixture Core AI model asset loaded with declared input and output contract; expected Core AI inference returns typed output or model-unavailable fallback; fallback missing model asset fails before runtime inference; target Core AI model-loading and inference boundary; API `CoreAI`; digest pinned.
- Takeaways:
  - Meet Core AI: fixture Core AI model asset loaded with declared input and output contract; route core-ai, runtime.
  - Meet Core AI: expected Core AI inference returns typed output or model-unavailable fallback.
  - Meet Core AI: fallback missing model asset fails before runtime inference.
  - Meet Core AI: regression Core AI model-loading and inference boundary; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `6df12cb9bf51deda370039be55dadef6be85214205b828052527f34b5d1bc410`

## Meet the Evaluations framework

- Video: https://developer.apple.com/videos/play/wwdc2026/298/
- Owning skill: `evaluations`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature, https://developer.apple.com/documentation/Evaluations/designing-evaluation-datasets, https://developer.apple.com/documentation/Evaluations/designing-effective-evaluations, https://developer.apple.com/documentation/Evaluations/evaluating-language-model-responses
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `evaluations`: fixture evaluation dataset row with prompt, tool, and expected rubric fields; expected evaluation metric records pass/fail output with review notes; fallback missing dataset or model access records an unavailable evaluation result; target agentic evaluation metric stability; API `Evaluations`; digest pinned.
- Takeaways:
  - Meet the Evaluations framework: fixture evaluation dataset row with prompt, tool, and expected rubric fields; route evaluations, metrics.
  - Meet the Evaluations framework: expected evaluation metric records pass/fail output with review notes.
  - Meet the Evaluations framework: fallback missing dataset or model access records an unavailable evaluation result.
  - Meet the Evaluations framework: regression agentic evaluation metric stability; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `37f34cf1e9a780593cade617f24e7ebf4c183da64576e6d57344e07b414a49ea`

## Meet the Music Understanding framework

- Video: https://developer.apple.com/videos/play/wwdc2026/253/
- Owning skill: `music-understanding`
- Secondary skills: none
- APIs/concepts: MusicUnderstanding, MusicAnalysis
- Resources: https://developer.apple.com/documentation/MusicUnderstanding/create-visuals-using-musicunderstanding-analysis-results, https://developer.apple.com/documentation/MusicUnderstanding
- OS relevance: OS26+ relevance is limited to the indexed Music Understanding workflow; verify current DocC platform availability before shipping audio analysis code.
- Workflow: Prototype `audio`: fixture MusicUnderstanding analysis request with bounded audio provider input; expected analysis returns requested music signals or unavailable response; fallback unsupported audio input returns an unavailable analysis result; target Music Understanding analysis output contract; API `MusicUnderstanding`; digest pinned.
- Takeaways:
  - Meet the Music Understanding framework: fixture MusicUnderstanding analysis request with bounded audio provider input; route audio, music.
  - Meet the Music Understanding framework: expected analysis returns requested music signals or unavailable response.
  - Meet the Music Understanding framework: fallback unsupported audio input returns an unavailable analysis result.
  - Meet the Music Understanding framework: regression Music Understanding analysis output contract; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `43607538b8b18413c33c74afcbaa3346cee4b46141d3d4f0e8fe4b3a12cc8633`

## Secure your app - mitigate risks to agentic features

- Video: https://developer.apple.com/videos/play/wwdc2026/347/
- Owning skill: `apple-ai-safety-security`
- Secondary skills: none
- APIs/concepts: Tool, ToolCall, FoundationModels, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/security/
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `safety`: fixture agentic tool request with side-effect and privacy review inputs; expected safety review records allowed action or blocked fallback; fallback unsafe or unavailable tool path is blocked before side effects; target agentic safety and side-effect gating; API `Tool`; digest pinned.
- Takeaways:
  - Secure your app - mitigate risks to agentic: fixture agentic tool request with side-effect and privacy review inputs; route safety, privacy.
  - Secure your app - mitigate risks to agentic: expected safety review records allowed action or blocked fallback.
  - Secure your app - mitigate risks to agentic: fallback unsafe or unavailable tool path is blocked before side effects.
  - Secure your app - mitigate risks to agentic: regression agentic safety and side-effect gating; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `6e271396740d234fa937f4cbb9f11117c65ce85c82193d2462b7a64da09c6bcf`

## Validate your App Intents adoption with AppIntentsTesting

- Video: https://developer.apple.com/videos/play/wwdc2026/295/
- Owning skill: `app-intents-testing`
- Secondary skills: none
- APIs/concepts: AppIntentsTesting, AppIntent, AppEntity, AppShortcut, CoreSpotlight, CSSearchableItem
- Resources: https://developer.apple.com/documentation/AppIntentsTesting/testing-your-app-intents-code, https://developer.apple.com/documentation/AppIntentsTesting
- OS relevance: OS26+ relevance is limited to App Intents regression workflow coverage; verify current framework availability before expanding system-surface tests.
- Workflow: Prototype `app-intents`: fixture AppIntent test case with resolved entity and parameter fixtures; expected intent validation reports resolved output or explicit failure details; fallback missing entity fixtures fail without invoking app side effects; target AppIntentsTesting resolution contract; API `AppIntentsTesting`; digest pinned.
- Takeaways:
  - Validate your App Intents adoption with: fixture AppIntent test case with resolved entity and parameter fixtures; route app-intents, testing.
  - Validate your App Intents adoption with: expected intent validation reports resolved output or explicit failure details.
  - Validate your App Intents adoption with: fallback missing entity fixtures fail without invoking app side effects.
  - Validate your App Intents adoption with: regression AppIntentsTesting resolution contract; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `10c4704656c0a934bc50513be19f220cd898303c39c46656d1c625435d0084d0`

## What’s new in image understanding

- Video: https://developer.apple.com/videos/play/wwdc2026/237/
- Owning skill: `apple-ai-media-vision`
- Secondary skills: none
- APIs/concepts: Vision, ImagePlayground, VisualIntelligence, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: https://developer.apple.com/documentation/Vision/segmenting-objects-using-taps-scribbles-or-rectangles, https://developer.apple.com/documentation/Vision/implementing-saliency-based-image-cropping-in-iOS-and-watchOS
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `vision`: fixture image understanding request with bounded visual input; expected image analysis returns structured observations or unavailable fallback; fallback unsupported image input returns an explicit unavailable result; target image understanding output contract; API `Vision`; digest pinned.
- Takeaways:
  - What’s new in image understanding: fixture image understanding request with bounded visual input; route vision, media.
  - What’s new in image understanding: expected image analysis returns structured observations or unavailable fallback.
  - What’s new in image understanding: fallback unsupported image input returns an explicit unavailable result.
  - What’s new in image understanding: regression image understanding output contract; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `63b0a3de55ea293ba9913a7e40f61376b3342ff0146dc7d6b6f50abb8c832c87`

## What’s new in Shortcuts

- Video: https://developer.apple.com/videos/play/wwdc2026/310/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/design/human-interface-guidelines/notifications, https://developer.apple.com/documentation/technologyoverviews/ai-machine-learning/
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppIntent action with AppEntity resolution fixture; expected system surface resolves the action result or unavailable state; fallback unavailable app context is reported before side effects; target App Intent system-surface invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - What’s new in Shortcuts: fixture AppIntent action with AppEntity resolution fixture; route app-intents, siri.
  - What’s new in Shortcuts: expected system surface resolves the action result or unavailable state.
  - What’s new in Shortcuts: fallback unavailable app context is reported before side effects.
  - What’s new in Shortcuts: regression App Intent system-surface invocation; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `118dd4cdc791a4f361d8c1414ff317881e9e30a998e522deaaf3d17a0d3c7de9`

## What’s new in the Foundation Models framework

- Video: https://developer.apple.com/videos/play/wwdc2026/241/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: apple_fm_sdk, fm CLI, LanguageModelSession, FoundationModels, SystemLanguageModel, Tool
- Resources: https://developer.apple.com/documentation/FoundationModels/expanding-generation-with-tool-calling, https://developer.apple.com/documentation/FoundationModels/analyzing-images-with-multimodal-prompting, https://developer.apple.com/documentation/FoundationModels/composing-dynamic-sessions-with-instructions-and-profiles, https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `apple_fm_sdk`; digest pinned.
- Takeaways:
  - What’s new in the Foundation Models framework: fixture LanguageModelSession prompt with bounded app context; route foundation-models, apple-intelligence.
  - What’s new in the Foundation Models framework: expected model session returns structured or streamed output or unavailable fallback.
  - What’s new in the Foundation Models framework: fallback SystemLanguageModel availability is checked before session execution.
  - What’s new in the Foundation Models framework: regression Foundation Models session output contract; keep linked Apple resources, swift examples, and digest together.
- Code examples: present
- Digest: `9b55b72811f39e3dc2619c826ebf8b94752009ca82c0f40f1fedfbc86f412dca`
