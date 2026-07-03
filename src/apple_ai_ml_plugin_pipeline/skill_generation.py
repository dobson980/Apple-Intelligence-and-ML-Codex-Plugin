from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

from . import pipeline_state as state
from .pipeline_state import load_playbooks
from .io_utils import write_text
from .reports import wwdc_extraction_row
from .wwdc import wwdc_session_url

def generate_skill_files(rows: list[dict[str, Any]], wwdc: dict[str, Any]) -> None:
    playbooks = load_playbooks()
    rows_by_skill: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        rows_by_skill[row["primary_skill"]].append(row)
        for secondary in row.get("secondary_skills", []):
            rows_by_skill[secondary].append(row)
    sessions_by_skill: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for session in wwdc.get("sessions", []):
        sessions_by_skill[session["owning_skill"]].append(session)
        for secondary in session.get("secondary_skills", []):
            if secondary != session.get("owning_skill"):
                sessions_by_skill[secondary].append(session)

    for skill in state.SKILLS:
        slug = skill["slug"]
        playbook = playbooks[slug]
        skill_dir = state.REPO_ROOT / "skills" / slug
        write_text(skill_dir / "SKILL.md", skill_markdown(skill, playbook))
        write_text(skill_dir / "agents" / "openai.yaml", skill_openai_yaml(skill))
        write_text(
            skill_dir / "references" / "index.md",
            skill_reference_markdown(skill, playbook, rows_by_skill[slug], sessions_by_skill[slug]),
        )
        source_icon = state.REPO_ROOT / "assets" / "skills" / f"{slug}.png"
        if source_icon.exists():
            target_icon = skill_dir / "assets" / "icon.png"
            target_icon.parent.mkdir(parents=True, exist_ok=True)
            target_icon.write_bytes(source_icon.read_bytes())


def skill_markdown(skill: dict[str, Any], playbook: dict[str, Any]) -> str:
    body_lines = [
        "---",
        f"name: {skill['slug']}",
        f"description: \"{skill['description']}\"",
        "---",
        "",
        f"# {skill['display']}",
        "",
        "Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.",
        "Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.",
        "",
        "## When To Use",
        "",
    ]
    body_lines.extend(f"- {item}" for item in playbook.get("use_when", [])[:4])
    body_lines.extend(
        [
            "",
            "## Required Source Reading",
            "",
        ]
    )
    body_lines.extend(f"- {item}" for item in playbook.get("required_source_reading", [])[:4])
    body_lines.extend(
        [
            "",
            "## Workflow",
            "",
        ]
    )
    body_lines.extend(f"{index}. {item}" for index, item in enumerate(playbook.get("workflow", [])[:7], start=1))
    body_lines.extend(
        [
            "",
            "## Verification",
            "",
        ]
    )
    body_lines.extend(f"- {item}" for item in playbook.get("verification", [])[:5])
    body_lines.extend(
        [
            "",
            "## Anti-Patterns",
            "",
        ]
    )
    body_lines.extend(f"- {item}" for item in playbook.get("anti_patterns", [])[:5])
    body_lines.extend(
        [
            "",
            "## Public-Safe Boundaries",
            "",
            "- Do not claim Apple affiliation or use Apple branding assets.",
            "- Do not paste long excerpts from Apple documentation or WWDC transcripts.",
            "- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.",
        ]
    )
    return "\n".join(body_lines)

def skill_openai_yaml(skill: dict[str, Any]) -> str:
    return "\n".join(
        [
            "interface:",
            f"  display_name: \"{skill['display']}\"",
            f"  short_description: \"{skill['short']}\"",
            "  icon_small: \"./assets/icon.png\"",
            "  icon_large: \"./assets/icon.png\"",
            f"  brand_color: \"{skill['color']}\"",
            f"  default_prompt: \"Use ${skill['slug']} to produce source-backed implementation guidance.\"",
            "",
            "policy:",
            "  allow_implicit_invocation: true",
        ]
    )


