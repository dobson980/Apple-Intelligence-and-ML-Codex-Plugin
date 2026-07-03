from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
TOPIC_INDEX = ROOT / "generated" / "apple-ai-ml-topic-index.jsonl"
WWDC_INDEX = ROOT / "generated" / "wwdc-extraction-index.jsonl"
WWDC_SOURCES = ROOT / "sources" / "wwdc-sources.json"
SOURCE_QUALITY_REPORT = ROOT / "generated" / "source-quality-report.md"
EXTRACTION_COVERAGE = ROOT / "generated" / "extraction-coverage.json"

BOILERPLATE_EXAMPLE_PHRASES = (
    "source discussion to scope a focused",
    "declaration and source sections",
    "write the smallest call-site check",
    "Add an availability note, one failure path, and a review checkpoint",
    "Create a small Python script for",
)
FILLER_SPECIFICITY_TERMS = {
    "overview",
    "text",
    "source concepts",
    "model integration",
    "deployment",
}
WEAK_FALLBACK_SUMMARY_PHRASES = (
    "has captured source concepts",
    "has captured source tags",
    "is a captured documentation source",
)
DOCC_ARTIFACT_TITLE_RE = re.compile(r"^(?:Figure|Table|Listing|Image)\s*\d+\b", re.IGNORECASE)
MEDIA_ONLY_ANCHOR_RE = re.compile(
    r"^(?:figure|fig|image|media|video|listing|table)[-_]?\d+$",
    re.IGNORECASE,
)
WEAK_WWDC_CUE_FRAGMENTS = (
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
    "session musicunderstandingsession",
    "results session",
    "inside session result",
    "result session",
    "app xcuiapplication",
    "count model",
    "create new session new",
    "init session",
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
)
FINAL_COUNTER_LABELS = (
    "Boilerplate example count",
    "Repeated example structure count",
    "Weak fallback summary count",
    "DocC artifact row count",
    "Weak WWDC cue count",
    "Rows missing required curation metadata count",
    "Semantic recipe mismatch count",
    "Cross-domain recipe leakage count",
    "Invalid cross-skill example count",
    "Missing recipe provenance count",
    "Repeated example title over threshold count",
    "Repeated example opening over threshold count",
)
REQUIRED_WWDC_REVIEW_FIELDS = (
    "workflow_fixture",
    "expected_result",
    "fallback_assertion",
    "regression_target",
)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def topic_rows() -> list[dict[str, Any]]:
    return read_jsonl(TOPIC_INDEX)


def example_rows() -> list[tuple[dict[str, Any], int, dict[str, Any]]]:
    rows: list[tuple[dict[str, Any], int, dict[str, Any]]] = []
    for row in topic_rows():
        for index, example in enumerate(row.get("examples", [])):
            if isinstance(example, dict):
                rows.append((row, index, example))
    return rows


def row_api_terms(row: dict[str, Any]) -> set[str]:
    terms: set[str] = set()
    for symbol in row.get("symbols", []):
        if isinstance(symbol, str) and len(symbol) >= 3 and any(char.isupper() for char in symbol):
            terms.add(symbol.lower())
    for signature in row.get("api_signatures", []):
        if not isinstance(signature, str):
            continue
        head = signature.split("(", 1)[0].strip()
        for token in re.split(r"[^A-Za-z0-9_.]+", head):
            if len(token) >= 3 and ("." in token or "_" in token or any(char.isupper() for char in token)):
                terms.add(token.lower())
    return terms


def term_has_concrete_api(term: str, row: dict[str, Any]) -> bool:
    normalized = term.lower()
    return any(api_term in normalized for api_term in row_api_terms(row))


def media_only_anchor(row: dict[str, Any]) -> str:
    source_url = str(row.get("source_url", ""))
    fragment = urlparse(source_url).fragment
    if fragment and MEDIA_ONLY_ANCHOR_RE.fullmatch(fragment):
        return fragment
    canonical_id = str(row.get("canonical_id", ""))
    match = re.search(r"(?:^|-)(figure|fig|image|media|video|listing|table)-\d+$", canonical_id, re.IGNORECASE)
    return match.group(0) if match else ""


