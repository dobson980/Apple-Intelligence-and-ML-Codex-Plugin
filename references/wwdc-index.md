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
  - `Apple Intelligence Group Lab` maps foundation-models, apple-intelligence work to fixture LanguageModelSession prompt with bounded app context; start implementation by naming th...
  - For `Apple Intelligence Group Lab`, expect model session returns structured or streamed output or unavailable fallback and assert SystemLanguageModel availability is checked bef...
  - Bind `Apple Intelligence Group Lab` to Foundation Models session output contract so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Apple Intelligence Group Lab` provenance with indexed local resources, session notes, and the generated digest before expanding beyond the first workflow.
- Code examples: not indexed
- Digest: `b5a09dbba1f0fd75122422f0a71c3a85923d30c024dda28278c04d76fd8f522c`

## Best practices for integrating visual intelligence in your app

- Video: https://developer.apple.com/videos/play/wwdc2026/297/
- Owning skill: `visual-intelligence`
- Secondary skills: none
- APIs/concepts: CoreSpotlight, CSSearchableItem, IntentValueQuery, VisualIntelligence, MusicUnderstanding, MusicAnalysis
- Resources: Best practices for integrating visual intelligence in your app/Best practices for integrating visual intelligence in your app.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `visual-intelligence`: fixture visual-intelligence query built from app-provided visual context; expected bounded result or explicit unavailable response; fallback visual intelligence unavailable state returns a bounded response; target visual-intelligence result routing; API `CoreSpotlight`; digest pinned.
- Takeaways:
  - `Best practices for integrating visual intelligence in your app` maps visual-intelligence, semantic-content work to fixture visual-intelligence query built from app-provided vis...
  - For `Best practices for integrating visual intelligence in your app`, expect bounded result or explicit unavailable response and assert visual intelligence unavailable state ret...
  - Bind `Best practices for integrating visual intelligence in your app` to visual-intelligence result routing so future prompt, model, or intent changes preserve the same observab...
  - Keep `Best practices for integrating visual intelligence in your app` provenance with indexed local resources, swift examples, and the generated digest before expanding beyond t...
- Code examples: present
- Digest: `81360ba6fc3dab6cf9fadef31da135d1608ddc339e92358b1f72123c64b12e5a`

## Bring an LLM provider to the Foundation Models framework

- Video: https://developer.apple.com/videos/play/wwdc2026/339/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: PrivateCloudCompute, FoundationModels, LanguageModelSession, SystemLanguageModel, MLModel, MLComputePlan
- Resources: https://github.com/apple/coreai-models, https://github.com/ml-explore/mlx-swift-lm
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture custom provider routing a Foundation Models prompt to a selected backend; expected streamed model response or provider-unavailable fallback; fallback selected backend unavailability is reported before prompt execution; target custom Foundation Models provider routing; API `PrivateCloudCompute`; digest pinned.
- Takeaways:
  - `Bring an LLM provider to the Foundation Models framework` maps foundation-models, apple-intelligence work to fixture custom provider routing a Foundation Models prompt to a sel...
  - For `Bring an LLM provider to the Foundation Models framework`, expect streamed model response or provider-unavailable fallback and assert selected backend unavailability is rep...
  - Bind `Bring an LLM provider to the Foundation Models framework` to custom Foundation Models provider routing so future prompt, model, or intent changes preserve the same observa...
  - Keep `Bring an LLM provider to the Foundation Models framework` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the firs...
- Code examples: present
- Digest: `9adc6b454c224d480983a2cea045db21404dced2ccf124089cdeb9a5dd9d5844`

## Build agentic app experiences with the Foundation Models framework

- Video: https://developer.apple.com/videos/play/wwdc2026/242/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: Instruments, os_signpost, LanguageModelSession, FoundationModels, SystemLanguageModel, MLModel
- Resources: https://developer.apple.com/documentation/FoundationModels/composing-dynamic-sessions-with-instructions-and-profiles
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `Instruments`; digest pinned.
- Takeaways:
  - `Build agentic app experiences with the Foundation Models framework` maps foundation-models, apple-intelligence work to fixture LanguageModelSession prompt with bounded app cont...
  - For `Build agentic app experiences with the Foundation Models framework`, expect model session returns structured or streamed output or unavailable fallback and assert SystemLan...
  - Bind `Build agentic app experiences with the Foundation Models framework` to Foundation Models session output contract so future prompt, model, or intent changes preserve the sa...
  - Keep `Build agentic app experiences with the Foundation Models framework` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyon...
- Code examples: present
- Digest: `8bbfd9a205a26df9cde65ad2b33266f3c662b4ac4acf4a7604b85c71899f6207`

## Build AI-powered scripts with the fm CLI and Python SDK

- Video: https://developer.apple.com/videos/play/wwdc2026/334/
- Owning skill: `python-apple-fm-sdk`
- Secondary skills: none
- APIs/concepts: apple_fm_sdk, fm CLI, LanguageModelSession, FoundationModels, SystemLanguageModel, Tool
- Resources: https://github.com/apple/python-apple-fm-sdk, https://apple.github.io/python-apple-fm-sdk/
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `python`: fixture Python SDK or fm CLI session prompt with bounded fixture data; expected script records streamed response or environment-unavailable fallback; fallback missing local model support exits with an explicit unavailable result; target Python Foundation Models automation output; API `apple_fm_sdk`; digest pinned.
- Takeaways:
  - `Build AI-powered scripts with the fm CLI and Python SDK` maps python, fm-cli work to fixture Python SDK or fm CLI session prompt with bounded fixture data; start implementation...
  - For `Build AI-powered scripts with the fm CLI and Python SDK`, expect script records streamed response or environment-unavailable fallback and assert missing local model support...
  - Bind `Build AI-powered scripts with the fm CLI and Python SDK` to Python Foundation Models automation output so future prompt, model, or intent changes preserve the same observa...
  - Keep `Build AI-powered scripts with the fm CLI and Python SDK` provenance with linked Apple resources, swift+python examples, and the generated digest before expanding beyond th...
- Code examples: present
- Digest: `8d426ecd7f416d3723d21add9f3d36697ef2a4478879b5b2070c54d2e69df62a`

## Build intelligent Siri experiences with App Schemas

- Video: https://developer.apple.com/videos/play/wwdc2026/240/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: https://developer.apple.com/documentation/AppIntents/integrating-your-messaging-app-with-apple-intelligence, https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system, https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight, https://developer.apple.com/documentation/AppIntents/making-actions-and-content-discoverable-by-apple-intelligence
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppEntity and AppIntent schema resolution case; expected Siri resolves the entity and invokes the intended action; fallback schema resolution failure returns unavailable or disambiguation handling; target App Schema entity resolution and action invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - `Build intelligent Siri experiences with App Schemas` maps app-intents, siri work to fixture AppEntity and AppIntent schema resolution case; start implementation by naming the A...
  - For `Build intelligent Siri experiences with App Schemas`, expect Siri resolves the entity and invokes the intended action and assert schema resolution failure returns unavailab...
  - Bind `Build intelligent Siri experiences with App Schemas` to App Schema entity resolution and action invocation so future prompt, model, or intent changes preserve the same obs...
  - Keep `Build intelligent Siri experiences with App Schemas` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first wor...
- Code examples: present
- Digest: `162cd0bde5fb8c743d6c5ad5bc7ea0af467b16819a04e9cf5b5182318845a35f`

## Build with the new Apple Foundation Model on Private Cloud Compute

- Video: https://developer.apple.com/videos/play/wwdc2026/319/
- Owning skill: `apple-ai-safety-security`
- Secondary skills: none
- APIs/concepts: PrivateCloudCompute, FoundationModels, LanguageModelSession, SystemLanguageModel, ImagePlayground, Vision
- Resources: https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `safety`: fixture Foundation Models request routed by on-device or Private Cloud policy; expected response records selected execution route or unavailable fallback; fallback unavailable route returns explicit fallback before sending request; target Foundation Models execution-route selection; API `PrivateCloudCompute`; digest pinned.
- Takeaways:
  - `Build with the new Apple Foundation Model on Private Cloud Compute` maps safety, privacy work to fixture Foundation Models request routed by on-device or Private Cloud policy;...
  - For `Build with the new Apple Foundation Model on Private Cloud Compute`, expect response records selected execution route or unavailable fallback and assert unavailable route r...
  - Bind `Build with the new Apple Foundation Model on Private Cloud Compute` to Foundation Models execution-route selection so future prompt, model, or intent changes preserve the...
  - Keep `Build with the new Apple Foundation Model on Private Cloud Compute` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyon...
- Code examples: present
- Digest: `d62b0f413254fcaae1feb6351e1d6a083d4de233a3c769a84a4ac97485456578`

## Code Along - Make your app available to Siri

- Video: https://developer.apple.com/videos/play/wwdc2026/344/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut
- Resources: https://developer.apple.com/documentation/AppIntents/integrating-your-calendar-app-with-apple-intelligence, https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system, https://developer.apple.com/documentation/AppIntents/donations-and-discovery, https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture calendar-style App Intent donation and shortcut exposure; expected system surface can discover the action and handle unavailable state; fallback shortcut exposure is hidden or unavailable when app context is missing; target Siri donation and shortcut discoverability; API `AppIntent`; digest pinned.
- Takeaways:
  - `Code Along - Make your app available to Siri` maps app-intents, siri work to fixture calendar-style App Intent donation and shortcut exposure; start implementation by naming th...
  - For `Code Along - Make your app available to Siri`, expect system surface can discover the action and handle unavailable state and assert shortcut exposure is hidden or unavaila...
  - Bind `Code Along - Make your app available to Siri` to Siri donation and shortcut discoverability so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Code Along - Make your app available to Siri` provenance with linked Apple resources, session notes, and the generated digest before expanding beyond the first workflow.
