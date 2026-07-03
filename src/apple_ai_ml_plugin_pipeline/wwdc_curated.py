from __future__ import annotations

import re
from typing import Any

CURATED_WORKFLOW_FIELD_NAMES = (
    "workflow_fixture",
    "expected_result",
    "fallback_assertion",
    "regression_target",
)

WWDC_STOPWORDS = {
    "about",
    "after",
    "again",
    "also",
    "and",
    "are",
    "await",
    "because",
    "been",
    "bringing",
    "but",
    "can",
    "cover",
    "covers",
    "ever",
    "excited",
    "for",
    "from",
    "glad",
    "good",
    "have",
    "into",
    "like",
    "let",
    "lot",
    "lots",
    "morning",
    "matt",
    "name",
    "not",
    "originaltranscript",
    "our",
    "return",
    "some",
    "that",
    "the",
    "their",
    "this",
    "title",
    "today",
    "transcript",
    "try",
    "well",
    "which",
    "use",
    "using",
    "var",
    "welcome",
    "with",
    "work",
    "you",
    "your",
}

WWDC_LOW_VALUE_PATTERNS = [
    re.compile(pattern)
    for pattern in [
        r"\bgood morning\b",
        r"\bwelcome\b",
        r"\bmy name\b",
        r"\bname\b",
        r"\bengineer\b",
        r"\bevangelist\b",
        r"\bexcited\b",
        r"\bglad\b",
        r"\btoday\b",
        r"\btranscript\b",
        r"\boriginaltranscript\b",
        r"\bchristopher\b",
        r"\bernie\b",
        r"\bjordan\b",
        r"\bmatt\b",
        r"\bprompt prompt\b",
        r"\bsample apps?\b",
        r"\bwhich ever\b",
        r"\bever model\b",
        r"\bbringing visual intelligence\b",
        r"\bdata data\b",
        r"\bsession languagemodelsession\b",
        r"\bresponse await session\b",
        r"\bresponse session\b",
        r"\bresults? await session\b",
        r"\bawait result await session\b",
        r"\bawait session\b",
        r"\btitle app\b",
    ]
]

WWDC_WEAK_CUE_FRAGMENTS = (
    "since visual intelligence was",
    "opening framework nearly any",
    "app intents foundation make",
    "take existing app make",
    "image nil",
    "how bring real content",
    "foundation models apis give",
    "generate content",
    "lot sample apps",
    "well bringing visual intelligence",
    "bringing visual intelligence",
    "which ever model",
    "ever model",
    "data data",
    "session languagemodelsession",
    "response await session",
    "response session",
    "results await session",
    "await result await session",
    "await session",
    "title app",
    "think app intents year",
    "state private showingplayground false",
    "state private sourceimage",
    "state private drawing pkdrawing",
    "people app don",
    "follow explaining how framework",
    "through api show how",
    "talk how framework",
    "many apps looking ways",
    "pretty easy foundation models",
    "over model action new",
    "only runs when app",
    "reason model",
    "session musicunderstandingsession",
    "results session",
    "inside session result",
    "result session",
    "app xcuiapplication",
    "count model",
    "create new session new",
    "init session",
)

CURATED_WORKFLOW_OVERRIDES = {
    "Best practices for integrating visual intelligence in your app": {
        "workflow_fixture": "visual-intelligence query built from app-provided visual context",
        "expected_result": "bounded result or explicit unavailable response",
        "fallback_assertion": "visual intelligence unavailable state returns a bounded response",
        "regression_target": "visual-intelligence result routing",
    },
    "Bring an LLM provider to the Foundation Models framework": {
        "workflow_fixture": "custom provider routing a Foundation Models prompt to a selected backend",
        "expected_result": "streamed model response or provider-unavailable fallback",
        "fallback_assertion": "selected backend unavailability is reported before prompt execution",
        "regression_target": "custom Foundation Models provider routing",
    },
    "Build intelligent Siri experiences with App Schemas": {
        "workflow_fixture": "AppEntity and AppIntent schema resolution case",
        "expected_result": "Siri resolves the entity and invokes the intended action",
        "fallback_assertion": "schema resolution failure returns unavailable or disambiguation handling",
        "regression_target": "App Schema entity resolution and action invocation",
    },
    "Code Along - Make your app available to Siri": {
        "workflow_fixture": "calendar-style App Intent donation and shortcut exposure",
        "expected_result": "system surface can discover the action and handle unavailable state",
        "fallback_assertion": "shortcut exposure is hidden or unavailable when app context is missing",
        "regression_target": "Siri donation and shortcut discoverability",
    },
    "Create high-quality images using Image Playground": {
        "workflow_fixture": "ImagePlaygroundConcept with text or source-image input",
        "expected_result": "generation flow is available or hidden behind an availability fallback",
        "fallback_assertion": "Image Playground availability is checked before showing generation controls",
        "regression_target": "Image Playground concept input availability",
    },
    "Create UI prototypes using agents in Xcode": {
        "workflow_fixture": "SwiftUI preview generated from a bounded app screen request",
        "expected_result": "preview renders with real content fixture or records missing-context fallback",
        "fallback_assertion": "prototype request records missing context instead of fabricating UI data",
        "regression_target": "Xcode agent SwiftUI preview fixture",
    },
    "Debug and profile agentic app experiences with Instruments": {
        "workflow_fixture": "LanguageModelSession run captured with Instruments/signposts",
        "expected_result": "trace records latency and model-call boundaries",
        "fallback_assertion": "profiling run records unavailable model state without issuing generation",
        "regression_target": "Instruments trace boundaries for LanguageModelSession",
    },
}