def recipes() -> list[dict[str, Any]]:
    return read_json(ROOT / "sources" / "example-recipes.json")["recipes"]


def copy_validation_subset(tmp_path: Path) -> Path:
    target = tmp_path / "repo"
    for rel in [
        "generated/apple-ai-ml-topic-index.jsonl",
        "generated/apple-doc-crawl-manifest.json",
        "generated/source-quality-report.md",
        "generated/final-review-report.json",
        "sources/wwdc-sources.json",
        "sources/example-recipes.json",
        "schemas/topic-record.schema.json",
    ]:
        destination = target / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, destination)
    return target


def test_example_recipes_declare_domain_eligibility_metadata() -> None:
    required = {
        "key",
        "skills",
        "allowed_primary_skills",
        "allowed_secondary_skills",
        "source_families",
        "forbidden_primary_skills",
        "cross_skill_allowed",
        "requires_any_term",
        "repeatable_title",
    }
    issues = []
    for recipe in recipes():
        label = recipe.get("key", "<missing-key>")
        missing = sorted(required - set(recipe))
        if missing:
            issues.append(f"{label} missing {', '.join(missing)}")
            continue
        if recipe.get("cross_skill_allowed") is not False and recipe.get("cross_skill_allowed") is not True:
            issues.append(f"{label} cross_skill_allowed must be boolean")
        if recipe.get("repeatable_title") is not False:
            issues.append(f"{label} must not use repeatable_title in the final recipe set")
        for field in ("skills", "allowed_primary_skills", "allowed_secondary_skills", "source_families", "forbidden_primary_skills", "requires_any_term"):
            if not isinstance(recipe.get(field), list) or any(not isinstance(item, str) or not item for item in recipe[field]):
                issues.append(f"{label} {field} must be a string list")
        if label.startswith("music-understanding") and "media" in {str(item).lower() for item in recipe.get("keywords", [])}:
            issues.append(f"{label} uses broad media keyword")

    assert issues == [], f"{len(issues)} recipe metadata issues found: {issues[:30]}"


def test_no_boilerplate_examples() -> None:
    offenders = []
    for row, index, example in example_rows():
        body = json.dumps(example, sort_keys=True, ensure_ascii=False)
        for phrase in BOILERPLATE_EXAMPLE_PHRASES:
            if phrase in body:
                offenders.append(f"{row['canonical_id']} examples[{index}] contains {phrase!r}")

    assert offenders == [], f"{len(offenders)} boilerplate examples found: {offenders[:25]}"


def test_examples_have_specificity_metadata() -> None:
    issues = []
    for row, index, example in example_rows():
        label = f"{row['canonical_id']} examples[{index}]"
        if not isinstance(example.get("curation_level"), str) or not example["curation_level"].strip():
            issues.append(f"{label} missing curation_level")
        if not isinstance(example.get("verification_focus"), str) or not example["verification_focus"].strip():
            issues.append(f"{label} missing verification_focus")

        specificity_terms = example.get("specificity_terms")
        if not isinstance(specificity_terms, list):
            issues.append(f"{label} missing specificity_terms")
            continue
        if not 3 <= len(specificity_terms) <= 8:
            issues.append(f"{label} has {len(specificity_terms)} specificity_terms")
        for term in specificity_terms:
            if not isinstance(term, str) or not term.strip():
                issues.append(f"{label} has a blank specificity term")
                continue
            normalized = re.sub(r"\s+", " ", term.strip().lower())
            for filler in FILLER_SPECIFICITY_TERMS:
                if (normalized == filler or filler in normalized) and not term_has_concrete_api(term, row):
                    issues.append(f"{label} uses filler specificity term {term!r}")

    assert issues == [], f"{len(issues)} example curation metadata issues found: {issues[:30]}"


