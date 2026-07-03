from __future__ import annotations

from typing import Any

from .io_utils import dedupe_strings
from . import quality_gates

def relationships_for(source_bits: Any) -> dict[str, list[str]]:
    if not isinstance(source_bits, dict):
        return {}
    titles = [
        str(section.get("title")).strip()
        for section in (source_bits.get("topicSections", []) or [])[:8]
        if isinstance(section, dict) and section.get("title")
    ]
    references = source_bits.get("references")
    related_symbols: list[str] = []
    see_also: list[str] = []
    if isinstance(references, dict):
        topic_identifiers: set[str] = set()
        for section in source_bits.get("topicSections", []) or []:
            if isinstance(section, dict):
                topic_identifiers.update(str(item) for item in section.get("identifiers", []) if item)
        for identifier in topic_identifiers:
            ref = references.get(identifier)
            if isinstance(ref, dict) and ref.get("title"):
                related_symbols.append(str(ref["title"]))
        for section in source_bits.get("seeAlsoSections", []) or []:
            if not isinstance(section, dict):
                continue
            for identifier in section.get("identifiers", []) or []:
                ref = references.get(str(identifier))
                if isinstance(ref, dict) and ref.get("title"):
                    see_also.append(str(ref["title"]))
    parents: list[str] = []
    hierarchy = source_bits.get("hierarchy")
    if isinstance(hierarchy, dict):
        for path in hierarchy.get("paths", []) or []:
            if isinstance(path, list):
                parents.extend(str(item) for item in path[-3:-1])
    relationships: dict[str, list[str]] = {}
    if titles:
        relationships["topic_sections"] = titles
    if related_symbols:
        relationships["related_symbols"] = dedupe_strings(related_symbols)[:16]
    if see_also:
        relationships["see_also"] = dedupe_strings(see_also)[:16]
    if parents:
        relationships["parent_topics"] = dedupe_strings(parents)[:8]
    if not relationships:
        relationships["no_relationship_reason"] = ["source did not publish topic sections, see-also links, or hierarchy"]
    return relationships


def relationship_evidence_for(relationships: dict[str, list[str]]) -> list[str]:
    field_map = {
        "topic_sections": "topicSections",
        "related_symbols": "references",
        "see_also": "seeAlsoSections",
        "parent_topics": "hierarchy",
        "child_topics": "topicSections",
        "wwdc_resources": "wwdc-resource-links",
        "cross_skill_links": "playbook-cross-skill-links",
        "source_root": "source-root",
    }
    evidence = [field_map[key] for key in relationships if key in field_map]
    if not evidence and relationships.get("no_relationship_reason"):
        return ["verified-relationship-absence:topicSections/references/seeAlsoSections/hierarchy"]
    return evidence



def real_relationship_count(relationships: dict[str, list[str]]) -> int:
    return quality_gates.real_relationship_count(relationships)
