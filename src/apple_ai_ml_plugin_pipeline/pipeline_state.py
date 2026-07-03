from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
CACHE_ROOT = REPO_ROOT / ".cache" / "apple-docs"
RAW_CACHE = CACHE_ROOT / "raw"
DISCOVERED_PATH = CACHE_ROOT / "discovered.json"
SEEDS_PATH = REPO_ROOT / "sources" / "apple-doc-seeds.json"
PLAYBOOKS_DIR = REPO_ROOT / "sources" / "skill-playbooks"
WWDC_ENV = "APPLE_WWDC_CORPUS"
DEFAULT_WWDC_PATH = Path.home() / "Downloads" / "Foundation Models and CoreML"
WWDC_PATH = Path(os.environ.get(WWDC_ENV, str(DEFAULT_WWDC_PATH))).expanduser()
FORCE_REFRESH = False
OFFLINE = False
SOURCE_ROOT_FILTER: str | None = None
SKILL_FILTER: str | None = None
FAIL_ON_PARTIAL = False
LAST_DEDUPE_SUPPRESSED: list[dict[str, str]] = []
VERIFIED_MISSING_AVAILABILITY = (
    "No Apple-published per-topic availability was found in captured DocC metadata, prose "
    "availability text, or source-root inherited metadata during this refresh."
)
VERIFIED_AT = "2026-07-02T00:00:00Z"