def test_examples_include_recipe_provenance_and_domain_reason() -> None:
    recipe_by_key = {recipe["key"]: recipe for recipe in recipes()}
    issues = []
    allowed_reasons = {"primary-skill", "secondary-skill", "explicit-cross-skill", "manual-curation"}
    for row, index, example in example_rows():
        label = f"{row['canonical_id']} examples[{index}]"
        recipe_key = example.get("recipe_key")
        if recipe_key not in recipe_by_key:
            issues.append(f"{label} has unknown recipe_key {recipe_key!r}")
            continue
        recipe = recipe_by_key[recipe_key]
        if example.get("recipe_skills") != recipe.get("skills"):
            issues.append(f"{label} recipe_skills do not match {recipe_key}")
        if example.get("recipe_source_families") != recipe.get("source_families", []):
            issues.append(f"{label} recipe_source_families do not match {recipe_key}")
        reason = example.get("domain_match_reason")
        if reason not in allowed_reasons:
            issues.append(f"{label} has invalid domain_match_reason {reason!r}")
        if reason == "manual-curation" and not row.get("source_metadata", {}).get("example_curation_note"):
            issues.append(f"{label} manual-curation missing row curation note")

    assert issues == [], f"{len(issues)} example provenance issues found: {issues[:30]}"


def test_known_cross_domain_recipe_leakage_rows_are_clean() -> None:
    protected_ids = {
        "videos-play-wwdc2026-237",
        "documentation-vision-understanding-images-and-video",
        "videos-play-wwdc2026-319",
    }
    blocked_terms = ("music understanding", "audio fixture", "tempo", "beat", "loudness", "decode fallback")
    offenders = []
    for row in topic_rows():
        text = json.dumps(row.get("examples", []), ensure_ascii=False).lower()
        title = str(row.get("title", ""))
        protected = row.get("canonical_id") in protected_ids or title == "What’s new in image understanding"
        if row.get("primary_skill") == "apple-ai-media-vision" and "music-understanding" not in set(row.get("secondary_skills", [])):
            protected = True
        if protected and any(term in text for term in blocked_terms):
            offenders.append(f"{row.get('canonical_id')}: {title}")

    assert offenders == [], f"{len(offenders)} cross-domain recipe leaks found: {offenders[:20]}"


def test_no_weak_fallback_summaries() -> None:
    offenders = []
    for row in topic_rows():
        summary = str(row.get("summary", "")).lower()
        for phrase in WEAK_FALLBACK_SUMMARY_PHRASES:
            if phrase in summary:
                offenders.append(f"{row['canonical_id']} summary contains {phrase!r}")

    assert offenders == [], f"{len(offenders)} weak fallback summaries found: {offenders[:25]}"


def test_no_docc_artifact_topics() -> None:
    offenders = []
    for row in topic_rows():
        if row.get("source_family") != "apple-docc":
            continue
        title = str(row.get("title", ""))
        anchor = media_only_anchor(row)
        if DOCC_ARTIFACT_TITLE_RE.search(title):
            offenders.append(f"{row['canonical_id']} has artifact title {title!r}")
        if anchor:
            offenders.append(f"{row['canonical_id']} has media-only anchor {anchor!r}")

    assert offenders == [], f"{len(offenders)} DocC artifact topics found: {offenders[:25]}"


def test_wwdc_workflows_are_human_readable() -> None:
    manifest = read_json(WWDC_SOURCES)
    generated_rows = read_jsonl(WWDC_INDEX)
    searchable = [
        (str(session.get("title") or session.get("session_title")), json.dumps(session, sort_keys=True).lower())
        for session in manifest.get("sessions", [])
    ]
    searchable.extend(
        (str(row.get("title")), json.dumps(row, sort_keys=True).lower())
        for row in generated_rows
    )
    offenders = []
    for title, body in searchable:
        for fragment in WEAK_WWDC_CUE_FRAGMENTS:
            if fragment in body:
                offenders.append(f"{title} contains weak WWDC cue {fragment!r}")

    assert offenders == [], f"{len(offenders)} weak WWDC cues found: {offenders[:30]}"


def test_wwdc_takeaways_are_not_pretruncated() -> None:
    generated_rows = read_jsonl(WWDC_INDEX)
    offenders = []
    for row in generated_rows:
        title = str(row.get("title") or "<untitled>")
        for index, takeaway in enumerate(row.get("takeaways", [])):
            if isinstance(takeaway, str) and "..." in takeaway:
                offenders.append(f"{title} takeaways[{index}] contains ellipsis truncation")

    assert offenders == [], f"{len(offenders)} pretruncated WWDC takeaways found: {offenders[:30]}"