def skill_reference_markdown(
    skill: dict[str, Any],
    playbook: dict[str, Any],
    rows: list[dict[str, Any]],
    sessions: list[dict[str, Any]],
) -> str:
    source_families = Counter(row["source_family"] for row in rows)
    refresh_skill = skill["slug"] == "apple-doc-refresh"
    lines = [
        f"# {skill['display']} Reference",
        "",
        "This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.",
        "",
        "## Source Families",
        "",
    ]
    if source_families:
        lines.extend(f"- `{family}`: {count} assigned topics" for family, count in sorted(source_families.items()))
    else:
        lines.append("- No generated source families are assigned yet; run `$apple-doc-refresh`.")
    if refresh_skill:
        lines.extend(
            [
                "",
                "## Refresh Source Surfaces",
                "",
                "- `sources/apple-doc-seeds.json` owns public source roots, endpoints, skill ownership, and tags.",
                "- `sources/wwdc-sources.json` owns public-safe WWDC file and session indexing.",
                "- `sources/skill-playbooks/` owns generated workflow, verification, and anti-pattern guidance.",
                "- `schemas/` owns source, topic, coverage, WWDC, and skill manifest contracts.",
                "- `generated/source-graph.json`, `generated/apple-ai-ml-topic-index.jsonl`, `generated/apple-ai-ml-availability.jsonl`, `generated/wwdc-extraction-index.jsonl`, `generated/extraction-coverage.json`, and `generated/source-quality-report.md` are the refresh outputs to inspect.",
                "- This skill is process-backed rather than assigned to one Apple API root; use the repo-local surfaces above as its source evidence.",
            ]
        )
    lines.extend(["", "## Implementation Playbook", ""])
    for pattern in playbook.get("implementation_patterns", []):
        lines.append(f"### {pattern['title']}")
        lines.append("")
        lines.append(pattern["guidance"])
        lines.append("")
    lines.extend(["## Workflow", ""])
    lines.extend(f"{index}. {item}" for index, item in enumerate(playbook.get("workflow", []), start=1))
    lines.extend(["", "## Verification Matrix", ""])
    lines.extend(f"- {item}" for item in playbook.get("verification", []))
    lines.extend(["", "## Anti-Patterns", ""])
    lines.extend(f"- {item}" for item in playbook.get("anti_patterns", []))
    lines.extend(["", "## Source Reading Checklist", ""])
    lines.extend(f"- {item}" for item in playbook.get("required_source_reading", []))
    lines.extend(["", "## Source Topics", ""])
    if rows:
        lines.append("- Full topic index: `generated/apple-ai-ml-topic-index.jsonl`; full availability surface: `generated/apple-ai-ml-availability.jsonl`.")
        if len(rows) > 18:
            lines.append(f"- Showing 18 of {len(rows)} assigned topic rows. Use the full generated index for exhaustive source selection.")
        lines.append("")
    for row in rows[:18]:
        signatures = "; ".join(row.get("api_signatures", [])[:2])
        signature_text = f" Signatures: `{signatures}`." if signatures else ""
        availability = row.get("availability") or "Captured source metadata does not publish platform availability for this topic."
        availability_evidence = row.get("availability_evidence", {})
        if row.get("quality", {}).get("availability") == "limitation":
            reason = availability_evidence.get("verified_absent_reason") or ", ".join(row.get("source_limitations", [])) or "verified-source-limitation"
            evidence_text = (
                " Limitation evidence: "
                f"`{reason}`."
            )
        else:
            evidence_text = f" Availability evidence: `{availability_evidence.get('status', 'source-backed')}`."
        lines.append(f"- [{row['title']}]({row['source_url']}) - {row['summary']} Availability: {availability}{evidence_text} Hash: `{row['semantic_hash']}`.{signature_text}")
    if not rows:
        lines.append("- No generated source topics are assigned yet; run `$apple-doc-refresh`.")
    lines.extend(["", "## WWDC Corpus Notes", ""])
    for session in sessions[:12]:
        link = wwdc_session_url(session)
        prefix = f"[{session['title']}]({link})" if link else session["title"]
        file_note = f" Files indexed: {session.get('file_count', 0)}."
        digest = wwdc_extraction_row(session)["digest_hash"]
        lines.append(f"- {prefix} - {session['transcript_summary']} Source family: `wwdc`. Digest: `{digest}`. Example language: `{session['example_language']}`.{file_note}")
    if not sessions:
        lines.append("- No local WWDC sessions are assigned to this skill.")
    lines.extend(
        [
            "",
            "## Public-Safe Use",
            "",
            "- Cite links and generated hashes when provenance matters.",
            "- Re-check live documentation for beta or OS-specific API names before committing production code.",
            "- Keep examples short and original; refer to Apple samples by link instead of copying them.",
        ]
    )
    return "\n".join(lines)