- Code examples: not indexed
- Digest: `39449c8d3e614f803b92951a5eae98767c8d09f9c0f704953a2a24bbbb292e30`

## Coding Intelligence, Machine Learning & AI Group Lab

- Video: https://developer.apple.com/videos/play/wwdc2026/8121/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: Coding Intelligence, Machine Learning & AI Group Lab.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `Evaluations`; digest pinned.
- Takeaways:
  - `Coding Intelligence, Machine Learning & AI Group Lab` maps foundation-models, apple-intelligence work to fixture LanguageModelSession prompt with bounded app context; start imp...
  - For `Coding Intelligence, Machine Learning & AI Group Lab`, expect model session returns structured or streamed output or unavailable fallback and assert SystemLanguageModel ava...
  - Bind `Coding Intelligence, Machine Learning & AI Group Lab` to Foundation Models session output contract so future prompt, model, or intent changes preserve the same observable...
  - Keep `Coding Intelligence, Machine Learning & AI Group Lab` provenance with indexed local resources, session notes, and the generated digest before expanding beyond the first wo...
- Code examples: not indexed
- Digest: `373682647eef00a56e50b7c2250982a101fc2ae6e1c2ab9db83d560cd10093b6`

## Create high-quality images using Image Playground

- Video: https://developer.apple.com/videos/play/wwdc2026/375/
- Owning skill: `apple-ai-media-vision`
- Secondary skills: none
- APIs/concepts: ImagePlayground, ImagePlaygroundConcept, Vision, VisualIntelligence, IntentValueQuery
- Resources: Create high-quality images using Image Playground/Create high-quality images using Image Playground.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `vision`: fixture ImagePlaygroundConcept with text or source-image input; expected generation flow is available or hidden behind an availability fallback; fallback Image Playground availability is checked before showing generation controls; target Image Playground concept input availability; API `ImagePlayground`; digest pinned.
- Takeaways:
  - `Create high-quality images using Image Playground` maps vision, media work to fixture ImagePlaygroundConcept with text or source-image input; start implementation by naming the...
  - For `Create high-quality images using Image Playground`, expect generation flow is available or hidden behind an availability fallback and assert Image Playground availability i...
  - Bind `Create high-quality images using Image Playground` to Image Playground concept input availability so future prompt, model, or intent changes preserve the same observable b...
  - Keep `Create high-quality images using Image Playground` provenance with indexed local resources, swift examples, and the generated digest before expanding beyond the first work...