SKILLS: list[dict[str, Any]] = [
    {
        "slug": "foundation-models",
        "display": "Foundation Models",
        "short": "Build with Apple's Foundation Models framework",
        "description": "Foundation Models workflows for Apple Intelligence sessions, prompts, guided generation, Generable types, tools, multimodal input, dynamic profiles, Private Cloud Compute, custom providers, context, safety, and performance.",
        "color": "#1F7A8C",
        "focus": [
            "Choose session boundaries, model/profile assumptions, and prompt context deliberately.",
            "Model structured output with guided generation and validate tool calls before side effects.",
            "Separate on-device, Private Cloud Compute, and custom-provider decisions with explicit privacy notes.",
        ],
    },
    {
        "slug": "core-ai",
        "display": "Core AI",
        "short": "Use Core AI runtime and authoring workflows",
        "description": "Core AI workflows for OS27 runtime adoption, .aimodel assets, Core AI Torch and Optimization, specialization, caching, ahead-of-time compile, debugging, deployment, and Core ML migration boundaries.",
        "color": "#2563EB",
        "focus": [
            "Use Core AI for new runtime and authoring paths where .aimodel deployment is the target.",
            "Plan specialization, caching, and ahead-of-time compilation as build and launch-time concerns.",
            "Keep Core ML migration decisions explicit when existing .mlmodel pipelines are already stable.",
        ],
    },
    {
        "slug": "core-ml",
        "display": "Core ML",
        "short": "Integrate and deploy Core ML models",
        "description": "Core ML workflows for model integration, inputs and outputs, compute devices and plans, model encryption, state, tensors, deployment, and migration boundaries with Core AI.",
        "color": "#0F766E",
        "focus": [
            "Inspect model inputs, outputs, compute plans, and state before wiring UI behavior.",
            "Choose compute devices with latency, memory, battery, and deployment constraints in view.",
            "Document encryption, app thinning, and migration boundaries before replacing a Core ML path.",
        ],
    },
    {
        "slug": "python-apple-fm-sdk",
        "display": "Python Apple FM SDK",
        "short": "Automate Foundation Models with Python and fm",
        "description": "Python Apple FM SDK workflows for the fm CLI and Python package, sessions, streaming, guided generation, tools, evaluation workflows, and runnable Python examples.",
        "color": "#7C3AED",
        "focus": [
            "Use the Python SDK for local scripting, repeatable evaluations, and automation around Foundation Models.",
            "Keep Python examples minimal and environment-scoped; never assume app runtime entitlements.",
            "Separate CLI usage, Python session code, streaming, tools, and evaluation outputs.",
        ],
    },
    {
        "slug": "app-intents-apple-intelligence",
        "display": "App Intents + Apple Intelligence",
        "short": "Expose app actions and entities to system AI",
        "description": "App Intents Apple Intelligence workflows for Siri, Shortcuts, Spotlight, App Schemas, entity and query design, and discoverability across Apple Intelligence surfaces.",
        "color": "#B45309",
        "focus": [
            "Start from app nouns and user-visible actions, then choose AppEntity, query, and intent shapes.",
            "Use App Schemas when a system domain exists; use custom intents only when the app model requires it.",
            "Design result display, disambiguation, and side-effect confirmation before adding shortcuts.",
        ],
    },
    {
        "slug": "visual-intelligence",
        "display": "Visual Intelligence",
        "short": "Integrate Visual Intelligence and semantic search",
        "description": "Visual Intelligence workflows for semantic content search, IntentValueQuery, cross-platform image search, App Intents entities, and system-store integrations.",
        "color": "#BE123C",
        "focus": [
            "Define the entity result people should see before implementing image or semantic search.",
            "Keep IntentValueQuery fast, ranked, and bounded across iOS, iPadOS, and macOS inputs.",
            "Use OpenIntent and semantic content search to bridge system results to deep app navigation.",
        ],
    },
    {
        "slug": "evaluations",
        "display": "Evaluations",
        "short": "Evaluate prompts, tools, and agentic apps",
        "description": "Evaluations workflows for datasets, metrics, model-as-judge checks, tool-call evaluation, prompt hill-climbing, and Swift Testing integration.",
        "color": "#4D7C0F",
        "focus": [
            "Define the behavior under test, dataset, metric, and pass threshold before changing prompts.",
            "Use model-as-judge only with rubrics, calibration examples, and human-review fallbacks.",
            "Track tool-call correctness separately from final-answer quality.",
        ],
    },
    {
        "slug": "app-intents-testing",
        "display": "AppIntentsTesting",
        "short": "Validate App Intents adoption",
        "description": "AppIntentsTesting workflows for intent definitions, entity and query validation, annotations, resolved-result checks, and regression coverage.",
        "color": "#C2410C",
        "focus": [
            "Test entity queries, parameter resolution, annotations, and result contracts independently.",
            "Use fixtures that represent real app nouns without coupling tests to production stores.",
            "Add intent tests before expanding Siri, Shortcuts, Spotlight, or Visual Intelligence exposure.",
        ],
    },
    {
        "slug": "music-understanding",
        "display": "Music Understanding",
        "short": "Analyze music and audio signals",
        "description": "Music Understanding workflows for sessions, analysis types, beat, key, tempo, loudness, instrument results, and audio provider patterns.",
        "color": "#9333EA",
        "focus": [
            "Choose the analysis type and audio provider before building app-facing results.",
            "Treat tempo, key, beat, loudness, and instrument outputs as typed signals with confidence handling.",
            "Keep long-running audio work out of interactive UI paths unless it is precomputed or streamed.",
        ],
    },
    {
        "slug": "apple-ai-media-vision",
        "display": "Apple AI Media Vision",
        "short": "Build media, image, and vision AI workflows",
        "description": "Apple AI media and vision workflows for Vision image understanding, Image Playground, image inputs, tap-to-segment, and media features that do not fit only Visual Intelligence.",
        "color": "#0891B2",
        "focus": [
            "Choose Vision, Visual Intelligence, Image Playground, or media-specific APIs by user task and output type.",
            "Keep image inputs, generated images, and segmentation outputs separated by privacy and review needs.",
            "Avoid using system media APIs as generic remote generation services.",
        ],
    },
    {
        "slug": "image-playground",
        "display": "Image Playground",
        "short": "Build user-mediated Image Playground flows",
        "description": "Image Playground workflows for user-mediated image creation, concepts, source-image consent, SwiftUI sheets, view controllers, generated media provenance, availability, and export review.",
        "color": "#DB2777",
        "focus": [
            "Keep image creation explicit, user-mediated, and reviewable before generated media leaves the app.",
            "Track source concepts, source-image consent, generation state, and exported output as separate provenance fields.",
            "Verify platform availability and cancellation or unavailable-device behavior before committing UI contracts.",
        ],
    },
    {
        "slug": "core-spotlight-llm-search",
        "display": "Core Spotlight LLM Search",
        "short": "Ground Foundation Models with Core Spotlight",
        "description": "Core Spotlight LLM search workflows for making indexed app content available to Foundation Models and designing search tools for grounded answers.",
        "color": "#0369A1",
        "focus": [
            "Index content with stable identifiers, useful attributes, and privacy-aware domain boundaries.",
            "Use Core Spotlight search tools to ground Foundation Models responses in app-owned content.",
            "Validate freshness, ranking, and result explanations before exposing search-backed answers.",
        ],
    },
    {
        "slug": "apple-ai-safety-security",
        "display": "Apple AI Safety Security",
        "short": "Review prompt, tool, privacy, and side-effect risks",
        "description": "Apple AI safety and security workflows for prompt and tool risks, confirmations, side effects, privacy boundaries, Private Cloud Compute, on-device decisions, and provider choices.",
        "color": "#991B1B",
        "focus": [
            "Identify assets, prompt inputs, tool authority, side effects, and data boundaries before implementation.",
            "Require confirmations for irreversible actions and high-risk tool calls.",
            "Document on-device, Private Cloud Compute, and custom-provider tradeoffs as security decisions.",
        ],
    },
    {
        "slug": "apple-ai-performance-debugging",
        "display": "Apple AI Performance Debugging",
        "short": "Profile and debug Apple AI runtime behavior",
        "description": "Apple AI performance debugging workflows for Instruments, Foundation Models profiling, Core AI debugging, memory, latency, model size, and deployment guidance.",
        "color": "#5B21B6",
        "focus": [
            "Measure launch, prompt, tool, model load, and generation latency before optimizing.",
            "Use Instruments and framework-specific diagnostics to separate CPU, GPU, Neural Engine, memory, and I/O causes.",
            "Keep model size, cache, and compile decisions tied to user-visible latency budgets.",
        ],
    },
    {
        "slug": "apple-doc-refresh",
        "display": "Apple Doc Refresh",
        "short": "Refresh public-safe Apple doc indexes",
        "description": "Apple doc refresh workflows for crawling, diffing, validating, and regenerating public-safe references as Apple Intelligence and ML documentation changes.",
        "color": "#334155",
        "focus": [
            "Run discover, crawl, normalize, generate, and validate as separate reviewable stages.",
            "Commit only source manifests, normalized indexes, hashes, summaries, and reports.",
            "Review freshness diffs for new topics, removed topics, changed hashes, and unassigned candidates.",
        ],
    },
]



