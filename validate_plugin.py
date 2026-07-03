#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path


SEMVER_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")
HEX_COLOR_RE = re.compile(r"^#[0-9A-F]{6}$", re.IGNORECASE)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: validate_plugin.py <plugin_root>", file=sys.stderr)
        return 2
    root = Path(argv[1]).resolve()
    errors = validate_plugin(root)
    if errors:
        print("Plugin validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Plugin validation passed: {root}")
    return 0


def validate_plugin(root: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = root / ".codex-plugin" / "plugin.json"
    if not manifest_path.is_file():
        return ["missing `.codex-plugin/plugin.json`"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"plugin.json must be valid JSON: {exc}"]
    if not isinstance(manifest, dict):
        return ["plugin.json must contain an object"]

    for field in ["name", "version", "description", "skills", "interface"]:
        if field not in manifest:
            errors.append(f"plugin.json missing `{field}`")
    version = str(manifest.get("version", ""))
    if not SEMVER_RE.match(version):
        errors.append("plugin.json field `version` must be strict semver")
    skills_path = root / str(manifest.get("skills", "skills"))
    if not skills_path.is_dir():
        errors.append("plugin.json field `skills` must point to a skills directory")

    interface = manifest.get("interface")
    if not isinstance(interface, dict):
        errors.append("plugin.json field `interface` must be an object")
    else:
        if "defaultPrompt" not in interface and "default_prompt" not in interface:
            errors.append("plugin.json interface needs defaultPrompt or default_prompt")
        brand_color = interface.get("brandColor")
        if brand_color is not None and not HEX_COLOR_RE.fullmatch(str(brand_color)):
            errors.append("plugin.json interface.brandColor must use #RRGGBB")

    for skill_md in sorted(skills_path.glob("*/SKILL.md")) if skills_path.is_dir() else []:
        valid, message = validate_skill_file(skill_md)
        if not valid:
            errors.append(f"{skill_md.relative_to(root)}: {message}")
    return errors


def validate_skill_file(skill_md: Path) -> tuple[bool, str]:
    content = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False, "invalid or missing frontmatter"
    try:
        frontmatter = parse_simple_frontmatter(match.group(1))
    except ValueError as exc:
        return False, str(exc)
    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        return False, f"name `{name}` is not hyphen-case"
    if not description:
        return False, "missing description"
    return True, "Skill is valid!"


def parse_simple_frontmatter(text: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"Invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        parsed[key.strip()] = value.strip().strip('"')
    return parsed


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