- Code examples: present
- Digest: `1cb02b122c7ad72318c44212fa50f6e4afcc9df760c8df95bcc33ea476a79e01`

## Create robust evaluations for agentic apps

- Video: https://developer.apple.com/videos/play/wwdc2026/299/
- Owning skill: `evaluations`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, Tool, ToolCall
- Resources: https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature, https://developer.apple.com/documentation/Evaluations/generating-synthetic-evaluation-datasets, https://developer.apple.com/documentation/Evaluations/evaluating-tool-calling-behavior, https://developer.apple.com/documentation/Evaluations/scoring-with-model-as-judge-evaluators
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `evaluations`: fixture evaluation dataset row with prompt, tool, and expected rubric fields; expected evaluation metric records pass/fail output with review notes; fallback missing dataset or model access records an unavailable evaluation result; target agentic evaluation metric stability; API `Evaluations`; digest pinned.
- Takeaways:
  - `Create robust evaluations for agentic apps` maps evaluations, metrics work to fixture evaluation dataset row with prompt, tool, and expected rubric fields; start implementation...
  - For `Create robust evaluations for agentic apps`, expect evaluation metric records pass/fail output with review notes and assert missing dataset or model access records an unava...
  - Bind `Create robust evaluations for agentic apps` to agentic evaluation metric stability so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Create robust evaluations for agentic apps` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `7c16083cb1af09ab1a3fc56fe866532797cd12456bf3fee65772195bb73c5cca`

## Create UI prototypes using agents in Xcode

- Video: https://developer.apple.com/videos/play/wwdc2026/227/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: FoundationModels, LanguageModelSession, SystemLanguageModel, MLModel, MLComputePlan, ModelDeployment
- Resources: Create UI prototypes using agents in Xcode/Create UI prototypes using agents in Xcode.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture SwiftUI preview generated from a bounded app screen request; expected preview renders with real content fixture or records missing-context fallback; fallback prototype request records missing context instead of fabricating UI data; target Xcode agent SwiftUI preview fixture; API `FoundationModels`; digest pinned.
- Takeaways:
  - `Create UI prototypes using agents in Xcode` maps foundation-models, apple-intelligence work to fixture SwiftUI preview generated from a bounded app screen request; start implem...
  - For `Create UI prototypes using agents in Xcode`, expect preview renders with real content fixture or records missing-context fallback and assert prototype request records missi...
  - Bind `Create UI prototypes using agents in Xcode` to Xcode agent SwiftUI preview fixture so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Create UI prototypes using agents in Xcode` provenance with indexed local resources, session notes, and the generated digest before expanding beyond the first workflow.