def test_quality_report_exposes_final_counters() -> None:
    report = SOURCE_QUALITY_REPORT.read_text(encoding="utf-8")

    missing = [f"{label}: 0" for label in FINAL_COUNTER_LABELS if f"{label}: 0" not in report]

    assert missing == []


def test_validate_fails_on_final_quality_counter_regression(tmp_path: Path, monkeypatch: Any) -> None:
    from apple_ai_ml_plugin_pipeline import pipeline_state, validation

    temp_repo = copy_validation_subset(tmp_path)
    report_path = temp_repo / "generated" / "source-quality-report.md"
    report = report_path.read_text(encoding="utf-8")
    final_counter_lines = "\n".join(f"{label}: 0" for label in FINAL_COUNTER_LABELS)
    report = report.replace("WWDC quality count:", final_counter_lines + "\nWWDC quality count:", 1)
    report = report.replace("Boilerplate example count: 0", "Boilerplate example count: 1", 1)
    report_path.write_text(report, encoding="utf-8")

    monkeypatch.setattr(pipeline_state, "REPO_ROOT", temp_repo)
    monkeypatch.setattr(
        validation,
        "public_safety_audit",
        lambda: {
            "status": "pass",
            "forbidden_findings": [],
        },
    )

    errors = validation.validate_source_quality_report(read_json(EXTRACTION_COVERAGE))

    assert any("Boilerplate example count" in error for error in errors), errors


def test_semantic_quality_counters_catch_recipe_mismatches_and_repetition() -> None:
    from apple_ai_ml_plugin_pipeline import quality_gates

    example = {
        "title": "Analyze an audio fixture with Music Understanding signals",
        "summary": (
            "Analyze Music Understanding tempo output from an audio fixture. "
            "Fixture/input: one short audio fixture with expected tempo metadata."
        ),
        "source_url": "https://developer.apple.com/videos/play/wwdc2026/237/",
        "derived_from": "wwdc-public-safe-distillation",
        "example_kind": "api-smoke-test",
        "owning_skill": "apple-ai-media-vision",
        "curation_level": "wwdc-curated",
        "specificity_terms": ["What’s new in image understanding", "Vision", "VisualIntelligence"],
        "verification_focus": "audio fixture, signal confidence, and decode fallback",
        "public_safe": True,
        "recipe_key": "music-understanding-audio-analysis",
        "recipe_skills": ["music-understanding"],
        "recipe_source_families": [],
        "domain_match_reason": "primary-skill",
    }
    rows = [
        {
            "canonical_id": "videos-play-wwdc2026-237",
            "title": "What’s new in image understanding",
            "primary_skill": "apple-ai-media-vision",
            "secondary_skills": [],
            "source_family": "wwdc",
            "tags": ["vision", "media"],
            "examples": [dict(example)],
            "source_metadata": {},
        }
    ]
    repeated_rows = [
        {
            "canonical_id": f"row-{index}",
            "title": f"LanguageModelSession topic {index}",
            "primary_skill": "foundation-models",
            "secondary_skills": [],
            "source_family": "apple-docc",
            "tags": ["foundation-models"],
            "examples": [
                {
                    **example,
                    "title": "Validate guided generation with a typed fixture",
                    "summary": "Validate guided generation for LanguageModelSession output. Fixture/input: typed prompt.",
                    "recipe_key": "foundation-models-guided-generation",
                    "recipe_skills": ["foundation-models", "python-apple-fm-sdk"],
                    "recipe_source_families": [],
                    "domain_match_reason": "primary-skill",
                }
            ],
            "source_metadata": {},
        }
        for index in range(51)
    ]

    counters = quality_gates.final_generated_content_counters(rows + repeated_rows, {"sessions": []})

    assert counters["Semantic recipe mismatch count"] >= 1
    assert counters["Cross-domain recipe leakage count"] >= 1
    assert counters["Invalid cross-skill example count"] >= 1
    assert counters["Repeated example title over threshold count"] >= 1
    assert counters["Repeated example opening over threshold count"] >= 1