WWDC_SESSION_URLS = {
    "Apple Intelligence Group Lab": "https://developer.apple.com/videos/play/wwdc2026/8011/",
    "Best practices for integrating visual intelligence in your app": "https://developer.apple.com/videos/play/wwdc2026/297/",
    "Bring an LLM provider to the Foundation Models framework": "https://developer.apple.com/videos/play/wwdc2026/339/",
    "Build agentic app experiences with the Foundation Models framework": "https://developer.apple.com/videos/play/wwdc2026/242/",
    "Build AI-powered scripts with the fm CLI and Python SDK": "https://developer.apple.com/videos/play/wwdc2026/334/",
    "Build intelligent Siri experiences with App Schemas": "https://developer.apple.com/videos/play/wwdc2026/240/",
    "Build with the new Apple Foundation Model on Private Cloud Compute": "https://developer.apple.com/videos/play/wwdc2026/319/",
    "Code Along - Make your app available to Siri": "https://developer.apple.com/videos/play/wwdc2026/344/",
    "Coding Intelligence, Machine Learning & AI Group Lab": "https://developer.apple.com/videos/play/wwdc2026/8121/",
    "Create high-quality images using Image Playground": "https://developer.apple.com/videos/play/wwdc2026/375/",
    "Create robust evaluations for agentic apps": "https://developer.apple.com/videos/play/wwdc2026/299/",
    "Create UI prototypes using agents in Xcode": "https://developer.apple.com/videos/play/wwdc2026/227/",
    "Debug and profile agentic app experiences with Instruments": "https://developer.apple.com/videos/play/wwdc2026/243/",
    "Discover new capabilities in the App Intents framework": "https://developer.apple.com/videos/play/wwdc2026/345/",
    "Dive into Core AI model authoring and optimization": "https://developer.apple.com/videos/play/wwdc2026/325/",
    "Explore advanced App Intents features for Siri and Apple Intelligence": "https://developer.apple.com/videos/play/wwdc2026/343/",
    "Improve your prompts by hill-climbing with Evaluations": "https://developer.apple.com/videos/play/wwdc2026/335/",
    "Integrate on-device AI models into your app using Core AI": "https://developer.apple.com/videos/play/wwdc2026/326/",
    "LLM search using Core Spotlight": "https://developer.apple.com/videos/play/wwdc2026/246/",
    "Machine Learning & AI Group Lab": "https://developer.apple.com/videos/play/wwdc2026/8016/",
    "Meet Core AI": "https://developer.apple.com/videos/play/wwdc2026/324/",
    "Meet the Evaluations framework": "https://developer.apple.com/videos/play/wwdc2026/298/",
    "Meet the Music Understanding framework": "https://developer.apple.com/videos/play/wwdc2026/253/",
    "Secure your app - mitigate risks to agentic features": "https://developer.apple.com/videos/play/wwdc2026/347/",
    "Validate your App Intents adoption with AppIntentsTesting": "https://developer.apple.com/videos/play/wwdc2026/295/",
    "What\u2019s new in image understanding": "https://developer.apple.com/videos/play/wwdc2026/237/",
    "What\u2019s new in Shortcuts": "https://developer.apple.com/videos/play/wwdc2026/310/",
    "What\u2019s new in the Foundation Models framework": "https://developer.apple.com/videos/play/wwdc2026/241/",
}


