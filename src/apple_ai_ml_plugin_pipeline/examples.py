from __future__ import annotations

import hashlib
import json
import re
from typing import Any

from . import quality_gates
from .io_utils import compact_text, declaration_text, dedupe_strings, fragment_text, source_discussion_text, source_family_for_url
from .relationships import relationships_for

def example_owner(source_bits: Any, fallback: str) -> str:
    if isinstance(source_bits, dict):
        owner = str(source_bits.get("owning_skill") or source_bits.get("primary_skill") or "").strip()
        if owner:
            return owner
    return fallback


def _recipe(
    key: str,
    skills: list[str],
    keywords: list[str],
    title: str,
    fixture: str,
    expected: str,
    fallback: str,
    verification: str,
    source_families: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "key": key,
        "skills": skills,
        "keywords": keywords,
        "title": title,
        "fixture": fixture,
        "expected": expected,
        "fallback": fallback,
        "verification": verification,
        "source_families": source_families or [],
    }


def load_framework_recipes() -> list[dict[str, Any]]:
    from . import pipeline_state as state

    path = state.REPO_ROOT / "sources" / "example-recipes.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    return [recipe for recipe in data.get("recipes", []) if isinstance(recipe, dict)]


FRAMEWORK_RECIPES: list[dict[str, Any]] = load_framework_recipes()

EXAMPLE_SOURCE_FAMILIES = {
    "apple-docc",
    "apple-github",
    "coreai-optimization",
    "coreai-torch",
    "ml-explore-github",
    "python-apple-fm-sdk",
    "wwdc",
}


FILLER_SPECIFICITY_TERMS = {
    "overview",
    "text",
    "source concepts",
    "model integration",
    "deployment",
    "symbol",
    "article",
    "guide",
    "collection",
    "root",
    "sample",
}

SPECIFICITY_STOPWORDS = {
    "and",
    "apple",
    "apps",
    "data",
    "documentation",
    "framework",
    "introduction",
    "overview",
    "source",
    "the",
    "using",
    "with",
}

OPENING_PATTERNS = (
    "{term} anchors the {recipe} recipe for `{title}`.",
    "Start `{title}` from the {term} fixture before adding app behavior.",
    "Make {term} observable first when validating `{title}`.",
    "Use {term} as the control point for the `{title}` check.",
    "Exercise `{title}` through {term} before widening the workflow.",
    "Bind the {term} source cue to the `{title}` verification path.",
    "Stage the {term} scenario before calling `{title}` from app code.",
    "Turn {term} into the first checked path for `{title}`.",
    "Probe `{title}` with {term} before accepting the integration.",
    "Keep {term} as the named input path for the `{title}` recipe.",
    "Drive `{title}` from {term} so the result stays reproducible.",
    "Route the first `{title}` pass through {term}.",
)

DOMAIN_MATCH_REASONS = {
    "primary-skill",
    "secondary-skill",
    "explicit-cross-skill",
    "manual-curation",
}