- Code examples: not indexed
- Digest: `5f6bb64cef64c009c2a9f55b7e7c75e9b9ec14175650d651675d21dadcf5d61b`

## Debug and profile agentic app experiences with Instruments

- Video: https://developer.apple.com/videos/play/wwdc2026/243/
- Owning skill: `apple-ai-performance-debugging`
- Secondary skills: none
- APIs/concepts: Instruments, os_signpost, LanguageModelSession, FoundationModels, SystemLanguageModel, MLModel
- Resources: https://developer.apple.com/documentation/FoundationModels/analyzing-the-runtime-performance-of-your-foundation-models-app
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `performance`: fixture LanguageModelSession run captured with Instruments/signposts; expected trace records latency and model-call boundaries; fallback profiling run records unavailable model state without issuing generation; target Instruments trace boundaries for LanguageModelSession; API `Instruments`; digest pinned.
- Takeaways:
  - `Debug and profile agentic app experiences with Instruments` maps performance, debugging work to fixture LanguageModelSession run captured with Instruments/signposts; start impl...
  - For `Debug and profile agentic app experiences with Instruments`, expect trace records latency and model-call boundaries and assert profiling run records unavailable model state...
  - Bind `Debug and profile agentic app experiences with Instruments` to Instruments trace boundaries for LanguageModelSession so future prompt, model, or intent changes preserve th...
  - Keep `Debug and profile agentic app experiences with Instruments` provenance with linked Apple resources, session notes, and the generated digest before expanding beyond the fir...
- Code examples: not indexed
- Digest: `327f69cb44f722fdd6af41874683f767dfed0e3c994717f5d1d3647acacbe020`

## Discover new capabilities in the App Intents framework

- Video: https://developer.apple.com/videos/play/wwdc2026/345/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut, CoreSpotlight, CSSearchableItem, IntentValueQuery
- Resources: https://developer.apple.com/documentation/AppIntents/adopting-app-intents-to-support-system-experiences, https://developer.apple.com/documentation/AppIntents
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppIntent action with AppEntity resolution fixture; expected system surface resolves the action result or unavailable state; fallback unavailable app context is reported before side effects; target App Intent system-surface invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - `Discover new capabilities in the App Intents framework` maps app-intents, siri work to fixture AppIntent action with AppEntity resolution fixture; start implementation by namin...
  - For `Discover new capabilities in the App Intents framework`, expect system surface resolves the action result or unavailable state and assert unavailable app context is reporte...
  - Bind `Discover new capabilities in the App Intents framework` to App Intent system-surface invocation so future prompt, model, or intent changes preserve the same observable beh...
  - Keep `Discover new capabilities in the App Intents framework` provenance with linked Apple resources, session notes, and the generated digest before expanding beyond the first w...
- Code examples: not indexed
- Digest: `d139d37fc748e261706da6434e82fab13aa8f380a51dc7341c32a3b9d73db972`

## Dive into Core AI model authoring and optimization

- Video: https://developer.apple.com/videos/play/wwdc2026/325/
- Owning skill: `core-ai`
- Secondary skills: `core-ml`
- APIs/concepts: CoreAI, AIModel, AIModelAsset, InferenceFunction, SpecializationOptions, AIModelCache
- Resources: https://apple.github.io/coreai-torch/main/, https://apple.github.io/coreai-torch/main/coreai-core/, https://apple.github.io/coreai-optimization/, https://developer.apple.com/documentation/CoreAI/inspecting-debugging-and-profiling-core-ai-models
- OS relevance: OS27 relevance is source-backed where Core AI runtime or authoring workflows are discussed.
- Workflow: Prototype `core-ai`: fixture Core AI model asset loaded with declared input and output contract; expected Core AI inference returns typed output or model-unavailable fallback; fallback missing model asset fails before runtime inference; target Core AI model-loading and inference boundary; API `CoreAI`; digest pinned.
- Takeaways:
  - `Dive into Core AI model authoring and optimization` maps core-ai, runtime work to fixture Core AI model asset loaded with declared input and output contract; start implementati...
  - For `Dive into Core AI model authoring and optimization`, expect Core AI inference returns typed output or model-unavailable fallback and assert missing model asset fails before...
  - Bind `Dive into Core AI model authoring and optimization` to Core AI model-loading and inference boundary so future prompt, model, or intent changes preserve the same observable...
  - Keep `Dive into Core AI model authoring and optimization` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first work...