def curated_workflow_review_fields(
    title: str,
    tags: list[str],
    symbols: list[str],
    concepts: list[str],
) -> dict[str, Any]:
    override = CURATED_WORKFLOW_OVERRIDES.get(title)
    if override:
        return {**override, "weak_cue_reviewed": True}

    session_text = " ".join([title, *tags]).lower()
    api = symbols[0] if symbols else "the mapped API"
    secondary = symbols[1] if len(symbols) > 1 else api
    if "appintentstesting" in session_text or "validate your app intents" in session_text:
        fixture = "AppIntent test case with resolved entity and parameter fixtures"
        expected = "intent validation reports resolved output or explicit failure details"
        fallback = "missing entity fixtures fail without invoking app side effects"
        target = "AppIntentsTesting resolution contract"
    elif "app-intents" in session_text or "app intent" in session_text or "siri" in session_text or "shortcut" in session_text or "app schema" in session_text:
        fixture = "AppIntent action with AppEntity resolution fixture"
        expected = "system surface resolves the action result or unavailable state"
        fallback = "unavailable app context is reported before side effects"
        target = "App Intent system-surface invocation"
    elif "visual-intelligence" in session_text or "visual intelligence" in session_text:
        fixture = "visual-intelligence query with bounded app entity results"
        expected = "IntentValueQuery returns ranked results or unavailable response"
        fallback = "visual query unavailability returns a bounded fallback"
        target = "Visual Intelligence entity-result routing"
    elif "python" in session_text or "fm cli" in session_text:
        fixture = "Python SDK or fm CLI session prompt with bounded fixture data"
        expected = "script records streamed response or environment-unavailable fallback"
        fallback = "missing local model support exits with an explicit unavailable result"
        target = "Python Foundation Models automation output"
    elif "private cloud" in session_text:
        fixture = "Foundation Models request routed by on-device or Private Cloud policy"
        expected = "response records selected execution route or unavailable fallback"
        fallback = "unavailable route returns explicit fallback before sending request"
        target = "Foundation Models execution-route selection"
    elif "secure" in session_text or "risk" in session_text or "privacy" in session_text or "safety" in session_text:
        fixture = "agentic tool request with side-effect and privacy review inputs"
        expected = "safety review records allowed action or blocked fallback"
        fallback = "unsafe or unavailable tool path is blocked before side effects"
        target = "agentic safety and side-effect gating"
    elif "image playground" in session_text or "image-playground" in session_text:
        fixture = "ImagePlaygroundConcept input with reviewed generation context"
        expected = "Image Playground presents generated media or unavailable state"
        fallback = "generation controls stay hidden when Image Playground is unavailable"
        target = "Image Playground availability and output review"
    elif "image" in session_text or "vision" in session_text or "media" in session_text:
        fixture = "image understanding request with bounded visual input"
        expected = "image analysis returns structured observations or unavailable fallback"
        fallback = "unsupported image input returns an explicit unavailable result"
        target = "image understanding output contract"
    elif "evaluation" in session_text or "hill-climbing" in session_text:
        fixture = "evaluation dataset row with prompt, tool, and expected rubric fields"
        expected = "evaluation metric records pass/fail output with review notes"
        fallback = "missing dataset or model access records an unavailable evaluation result"
        target = "agentic evaluation metric stability"
    elif "instruments" in session_text or "profile" in session_text or "debug" in session_text:
        fixture = f"{secondary} run with signpost and latency capture"
        expected = "trace records latency, tool-call boundaries, and unavailable state"
        fallback = "profiling path records unavailable model state without model execution"
        target = "model-call profiling boundary"
    elif "core spotlight" in session_text or "spotlight" in session_text or "search" in session_text:
        fixture = "Core Spotlight indexed item query grounded by app-owned content"
        expected = "search tool returns cited indexed results or no-result fallback"
        fallback = "empty or unavailable index returns a bounded no-result response"
        target = "Core Spotlight grounded-search behavior"
    elif "music" in session_text:
        fixture = "MusicUnderstanding analysis request with bounded audio provider input"
        expected = "analysis returns requested music signals or unavailable response"
        fallback = "unsupported audio input returns an unavailable analysis result"
        target = "Music Understanding analysis output contract"
    elif "core ai" in session_text:
        fixture = "Core AI model asset loaded with declared input and output contract"
        expected = "Core AI inference returns typed output or model-unavailable fallback"
        fallback = "missing model asset fails before runtime inference"
        target = "Core AI model-loading and inference boundary"
    elif "core ml" in session_text:
        fixture = "Core ML model request with declared input and compute constraints"
        expected = "model prediction returns typed output or compute-unavailable fallback"
        fallback = "unsupported compute path reports unavailable prediction state"
        target = "Core ML prediction contract"
    elif "foundation-models" in session_text or "foundation models" in session_text or "apple-intelligence" in session_text:
        fixture = "LanguageModelSession prompt with bounded app context"
        expected = "model session returns structured or streamed output or unavailable fallback"
        fallback = "SystemLanguageModel availability is checked before session execution"
        target = "Foundation Models session output contract"
    else:
        fixture = f"{api} workflow fixture with bounded input and source-backed context"
        expected = f"{api} returns typed output or explicit unavailable fallback"
        fallback = f"{api} unavailable path is asserted before user-visible output"
        target = f"{api} workflow regression"

    return {
        "workflow_fixture": fixture,
        "expected_result": expected,
        "fallback_assertion": fallback,
        "regression_target": target,
        "weak_cue_reviewed": True,
    }