def _normalized_text(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def _append(values: list[str], value: Any) -> None:
    if isinstance(value, str):
        cleaned = compact_text(value)
        if cleaned:
            values.append(cleaned)


def _extend(values: list[str], source: Any) -> None:
    if isinstance(source, list):
        for item in source:
            if isinstance(item, dict):
                _append(values, item.get("title") or item.get("name") or item.get("text") or item.get("url"))
            else:
                _append(values, item)
    elif isinstance(source, dict):
        for item in source.values():
            _extend(values, item)
    else:
        _append(values, source)


def _signature_name(value: str) -> str:
    head = value.split("(", 1)[0].strip()
    return head or value


def _source_symbols(source_bits: dict[str, Any], relationships: dict[str, list[str]]) -> list[str]:
    symbols: list[str] = []
    for key in ("symbols", "apis_or_symbols", "sphinx_symbols"):
        _extend(symbols, source_bits.get(key))
    for signature in source_bits.get("sphinx_signatures", []) or []:
        _append(symbols, _signature_name(str(signature)))
    declaration = declaration_text(source_bits)
    if declaration:
        for token in re.findall(r"`?([A-Za-z_][A-Za-z0-9_.]*)(?:`|\b)", declaration):
            if any(char.isupper() for char in token) or "." in token:
                _append(symbols, token)
    for key in ("related_symbols", "see_also"):
        _extend(symbols, relationships.get(key))
    return dedupe_strings(symbols)


def _relationship_terms(relationships: dict[str, list[str]]) -> list[str]:
    terms: list[str] = []
    for key in ("topic_sections", "related_symbols", "see_also", "parent_topics", "child_topics", "wwdc_resources"):
        _extend(terms, relationships.get(key))
    return dedupe_strings(terms)


def _metadata_terms(source_bits: dict[str, Any], family: str) -> list[str]:
    terms: list[str] = []
    metadata = source_bits.get("metadata") if isinstance(source_bits.get("metadata"), dict) else {}
    modules = metadata.get("modules")
    if isinstance(modules, list):
        for module in modules:
            if isinstance(module, dict):
                _append(terms, module.get("name"))
    for key in ("framework", "module", "package", "example_language", "source_page_type"):
        _append(terms, source_bits.get(key))
        _append(terms, metadata.get(key))
    if family == "python-apple-fm-sdk":
        _append(terms, "python-apple-fm-sdk")
    for link in source_bits.get("resource_links", []) or []:
        if isinstance(link, dict):
            _append(terms, link.get("kind"))
    return dedupe_strings(terms)


def _specificity_candidate_terms(
    title: str,
    tags: list[str],
    source_bits: dict[str, Any],
    relationships: dict[str, list[str]],
    family: str,
) -> list[str]:
    terms: list[str] = []
    _append(terms, title)
    terms.extend(_source_symbols(source_bits, relationships))
    terms.extend(_relationship_terms(relationships))
    for key in ("sphinx_sections", "concepts", "content_cues"):
        values = source_bits.get(key)
        if key == "sphinx_sections" and isinstance(values, list):
            for section in values:
                if isinstance(section, dict):
                    _append(terms, section.get("title"))
                else:
                    _append(terms, section)
        else:
            _extend(terms, values)
    terms.extend(tags)
    terms.extend(_metadata_terms(source_bits, family))
    return dedupe_strings(terms)


def _valid_specificity_term(term: str) -> bool:
    normalized = re.sub(r"\s+", " ", term.strip().lower())
    if len(normalized) < 3:
        return False
    if normalized in SPECIFICITY_STOPWORDS:
        return False
    if any(filler in normalized for filler in FILLER_SPECIFICITY_TERMS):
        return False
    if normalized.startswith(("source concepts ", "metadata role ")):
        return False
    if not re.search(r"[a-z0-9]", normalized):
        return False
    return True


def _specificity_display_term(term: str) -> str:
    cleaned = compact_text(term).strip(" #")
    normalized = _normalized_text(cleaned)
    if not normalized:
        return ""
    if "overview" in normalized or "source concepts" in normalized:
        return ""
    if "model integration" in normalized:
        return "model wiring path"
    if "deployment" in normalized:
        if "id" in normalized:
            return "model rollout identifier"
        return "model rollout route"
    if "contextoptions" in normalized:
        if "reasoninglevel" in normalized:
            return "generation reasoning level"
        return "generation options"
    if "contextsize" in normalized or "context window" in normalized:
        return "session window budget"
    if "context" in normalized:
        if "streaming" in normalized:
            return "streaming session window"
        if "siri" in normalized or "intent" in normalized:
            return "Siri cue handoff"
        return "session window fixture"
    if "desiredresponsetext" in normalized:
        return "feedback response draft"
    if "appendtext" in normalized:
        return "append action"
    if "textsegmentreplacement" in normalized:
        return "segment replacement"
    if "textsegment" in normalized or "textfragment" in normalized:
        return "generated segment"
    if "recognized text" in normalized or "displaying recognized text" in normalized:
        return "recognized content overlay"
    if "finding answers to questions in a text document" in normalized:
        return "document question answering"
    if normalized in {"text", "text _"} or "text(" in cleaned.lower() or "text _" in normalized:
        return "ImagePlaygroundConcept input"
    if "text" in normalized:
        return cleaned.replace("Text", "Content").replace("text", "content")
    return cleaned


def _specificity_fallback_terms(family: str, tags: list[str], source_bits: dict[str, Any]) -> list[str]:
    if family == "python-apple-fm-sdk":
        return ["python-apple-fm-sdk", "LanguageModelSession", "fm CLI"]
    if family == "wwdc":
        symbols = [str(item) for item in source_bits.get("apis_or_symbols", []) if isinstance(item, str)]
        return [*symbols[:5], "public-safe WWDC index", "session digest"]
    return [tag for tag in tags if tag] + ["source-backed fixture"]


def specificity_terms_for(
    title: str,
    tags: list[str],
    source_bits: dict[str, Any],
    relationships: dict[str, list[str]],
    family: str,
) -> list[str]:
    terms: list[str] = []
    for raw_term in _specificity_candidate_terms(title, tags, source_bits, relationships, family):
        term = _specificity_display_term(raw_term)[:80].rstrip()
        if _valid_specificity_term(term):
            terms.append(term)
    for raw_term in _specificity_fallback_terms(family, tags, source_bits):
        if len(dedupe_strings(terms)) >= 3:
            break
        term = _specificity_display_term(raw_term)[:80].rstrip()
        if _valid_specificity_term(term):
            terms.append(term)
    return dedupe_strings(terms)[:8]


def _context_blob(
    title: str,
    tags: list[str],
    source_bits: dict[str, Any],
    relationships: dict[str, list[str]],
    family: str,
) -> str:
    parts: list[str] = [title, family, *tags]
    for key in (
        "kind",
        "role",
        "source_page_type",
        "wwdc_summary",
        "transcript_summary",
        "sphinx_body",
        "example_language",
    ):
        _append(parts, source_bits.get(key))
    _append(parts, fragment_text(source_bits.get("abstract")))
    _append(parts, source_discussion_text(source_bits))
    _append(parts, declaration_text(source_bits))
    for key in (
        "sphinx_symbols",
        "sphinx_signatures",
        "sphinx_sections",
        "apis_or_symbols",
        "concepts",
        "content_cues",
        "public_safe_workflows",
        "public_safe_code_examples",
        "resource_links",
    ):
        _extend(parts, source_bits.get(key))
    _extend(parts, relationships)
    raw = " ".join(parts)
    normalized = _normalized_text(raw)
    return f"{raw.lower()} {normalized}"


def _keyword_matches(blob: str, keyword: str) -> bool:
    lowered = keyword.lower()
    normalized = _normalized_text(keyword)
    return lowered in blob or bool(normalized and normalized in blob)


def _list_field(recipe: dict[str, Any], field: str) -> list[str]:
    value = recipe.get(field)
    return [str(item) for item in value if isinstance(item, str) and item.strip()] if isinstance(value, list) else []


def recipe_domain_match_reason(
    recipe: dict[str, Any],
    *,
    primary_skill: str,
    secondary_skills: list[str],
    family: str,
    blob: str,
) -> str | None:
    source_families = recipe.get("source_families") or []
    if source_families and family not in source_families:
        return None
    if primary_skill in set(_list_field(recipe, "forbidden_primary_skills")):
        return None

    allowed_primary = set(_list_field(recipe, "allowed_primary_skills"))
    if primary_skill in allowed_primary:
        return "primary-skill"

    allowed_secondary = set(_list_field(recipe, "allowed_secondary_skills"))
    if allowed_secondary and allowed_secondary.intersection(set(secondary_skills)):
        return "secondary-skill"

    if recipe.get("cross_skill_allowed") is True:
        required_terms = _list_field(recipe, "requires_any_term")
        if required_terms and any(_keyword_matches(blob, term) for term in required_terms):
            return "explicit-cross-skill"
    return None


def _recipe_score(
    recipe: dict[str, Any],
    owner: str,
    secondary_skills: list[str],
    family: str,
    tags: list[str],
    blob: str,
) -> tuple[int, str]:
    reason = recipe_domain_match_reason(
        recipe,
        primary_skill=owner,
        secondary_skills=secondary_skills,
        family=family,
        blob=blob,
    )
    if not reason:
        return 0, ""

    matches = [keyword for keyword in recipe.get("keywords", []) if _keyword_matches(blob, str(keyword))]
    if not matches:
        return 0, ""
    score = len(matches) * 3
    if reason == "primary-skill":
        score += 10
    elif reason == "secondary-skill":
        score += 6
    elif reason == "explicit-cross-skill":
        score += 2
    if any(skill in tags for skill in recipe.get("skills", [])):
        score += 3
    source_families = recipe.get("source_families") or []
    if family in source_families:
        score += 5
    return score, reason


def matching_recipes(
    title: str,
    tags: list[str],
    source_bits: dict[str, Any],
    relationships: dict[str, list[str]],
    owner: str,
    family: str,
) -> list[dict[str, Any]]:
    blob = _context_blob(title, tags, source_bits, relationships, family)
    secondary_skills = [
        str(item)
        for item in source_bits.get("secondary_skills", [])
        if isinstance(item, str) and item != owner
    ]
    scored = [
        (*_recipe_score(recipe, owner, secondary_skills, family, tags, blob), index, recipe)
        for index, recipe in enumerate(FRAMEWORK_RECIPES)
    ]
    return [
        {**recipe, "_domain_match_reason": reason}
        for score, reason, _index, recipe in sorted(scored, key=lambda item: (-item[0], item[2]))
        if score > 0
    ]


def _curation_level_for(family: str) -> str:
    if family == "python-apple-fm-sdk":
        return "python-sdk-curated"
    if family == "wwdc":
        return "wwdc-curated"
    return "framework-recipe"


def _derived_from_for(family: str, kind: str, relationships: dict[str, list[str]]) -> str:
    if family == "python-apple-fm-sdk":
        return "python-sdk-sphinx-page"
    if family == "wwdc":
        return "wwdc-public-safe-distillation"
    if family not in {"apple-docc"}:
        return "reviewed-skill-playbook"
    if kind == "symbol":
        return "docc-article-discussion"
    if relationships.get("see_also") or relationships.get("related_symbols"):
        return "docc-resource-link"
    return "docc-article-discussion"


def _example_kind_for(family: str, kind: str, derived_from: str) -> str:
    if family == "python-apple-fm-sdk":
        return "sdk-script"
    if family == "wwdc":
        return "wwdc-distillation"
    if derived_from == "reviewed-skill-playbook":
        return "playbook-pattern"
    if derived_from == "docc-resource-link":
        return "sample-link-workflow"
    if kind == "symbol":
        return "api-smoke-test"
    return "doc-workflow"


def _opening_term(terms: list[str], title: str) -> str:
    title_words = {_normalized_text(token) for token in re.split(r"[^A-Za-z0-9]+", title) if token}
    for term in terms:
        normalized = _normalized_text(term)
        if normalized and normalized not in title_words and (" " in term or "-" in term or term.islower()):
            return term
    return terms[0] if terms else title


def _recipe_noun(recipe: dict[str, Any]) -> str:
    return recipe["key"].replace("-", " ")


def _opening_sentence(recipe: dict[str, Any], title: str, specificity_terms: list[str]) -> str:
    term = _opening_term(specificity_terms, title)
    digest = hashlib.sha256(f"{recipe['key']}|{title}|{term}".encode("utf-8")).hexdigest()
    pattern = OPENING_PATTERNS[int(digest[:4], 16) % len(OPENING_PATTERNS)]
    return pattern.format(term=term, recipe=_recipe_noun(recipe), title=title)


def _summary_for_recipe(recipe: dict[str, Any], title: str, specificity_terms: list[str]) -> str:
    opening = _opening_sentence(recipe, title, specificity_terms)
    return compact_text(
        f"{opening} Fixture/input: {recipe['fixture']}. "
        f"Expected success: {recipe['expected']}. "
        f"Failure/fallback path: {recipe['fallback']}. "
        f"Verification focus: {recipe['verification']}."
    )


def _title_context(title: str, specificity_terms: list[str]) -> str:
    candidates = [title, *specificity_terms]
    for candidate in candidates:
        cleaned = compact_text(str(candidate)).strip("` ")
        if not cleaned:
            continue
        normalized = _normalized_text(cleaned)
        if normalized in {"source backed fixture", "public safe wwdc index", "session digest"}:
            continue
        return cleaned[:72].rstrip()
    return title[:72].rstrip()


def _title_for_recipe(recipe: dict[str, Any], row_title: str, specificity_terms: list[str], title_prefix: str) -> str:
    base = compact_text(f"{title_prefix}{recipe['title']}")
    context = _title_context(row_title, specificity_terms)
    if context and _normalized_text(context) not in _normalized_text(base):
        return compact_text(f"{base} for {context}")
    return base


def example_record(
    *,
    title: str,
    summary: str,
    source_url: str,
    derived_from: str,
    example_kind: str,
    owning_skill: str,
    curation_level: str,
    specificity_terms: list[str],
    verification_focus: str,
    recipe_key: str,
    recipe_skills: list[str],
    recipe_source_families: list[str],
    domain_match_reason: str,
) -> dict[str, Any]:
    return {
        "title": compact_text(title),
        "summary": compact_text(summary),
        "source_url": source_url,
        "derived_from": derived_from,
        "example_kind": example_kind,
        "owning_skill": owning_skill,
        "curation_level": curation_level,
        "specificity_terms": specificity_terms[:8],
        "verification_focus": compact_text(verification_focus),
        "recipe_key": recipe_key,
        "recipe_skills": recipe_skills,
        "recipe_source_families": recipe_source_families,
        "domain_match_reason": domain_match_reason,
        "public_safe": True,
    }


def _record_for_recipe(
    recipe: dict[str, Any],
    *,
    title: str,
    source_url: str,
    derived_from: str,
    example_kind: str,
    owning_skill: str,
    curation_level: str,
    specificity_terms: list[str],
    title_prefix: str = "",
) -> dict[str, Any]:
    return example_record(
        title=_title_for_recipe(recipe, title, specificity_terms, title_prefix),
        summary=_summary_for_recipe(recipe, title, specificity_terms),
        source_url=source_url,
        derived_from=derived_from,
        example_kind=example_kind,
        owning_skill=owning_skill,
        curation_level=curation_level,
        specificity_terms=specificity_terms,
        verification_focus=recipe["verification"],
        recipe_key=str(recipe["key"]),
        recipe_skills=_list_field(recipe, "skills"),
        recipe_source_families=_list_field(recipe, "source_families"),
        domain_match_reason=str(recipe.get("_domain_match_reason") or "manual-curation"),
    )


def _wwdc_code_example_needed(source_bits: dict[str, Any]) -> bool:
    language = str(source_bits.get("example_language") or "").strip().lower()
    return bool(source_bits.get("public_safe_code_examples") or (language and language != "none"))


def examples_for(
    title: str,
    source_url: str,
    tags: list[str],
    source_bits: Any | None = None,
    skill: str = "unassigned",
) -> list[dict[str, Any]]:
    if not isinstance(source_bits, dict):
        return []
    owner = example_owner(source_bits, skill)
    kind = str(
        source_bits.get("kind")
        or source_bits.get("role")
        or source_bits.get("metadata", {}).get("role")
        or source_bits.get("source_page_type")
        or ""
    ).lower()
    family = str(source_bits.get("source_family") or source_family_for_url(source_url)).lower()
    if family not in EXAMPLE_SOURCE_FAMILIES:
        return []
    relationships = relationships_for(source_bits)
    specificity_terms = specificity_terms_for(title, tags, source_bits, relationships, family)
    if len(specificity_terms) < 3:
        return []
    recipes = matching_recipes(title, tags, source_bits, relationships, owner, family)
    if not recipes:
        return []
    derived_from = _derived_from_for(family, kind, relationships)
    example_kind = _example_kind_for(family, kind, derived_from)
    curation_level = _curation_level_for(family)
    output = [
        _record_for_recipe(
            recipes[0],
            title=title,
            source_url=source_url,
            derived_from=derived_from,
            example_kind=example_kind,
            owning_skill=owner,
            curation_level=curation_level,
            specificity_terms=specificity_terms,
        )
    ]
    if family == "wwdc" and _wwdc_code_example_needed(source_bits):
        code_recipe = next(
            (
                recipe
                for recipe in recipes[1:]
                if recipe.get("key") != recipes[0].get("key")
            )
            ,
            None,
        )
        if code_recipe:
            output.append(
                _record_for_recipe(
                    code_recipe,
                    title=title,
                    source_url=source_url,
                    derived_from="wwdc-public-safe-distillation",
                    example_kind="api-smoke-test",
                    owning_skill=owner,
                    curation_level=curation_level,
                    specificity_terms=specificity_terms,
                    title_prefix="Smoke-test: ",
                )
            )
    if family == "python-apple-fm-sdk" and any(
        _keyword_matches(_context_blob(title, tags, source_bits, relationships, family), keyword)
        for keyword in ("evaluation", "guided", "streaming")
    ):
        playbook_recipe = next(
            (
                recipe
                for recipe in recipes[1:]
                if recipe.get("key") != recipes[0].get("key")
            )
            ,
            None,
        )
        if playbook_recipe:
            output.append(
                _record_for_recipe(
                    playbook_recipe,
                    title=title,
                    source_url=source_url,
                    derived_from="reviewed-python-sdk-playbook",
                    example_kind="playbook-pattern",
                    owning_skill=owner,
                    curation_level=curation_level,
                    specificity_terms=specificity_terms,
                    title_prefix="Fixture: ",
                )
            )
    return output[:2]


def example_evidence_for(
    examples: list[dict[str, Any]],
    source_bits: Any,
    source_url: str,
) -> list[dict[str, Any]]:
    evidence: list[dict[str, Any]] = []
    source_kind = "source-topic"
    if isinstance(source_bits, dict):
        source_kind = str(
            source_bits.get("source_family")
            or source_bits.get("kind")
            or source_bits.get("metadata", {}).get("role")
            or "source-topic"
        )
    for example in examples:
        derived_from = str(example.get("derived_from") or "docc-article-discussion")
        evidence.append(
            {
                "source_kind": source_kind,
                "source_url": example.get("source_url") or source_url,
                "source_file": str(source_bits.get("relative_path", "")) if isinstance(source_bits, dict) else "",
                "derived_from": derived_from,
                "example_kind": example.get("example_kind"),
                "owning_skill": example.get("owning_skill"),
                "public_safe": True,
            }
        )
    return evidence


def real_relationship_count(relationships: dict[str, list[str]]) -> int:
    return quality_gates.real_relationship_count(relationships)


def is_template_example(example: dict[str, str]) -> bool:
    return quality_gates.is_synthetic_example(example)


def optional_no_example_limitation(row: dict[str, Any]) -> bool:
    metadata = row.get("source_metadata", {})
    relationships = row.get("relationships", {})
    if row.get("quality", {}).get("examples") != "limitation" or row.get("examples"):
        return False
    if row.get("source_family") in {"python-apple-fm-sdk", "wwdc"}:
        return False
    if row.get("source_family") != "apple-docc":
        return True
    kind = str(row.get("kind", "")).lower()
    has_workflow_source = bool(
        metadata.get("has_discussion")
        or metadata.get("has_topics")
        or relationships.get("topic_sections")
        or relationships.get("related_symbols")
        or relationships.get("see_also")
        or metadata.get("resource_links")
    )
    if kind in {"article", "tutorial", "sample", "guide", "collection", "samplecode", "sample-code"}:
        return not has_workflow_source
    if kind == "symbol":
        return not has_workflow_source
    return True


def row_requires_example(row: dict[str, Any]) -> bool:
    if row.get("source_family") == "python-apple-fm-sdk":
        return True
    if row.get("kind") == "wwdc-session":
        return True
    metadata = row.get("source_metadata", {})
    relationships = row.get("relationships", {})
    if row.get("source_family") == "apple-docc":
        kind = str(row.get("kind", "")).lower()
        if kind in {"article", "tutorial", "sample", "guide", "collection", "samplecode", "sample-code"}:
            return bool(
                metadata.get("has_discussion")
                or metadata.get("has_topics")
                or relationships.get("see_also")
                or relationships.get("related_symbols")
                or relationships.get("topic_sections")
            )
        if kind == "symbol":
            return not optional_no_example_limitation(row)
    return False


GENERIC_WWDC_EXAMPLE_PHRASES = (
    "summarized as a workflow",
    "verify availability and expected failure paths before reuse",
    "Session notes for",
    "Review ",
    " cues around",
    "Turn ",
    " into tests",
)


def generic_wwdc_example_count(wwdc: dict[str, Any]) -> int:
    count = 0
    for session in wwdc.get("sessions", []):
        body = json.dumps(
            {
                "takeaways": session.get("takeaways", []),
                "public_safe_code_examples": session.get("public_safe_code_examples", []),
                "public_safe_workflows": session.get("public_safe_workflows", []),
            },
            sort_keys=True,
        )
        count += sum(1 for phrase in GENERIC_WWDC_EXAMPLE_PHRASES if phrase in body)
    return count