- Code examples: present
- Digest: `6e9711160601c56b2d1a58ed60d747f94cbd6d565a5bd7d58030085fd6e72640`

## Explore advanced App Intents features for Siri and Apple Intelligence

- Video: https://developer.apple.com/videos/play/wwdc2026/343/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut
- Resources: https://developer.apple.com/documentation/AppIntentsTesting, https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system, https://developer.apple.com/documentation/AppIntents/donations-and-discovery, https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppIntent action with AppEntity resolution fixture; expected system surface resolves the action result or unavailable state; fallback unavailable app context is reported before side effects; target App Intent system-surface invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - `Explore advanced App Intents features for Siri and Apple Intelligence` maps app-intents, siri work to fixture AppIntent action with AppEntity resolution fixture; start implemen...
  - For `Explore advanced App Intents features for Siri and Apple Intelligence`, expect system surface resolves the action result or unavailable state and assert unavailable app con...
  - Bind `Explore advanced App Intents features for Siri and Apple Intelligence` to App Intent system-surface invocation so future prompt, model, or intent changes preserve the same...
  - Keep `Explore advanced App Intents features for Siri and Apple Intelligence` provenance with linked Apple resources, swift examples, and the generated digest before expanding be...
- Code examples: present
- Digest: `4e96b7c2f01a75c94a685354e7a256ba0ec9bdb2da8420a5e596ef5c07e2939d`

## Improve your prompts by hill-climbing with Evaluations

- Video: https://developer.apple.com/videos/play/wwdc2026/335/
- Owning skill: `evaluations`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature, https://developer.apple.com/documentation/Evaluations/designing-effective-model-judges, https://developer.apple.com/documentation/Evaluations/designing-evaluation-criteria
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `evaluations`: fixture evaluation dataset row with prompt, tool, and expected rubric fields; expected evaluation metric records pass/fail output with review notes; fallback missing dataset or model access records an unavailable evaluation result; target agentic evaluation metric stability; API `Evaluations`; digest pinned.
- Takeaways:
  - `Improve your prompts by hill-climbing with Evaluations` maps evaluations, metrics work to fixture evaluation dataset row with prompt, tool, and expected rubric fields; start im...
  - For `Improve your prompts by hill-climbing with Evaluations`, expect evaluation metric records pass/fail output with review notes and assert missing dataset or model access reco...
  - Bind `Improve your prompts by hill-climbing with Evaluations` to agentic evaluation metric stability so future prompt, model, or intent changes preserve the same observable beha...
  - Keep `Improve your prompts by hill-climbing with Evaluations` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first...
- Code examples: present
- Digest: `469748d9934d59d7050af97399a2e5356e20a209435313d1a63fd979b80c5d16`

## Integrate on-device AI models into your app using Core AI

- Video: https://developer.apple.com/videos/play/wwdc2026/326/
- Owning skill: `core-ai`
- Secondary skills: `core-ml`
- APIs/concepts: CoreAI, AIModel, AIModelAsset, InferenceFunction, SpecializationOptions, AIModelCache
- Resources: https://apple.github.io/coreai-torch/main/, https://apple.github.io/coreai-torch/main/coreai-core/, https://apple.github.io/coreai-optimization/, https://developer.apple.com/documentation/CoreAI
- OS relevance: OS27 relevance is source-backed where Core AI runtime or authoring workflows are discussed.
- Workflow: Prototype `core-ai`: fixture Core AI model asset loaded with declared input and output contract; expected Core AI inference returns typed output or model-unavailable fallback; fallback missing model asset fails before runtime inference; target Core AI model-loading and inference boundary; API `CoreAI`; digest pinned.
- Takeaways:
  - `Integrate on-device AI models into your app using Core AI` maps core-ai, runtime work to fixture Core AI model asset loaded with declared input and output contract; start imple...
  - For `Integrate on-device AI models into your app using Core AI`, expect Core AI inference returns typed output or model-unavailable fallback and assert missing model asset fails...
  - Bind `Integrate on-device AI models into your app using Core AI` to Core AI model-loading and inference boundary so future prompt, model, or intent changes preserve the same obs...
  - Keep `Integrate on-device AI models into your app using Core AI` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the fir...