def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))

def load_playbooks() -> dict[str, dict[str, Any]]:
    playbooks: dict[str, dict[str, Any]] = {}
    for skill in SKILLS:
        slug = skill["slug"]
        path = PLAYBOOKS_DIR / f"{slug}.json"
        if path.exists():
            playbooks[slug] = _read_json(path)
        else:
            playbooks[slug] = fallback_playbook(skill)
    return playbooks


def fallback_playbook(skill: dict[str, Any]) -> dict[str, Any]:
    focus = list(skill["focus"])
    return {
        "slug": skill["slug"],
        "use_when": [
            f"Use when a request needs {skill['display']} implementation or review guidance tied to current Apple source metadata.",
            f"Use when selecting architecture, testing, or rollout boundaries for {skill['display']} work.",
            f"Use when generated source references for {skill['display']} must be refreshed before a production decision.",
        ],
        "required_source_reading": [
            "Generated topic rows for source URLs, semantic hashes, and availability notes.",
            "Assigned WWDC corpus notes for implementation context and adjacent framework cues.",
            "Live Apple documentation or project source when beta API names may have changed.",
        ],
        "workflow": [
            "State the user-visible capability and platform target before choosing APIs.",
            "Read generated source topics and confirm availability, framework names, and constraints.",
            "Choose the narrowest implementation pattern that satisfies the requested workflow.",
            "Add tests, validation, or profiling around the behavior most likely to regress.",
            "Document privacy, safety, performance, and source freshness assumptions before handoff.",
        ],
        "implementation_patterns": [{"title": f"Pattern {index + 1}", "guidance": item} for index, item in enumerate(focus)],
        "verification": [
            "Run relevant unit or integration tests for framework boundary behavior.",
            "Verify generated references still cite source URLs and semantic hashes.",
            "Check platform and OS availability against live documentation when APIs are beta.",
            "Review public-repo-safety before committing examples or generated artifacts.",
        ],
        "anti_patterns": [
            "Do not copy Apple prose, WWDC transcript text, Apple images, or large sample-code blocks.",
            "Do not assume source metadata is current when generated freshness reports show drift.",
            "Do not mix app side effects with model or intent planning without confirmation gates.",
            "Do not collapse privacy, performance, and testing decisions into a single generic note.",
        ],
    }

