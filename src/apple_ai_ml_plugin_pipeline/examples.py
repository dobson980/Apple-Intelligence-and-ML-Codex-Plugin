from __future__ import annotations

import json
from typing import Any

from . import quality_gates
from .io_utils import compact_text, dedupe_strings, public_source_cues, skill_record, source_discussion_text, source_family_for_url
from .relationships import relationships_for

def example_owner(source_bits: Any, fallback: str) -> str:
    if isinstance(source_bits, dict):
        owner = str(source_bits.get("owning_skill") or source_bits.get("primary_skill") or "").strip()
        if owner:
            return owner
    return fallback


def example_record(
    *,
    title: str,
    summary: str,
    source_url: str,
    derived_from: str,
    example_kind: str,
    owning_skill: str,
) -> dict[str, Any]:
    return {
        "title": compact_text(title),
        "summary": compact_text(summary),
        "source_url": source_url,
        "derived_from": derived_from,
        "example_kind": example_kind,
        "owning_skill": owning_skill,
        "public_safe": True,
    }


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
    relationships = relationships_for(source_bits)
    cues = public_source_cues(source_bits, tags)
    primary = cues[0] if cues else title
    secondary = cues[1] if len(cues) > 1 else primary
    output: list[dict[str, Any]] = []

    if family == "python-apple-fm-sdk" or source_bits.get("sphinx_body") or source_bits.get("sphinx_signatures"):
        symbols = dedupe_strings([*source_bits.get("sphinx_symbols", []), *source_bits.get("sphinx_signatures", [])])
        target = symbols[0] if symbols else title
        output.append(
            example_record(
                title=f"Script a {title} SDK check",
                summary=(
                    f"Create a small Python script for `{target}` that opens the SDK page, runs one prompt or CLI path, "
                    "captures the response shape, and records the local environment before using the workflow in a larger evaluation."
                ),
                source_url=source_url,
                derived_from="python-sdk-sphinx-page",
                example_kind="sdk-script",
                owning_skill=owner,
            )
        )
        if "evaluation" in " ".join([title, *tags, *symbols]).lower() or "guided" in " ".join(symbols).lower():
            output.append(
                example_record(
                    title=f"Turn {title} into a repeatable SDK fixture",
                    summary=(
                        "Use the reviewed Python SDK playbook pattern to keep the prompt, expected structured fields, "
                        "streaming behavior, and pass/fail notes in a fixture that can be rerun locally."
                    ),
                    source_url=source_url,
                    derived_from="reviewed-python-sdk-playbook",
                    example_kind="playbook-pattern",
                    owning_skill=owner,
                )
            )
        return output[:2]

    if family == "wwdc" or source_bits.get("wwdc_summary") or source_bits.get("takeaways"):
        workflows = source_bits.get("public_safe_workflows") or []
        workflow_summary = workflows[0] if workflows else (
            f"Use the public-safe distillation for {title} to map the main API concepts to one availability check, one fallback, "
            "and one regression test before expanding the app feature."
        )
        output.append(
            example_record(
                title=f"Apply the {title} session workflow",
                summary=workflow_summary,
                source_url=source_url,
                derived_from="wwdc-public-safe-distillation",
                example_kind="wwdc-distillation",
                owning_skill=owner,
            )
        )
        code_examples = source_bits.get("public_safe_code_examples") or []
        if code_examples:
            output.append(
                example_record(
                    title=f"Smoke-test the {title} sample path",
                    summary=code_examples[0],
                    source_url=source_url,
                    derived_from="wwdc-public-safe-distillation",
                    example_kind="api-smoke-test",
                    owning_skill=owner,
                )
            )
        return output[:2]

    doc_workflow_kinds = {
        "article",
        "collection",
        "collectiongroup",
        "guide",
        "root",
        "sample",
        "samplecode",
        "sample-code",
        "tutorial",
    }
    has_workflow_source = bool(
        source_discussion_text(source_bits)
        or relationships.get("topic_sections")
        or relationships.get("see_also")
        or relationships.get("related_symbols")
        or source_bits.get("resources")
    )
    if kind in doc_workflow_kinds and has_workflow_source:
        sections = relationships.get("topic_sections") or relationships.get("see_also") or relationships.get("related_symbols") or []
        section_note = f" Start with `{sections[0]}` from the source relationships." if sections else ""
        derived_from = "docc-resource-link" if relationships.get("see_also") or relationships.get("related_symbols") else "docc-article-discussion"
        output.append(
            example_record(
                title=f"Use {title} source workflow",
                summary=(
                    f"Use the {title} source discussion to scope a focused {skill_record(owner)['display']} implementation around {primary}. "
                    f"Add an availability note, one failure path, and a review checkpoint for {secondary}.{section_note}"
                ),
                source_url=source_url,
                derived_from=derived_from,
                example_kind="sample-link-workflow" if derived_from == "docc-resource-link" else "doc-workflow",
                owning_skill=owner,
            )
        )
        return output[:1]

    if kind == "symbol" and (
        source_discussion_text(source_bits)
        or relationships.get("topic_sections")
        or relationships.get("related_symbols")
        or relationships.get("see_also")
    ):
        output.append(
            example_record(
                title=f"Smoke-test {title} before integration",
                summary=(
                    f"Use the declaration and source sections for {title} to write the smallest call-site check around {primary}, "
                    "then record the captured availability and expected error behavior."
                ),
                source_url=source_url,
                derived_from="docc-article-discussion",
                example_kind="api-smoke-test",
                owning_skill=owner,
            )
        )
    return output[:1]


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