def test_semantic_leakage_gate_ignores_audio_domain_and_safety_primary_matches() -> None:
    from apple_ai_ml_plugin_pipeline import quality_gates

    rows = [
        {
            "canonical_id": "documentation-appintents-app-schema-domain-audio",
            "title": "Audio",
            "primary_skill": "app-intents-apple-intelligence",
            "secondary_skills": ["visual-intelligence"],
            "source_family": "apple-docc",
            "tags": ["siri", "shortcuts"],
            "source_metadata": {},
            "examples": [
                {
                    "title": "Adopt an App Schema with a mapped-domain fixture for Audio",
                    "summary": "Make siri observable first when validating `Audio`. Fixture/input: one app noun and action mapped to the selected system schema.",
                    "recipe_key": "app-intents-app-schema",
                    "recipe_skills": ["app-intents-apple-intelligence"],
                    "recipe_source_families": [],
                    "domain_match_reason": "primary-skill",
                }
            ],
        },
        {
            "canonical_id": "videos-play-wwdc2026-347",
            "title": "Secure your app - mitigate risks to agentic features",
            "primary_skill": "apple-ai-safety-security",
            "secondary_skills": [],
            "source_family": "wwdc",
            "tags": ["safety"],
            "source_metadata": {},
            "examples": [
                {
                    "title": "Check private data boundaries with a redacted prompt fixture",
                    "summary": "Fixture/input: one prompt or visual context containing private fields marked for redaction.",
                    "recipe_key": "safety-private-data-boundary",
                    "recipe_skills": [
                        "apple-ai-safety-security",
                        "foundation-models",
                        "visual-intelligence",
                    ],
                    "recipe_source_families": [],
                    "domain_match_reason": "primary-skill",
                }
            ],
        },
    ]

    assert quality_gates.cross_domain_recipe_leakage_count(rows) == 0


def test_topic_record_schema_validation_rejects_v6_regressions() -> None:
    from apple_ai_ml_plugin_pipeline import validation

    row = topic_rows()[0]
    cases = []

    wrong_version = dict(row)
    wrong_version["schema_version"] = 4
    cases.append(wrong_version)

    extra_field = dict(row)
    extra_field["unexpected_field"] = True
    cases.append(extra_field)

    missing_evidence = dict(row)
    missing_evidence.pop("example_evidence", None)
    cases.append(missing_evidence)

    bad_quality = dict(row)
    bad_quality["quality"] = dict(row.get("quality", {}), examples="partial")
    cases.append(bad_quality)

    extra_quality = dict(row)
    extra_quality["quality"] = dict(row.get("quality", {}), hidden="pass")
    cases.append(extra_quality)

    missing_quality = dict(row)
    missing_quality["quality"] = dict(row.get("quality", {}))
    missing_quality["quality"].pop("symbols", None)
    cases.append(missing_quality)

    bad_example = dict(row)
    bad_example["examples"] = [dict(row["examples"][0], curation_level="generic")]
    cases.append(bad_example)

    bad_example_enum = dict(row)
    bad_example_enum["examples"] = [dict(row["examples"][0], derived_from="generic-source")]
    cases.append(bad_example_enum)

    bad_example_url = dict(row)
    bad_example_url["examples"] = [dict(row["examples"][0], source_url="file:///tmp/example")]
    cases.append(bad_example_url)

    missing_recipe_key = dict(row)
    missing_recipe_key["examples"] = [dict(row["examples"][0])]
    missing_recipe_key["examples"][0].pop("recipe_key", None)
    cases.append(missing_recipe_key)

    bad_domain_reason = dict(row)
    bad_domain_reason["examples"] = [dict(row["examples"][0], domain_match_reason="keyword-only")]
    cases.append(bad_domain_reason)

    bad_availability = dict(row)
    bad_availability["availability_evidence"] = dict(row["availability_evidence"], status="unknown")
    cases.append(bad_availability)

    bad_evidence = dict(row)
    bad_evidence["example_evidence"] = [dict(row["example_evidence"][0], public_safe=False)]
    cases.append(bad_evidence)

    for field, value in {
        "canonical_id": "Bad Slug",
        "source_url": "file:///tmp/source",
        "source_root": "http://developer.apple.com/documentation/coreml",
        "primary_skill": "Bad Skill",
        "semantic_hash": "z" * 64,
        "content_hash": "1" * 63,
        "availability_status": "unknown",
        "extraction_status": "unknown",
        "beta": "false",
    }.items():
        candidate = dict(row)
        candidate[field] = value
        cases.append(candidate)

    bad_tags = dict(row)
    bad_tags["tags"] = ["Bad Tag"]
    cases.append(bad_tags)

    bad_secondary = dict(row)
    bad_secondary["secondary_skills"] = ["foundation-models", "foundation-models"]
    cases.append(bad_secondary)

    for candidate in cases:
        assert validation.validate_topic_record_schema([candidate])