- Code examples: present
- Digest: `98dc97f98ba7e7c296ef5815b78ba17d3fb7b2ccbddc70aa42fa27d09e5bd70e`

## LLM search using Core Spotlight

- Video: https://developer.apple.com/videos/play/wwdc2026/246/
- Owning skill: `core-spotlight-llm-search`
- Secondary skills: none
- APIs/concepts: CoreSpotlight, CSSearchableItem, IntentValueQuery, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: https://developer.apple.com/documentation/CoreSpotlight/Spotlight-search-tool, https://developer.apple.com/documentation/CoreSpotlight/making-your-indexed-content-available-to-foundation-models
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `core-spotlight`: fixture Core Spotlight indexed item query grounded by app-owned content; expected search tool returns cited indexed results or no-result fallback; fallback empty or unavailable index returns a bounded no-result response; target Core Spotlight grounded-search behavior; API `CoreSpotlight`; digest pinned.
- Takeaways:
  - `LLM search using Core Spotlight` maps core-spotlight, search work to fixture Core Spotlight indexed item query grounded by app-owned content; start implementation by naming the...
  - For `LLM search using Core Spotlight`, expect search tool returns cited indexed results or no-result fallback and assert empty or unavailable index returns a bounded no-result r...
  - Bind `LLM search using Core Spotlight` to Core Spotlight grounded-search behavior so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `LLM search using Core Spotlight` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `ca5ec963a7b0208c6cdb9e05c072b10767bb009935463d376dc580ea1406a9cb`

## Machine Learning & AI Group Lab

- Video: https://developer.apple.com/videos/play/wwdc2026/8016/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: Machine Learning & AI Group Lab.md
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `Evaluations`; digest pinned.
- Takeaways:
  - `Machine Learning & AI Group Lab` maps foundation-models, apple-intelligence work to fixture LanguageModelSession prompt with bounded app context; start implementation by naming...
  - For `Machine Learning & AI Group Lab`, expect model session returns structured or streamed output or unavailable fallback and assert SystemLanguageModel availability is checked...
  - Bind `Machine Learning & AI Group Lab` to Foundation Models session output contract so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Machine Learning & AI Group Lab` provenance with indexed local resources, session notes, and the generated digest before expanding beyond the first workflow.
- Code examples: not indexed
- Digest: `539de2564ef73f63536cf1864b148f6f4bce7008e6678cadb4716879057c8ff0`

## Meet Core AI

- Video: https://developer.apple.com/videos/play/wwdc2026/324/
- Owning skill: `core-ai`
- Secondary skills: `core-ml`
- APIs/concepts: CoreAI, AIModel, AIModelAsset, InferenceFunction, SpecializationOptions, AIModelCache
- Resources: https://apple.github.io/coreai-torch/main/, https://apple.github.io/coreai-torch/main/coreai-core/, https://apple.github.io/coreai-optimization/, https://developer.apple.com/documentation/CoreAI
- OS relevance: OS27 relevance is source-backed where Core AI runtime or authoring workflows are discussed.
- Workflow: Prototype `core-ai`: fixture Core AI model asset loaded with declared input and output contract; expected Core AI inference returns typed output or model-unavailable fallback; fallback missing model asset fails before runtime inference; target Core AI model-loading and inference boundary; API `CoreAI`; digest pinned.
- Takeaways:
  - `Meet Core AI` maps core-ai, runtime work to fixture Core AI model asset loaded with declared input and output contract; start implementation by naming the API boundary and expe...
  - For `Meet Core AI`, expect Core AI inference returns typed output or model-unavailable fallback and assert missing model asset fails before runtime inference.
  - Bind `Meet Core AI` to Core AI model-loading and inference boundary so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Meet Core AI` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `130b72a7cc8be047d8ffed0ccb0271124fb924a9a4f0e4b24194ead9a03ad690`

## Meet the Evaluations framework