def test_final_review_report_validation_rejects_stale_counts(tmp_path: Path, monkeypatch: Any) -> None:
    from apple_ai_ml_plugin_pipeline import pipeline_state, quality_gates, validation

    temp_repo = copy_validation_subset(tmp_path)
    report_path = temp_repo / "generated" / "final-review-report.json"
    report = read_json(report_path)
    report["topic_count"] += 1
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    rows = topic_rows()
    wwdc = read_json(WWDC_SOURCES)
    monkeypatch.setattr(pipeline_state, "REPO_ROOT", temp_repo)

    errors = validation.validate_final_review_report(
        read_json(EXTRACTION_COVERAGE),
        rows,
        {
            "status": "pass",
            "raw_apple_docs_committed": False,
            "raw_wwdc_transcripts_committed": False,
            "apple_images_committed": False,
            "large_copied_sample_blocks": False,
            "secret_patterns_found": False,
        },
        quality_gates.final_generated_content_counters(rows, wwdc),
        "pass-with-limits",
    )

    assert any("topic_count" in error for error in errors), errors


def test_final_review_report_validation_requires_evidence_backed_tracks(tmp_path: Path, monkeypatch: Any) -> None:
    from apple_ai_ml_plugin_pipeline import pipeline_state, quality_gates, validation

    temp_repo = copy_validation_subset(tmp_path)
    report_path = temp_repo / "generated" / "final-review-report.json"
    report = read_json(report_path)
    report["independent_review_tracks"] = [
        {
            "track": "empty-pass-track",
            "status": "pass",
            "reviewer": "codex",
            "reviewed_at": "2026-07-03T00:00:00Z",
            "commands": [],
            "sampled_rows": [],
            "sampled_files": [],
            "findings": [],
            "remediations": [],
            "residual_risk": "",
            "unresolved_p1": 0,
            "unresolved_p2": 0,
            "unresolved_p3": 0,
        }
    ]
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    rows = topic_rows()
    wwdc = read_json(WWDC_SOURCES)
    monkeypatch.setattr(pipeline_state, "REPO_ROOT", temp_repo)

    errors = validation.validate_final_review_report(
        read_json(EXTRACTION_COVERAGE),
        rows,
        {
            "status": "pass",
            "raw_apple_docs_committed": False,
            "raw_wwdc_transcripts_committed": False,
            "apple_images_committed": False,
            "large_copied_sample_blocks": False,
            "secret_patterns_found": False,
        },
        quality_gates.final_generated_content_counters(rows, wwdc),
        "pass-with-limits",
    )

    assert any("review track empty-pass-track" in error for error in errors), errors


def test_wwdc_sessions_have_final_review_metadata() -> None:
    manifest = read_json(WWDC_SOURCES)
    issues = []
    for session in manifest.get("sessions", []):
        title = str(session.get("title") or session.get("session_title") or "<untitled>")
        for field in REQUIRED_WWDC_REVIEW_FIELDS:
            if not isinstance(session.get(field), str) or not session[field].strip():
                issues.append(f"{title} missing {field}")
        if session.get("weak_cue_reviewed") is not True:
            issues.append(f"{title} missing weak_cue_reviewed=true")

    assert issues == [], f"{len(issues)} WWDC sessions missing final review metadata: {issues[:30]}"