- Video: https://developer.apple.com/videos/play/wwdc2026/298/
- Owning skill: `evaluations`
- Secondary skills: none
- APIs/concepts: Evaluations, Dataset, Metric, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/documentation/Evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature, https://developer.apple.com/documentation/Evaluations/designing-evaluation-datasets, https://developer.apple.com/documentation/Evaluations/designing-effective-evaluations, https://developer.apple.com/documentation/Evaluations/evaluating-language-model-responses
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `evaluations`: fixture evaluation dataset row with prompt, tool, and expected rubric fields; expected evaluation metric records pass/fail output with review notes; fallback missing dataset or model access records an unavailable evaluation result; target agentic evaluation metric stability; API `Evaluations`; digest pinned.
- Takeaways:
  - `Meet the Evaluations framework` maps evaluations, metrics work to fixture evaluation dataset row with prompt, tool, and expected rubric fields; start implementation by naming t...
  - For `Meet the Evaluations framework`, expect evaluation metric records pass/fail output with review notes and assert missing dataset or model access records an unavailable evalu...
  - Bind `Meet the Evaluations framework` to agentic evaluation metric stability so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Meet the Evaluations framework` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `ad495dd24fd5ef156507a9cc33f7bc4154fbb804f612c9e69bd0a63d0640c92f`

## Meet the Music Understanding framework

- Video: https://developer.apple.com/videos/play/wwdc2026/253/
- Owning skill: `music-understanding`
- Secondary skills: none
- APIs/concepts: MusicUnderstanding, MusicAnalysis
- Resources: https://developer.apple.com/documentation/MusicUnderstanding/create-visuals-using-musicunderstanding-analysis-results, https://developer.apple.com/documentation/MusicUnderstanding
- OS relevance: OS26+ relevance is limited to the indexed Music Understanding workflow; verify current DocC platform availability before shipping audio analysis code.
- Workflow: Prototype `audio`: fixture MusicUnderstanding analysis request with bounded audio provider input; expected analysis returns requested music signals or unavailable response; fallback unsupported audio input returns an unavailable analysis result; target Music Understanding analysis output contract; API `MusicUnderstanding`; digest pinned.
- Takeaways:
  - `Meet the Music Understanding framework` maps audio, music work to fixture MusicUnderstanding analysis request with bounded audio provider input; start implementation by naming...
  - For `Meet the Music Understanding framework`, expect analysis returns requested music signals or unavailable response and assert unsupported audio input returns an unavailable a...
  - Bind `Meet the Music Understanding framework` to Music Understanding analysis output contract so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `Meet the Music Understanding framework` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `84d065dc42c8821fec64d6ea9a52c68efedd8a54298b067221aa79ce40ce4722`

## Secure your app - mitigate risks to agentic features

- Video: https://developer.apple.com/videos/play/wwdc2026/347/
- Owning skill: `apple-ai-safety-security`
- Secondary skills: none
- APIs/concepts: Tool, ToolCall, FoundationModels, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/security/
- OS relevance: OS26+/OS27 relevance is a safety-review workflow for agentic features; verify API-specific availability separately before shipping side effects.
- Workflow: Prototype `safety`: fixture agentic tool request with side-effect and privacy review inputs; expected safety review records allowed action or blocked fallback; fallback unsafe or unavailable tool path is blocked before side effects; target agentic safety and side-effect gating; API `Tool`; digest pinned.
- Takeaways:
  - `Secure your app - mitigate risks to agentic features` maps safety, privacy work to fixture agentic tool request with side-effect and privacy review inputs; start implementation...
  - For `Secure your app - mitigate risks to agentic features`, expect safety review records allowed action or blocked fallback and assert unsafe or unavailable tool path is blocked...
  - Bind `Secure your app - mitigate risks to agentic features` to agentic safety and side-effect gating so future prompt, model, or intent changes preserve the same observable beha...
  - Keep `Secure your app - mitigate risks to agentic features` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first wo...
- Code examples: present
- Digest: `94074c995bc6f5e1488d9241b630333d21dd8c3cfe23f33d182021e568225938`

## Validate your App Intents adoption with AppIntentsTesting

- Video: https://developer.apple.com/videos/play/wwdc2026/295/
- Owning skill: `app-intents-testing`
- Secondary skills: none
- APIs/concepts: AppIntentsTesting, AppIntent, AppEntity, AppShortcut
- Resources: https://developer.apple.com/documentation/AppIntentsTesting/testing-your-app-intents-code, https://developer.apple.com/documentation/AppIntentsTesting
- OS relevance: OS26+ relevance is limited to App Intents regression workflow coverage; verify current framework availability before expanding system-surface tests.
- Workflow: Prototype `app-intents`: fixture AppIntent test case with resolved entity and parameter fixtures; expected intent validation reports resolved output or explicit failure details; fallback missing entity fixtures fail without invoking app side effects; target AppIntentsTesting resolution contract; API `AppIntentsTesting`; digest pinned.
- Takeaways:
  - `Validate your App Intents adoption with AppIntentsTesting` maps app-intents, testing work to fixture AppIntent test case with resolved entity and parameter fixtures; start impl...
  - For `Validate your App Intents adoption with AppIntentsTesting`, expect intent validation reports resolved output or explicit failure details and assert missing entity fixtures...
  - Bind `Validate your App Intents adoption with AppIntentsTesting` to AppIntentsTesting resolution contract so future prompt, model, or intent changes preserve the same observable...
  - Keep `Validate your App Intents adoption with AppIntentsTesting` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the fir...
- Code examples: present
- Digest: `7bc4bb223e5c5722253ded0efdba72ef21f6a1f9070a87c35076abe84be1ea3a`

## What’s new in image understanding

- Video: https://developer.apple.com/videos/play/wwdc2026/237/
- Owning skill: `apple-ai-media-vision`
- Secondary skills: none
- APIs/concepts: Vision, ImagePlayground, VisualIntelligence, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: https://developer.apple.com/documentation/Vision/segmenting-objects-using-taps-scribbles-or-rectangles, https://developer.apple.com/documentation/Vision/implementing-saliency-based-image-cropping-in-iOS-and-watchOS
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `vision`: fixture image understanding request with bounded visual input; expected image analysis returns structured observations or unavailable fallback; fallback unsupported image input returns an explicit unavailable result; target image understanding output contract; API `Vision`; digest pinned.
- Takeaways:
  - `What’s new in image understanding` maps vision, media work to fixture image understanding request with bounded visual input; start implementation by naming the API boundary and...
  - For `What’s new in image understanding`, expect image analysis returns structured observations or unavailable fallback and assert unsupported image input returns an explicit una...
  - Bind `What’s new in image understanding` to image understanding output contract so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `What’s new in image understanding` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `4070963b6c991c0c419a89459d5ef2206e88d4d0df24c53cd281689ca32df9ca`

## What’s new in Shortcuts

- Video: https://developer.apple.com/videos/play/wwdc2026/310/
- Owning skill: `app-intents-apple-intelligence`
- Secondary skills: none
- APIs/concepts: AppIntent, AppEntity, AppShortcut, MLModel, MLComputePlan, ModelDeployment
- Resources: https://developer.apple.com/design/human-interface-guidelines/notifications, https://developer.apple.com/documentation/technologyoverviews/ai-machine-learning/
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `app-intents`: fixture AppIntent action with AppEntity resolution fixture; expected system surface resolves the action result or unavailable state; fallback unavailable app context is reported before side effects; target App Intent system-surface invocation; API `AppIntent`; digest pinned.
- Takeaways:
  - `What’s new in Shortcuts` maps app-intents, siri work to fixture AppIntent action with AppEntity resolution fixture; start implementation by naming the API boundary and expected...
  - For `What’s new in Shortcuts`, expect system surface resolves the action result or unavailable state and assert unavailable app context is reported before side effects.
  - Bind `What’s new in Shortcuts` to App Intent system-surface invocation so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `What’s new in Shortcuts` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `2133132b773c4e426f5fc45455f3e911d40ad538d95dcafc729603ef18857389`

## What’s new in the Foundation Models framework

- Video: https://developer.apple.com/videos/play/wwdc2026/241/
- Owning skill: `foundation-models`
- Secondary skills: none
- APIs/concepts: Vision, ImagePlayground, VisualIntelligence, FoundationModels, LanguageModelSession, SystemLanguageModel
- Resources: https://developer.apple.com/documentation/FoundationModels/expanding-generation-with-tool-calling, https://developer.apple.com/documentation/FoundationModels/analyzing-images-with-multimodal-prompting, https://developer.apple.com/documentation/FoundationModels/composing-dynamic-sessions-with-instructions-and-profiles, https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute
- OS relevance: OS26+ relevance is source-backed where Apple Intelligence, Foundation Models, App Intents, or media AI workflows are discussed.
- Workflow: Prototype `foundation-models`: fixture LanguageModelSession prompt with bounded app context; expected model session returns structured or streamed output or unavailable fallback; fallback SystemLanguageModel availability is checked before session execution; target Foundation Models session output contract; API `Vision`; digest pinned.
- Takeaways:
  - `What’s new in the Foundation Models framework` maps foundation-models, apple-intelligence work to fixture LanguageModelSession prompt with bounded app context; start implementa...
  - For `What’s new in the Foundation Models framework`, expect model session returns structured or streamed output or unavailable fallback and assert SystemLanguageModel availabili...
  - Bind `What’s new in the Foundation Models framework` to Foundation Models session output contract so future prompt, model, or intent changes preserve the same observable behavior.
  - Keep `What’s new in the Foundation Models framework` provenance with linked Apple resources, swift examples, and the generated digest before expanding beyond the first workflow.
- Code examples: present
- Digest: `4d561c98421d082a5ce39678b5e2aba93e4f6ac18bf9c16ed008217b13861683`
