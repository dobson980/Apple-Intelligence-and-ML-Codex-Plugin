from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


PORTABLE_DOCS_AUDIT_COMMAND = ".venv/bin/python scripts/audit_docs.py --json"
USERS_PREFIX = "/" + "Users"
MAINTAINER_HOME = USERS_PREFIX + "/" + ("tom" + "dobson")
CODEX_HOME_RE = re.compile(re.escape(USERS_PREFIX) + r"/[A-Za-z0-9._-]+/" + re.escape(".codex"))
OLD_ROBUST_DOCS_SCRIPT = "robust-docs/scripts/audit_doc_system.py"
SOURCE_QUALITY_REPORT = "generated/source-quality-report.md"


def _tracked_text_files(repo_root: Path) -> list[tuple[str, str]]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=repo_root,
        check=True,
        capture_output=True,
    )
    files: list[tuple[str, str]] = []
    for rel in result.stdout.decode("utf-8").split("\0"):
        if not rel:
            continue
        path = repo_root / rel
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        files.append((rel, text))
    return files


def _issue(path: str, check: str, detail: str) -> dict[str, str]:
    return {"path": path, "check": check, "detail": detail}


def _read_json(path: Path, issues: list[dict[str, str]]) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        issues.append(_issue(str(path), "json", f"could not read JSON: {exc}"))
        return {}
    return value if isinstance(value, dict) else {}


def _fmt(value: Any) -> str:
    return f"{int(value):,}"


def _source_quality_wwdc_count(repo_root: Path, issues: list[dict[str, str]]) -> str:
    path = repo_root / SOURCE_QUALITY_REPORT
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        issues.append(_issue(SOURCE_QUALITY_REPORT, "release-counts", f"could not read document: {exc}"))
        return ""
    matches = re.findall(r"^WWDC quality count:\s*([0-9,]+/[0-9,]+)\s*$", text, re.MULTILINE)
    if len(matches) != 1:
        issues.append(
            _issue(
                SOURCE_QUALITY_REPORT,
                "release-counts",
                f"expected exactly one WWDC quality count line; found {len(matches)}",
            )
        )
        return ""
    return matches[0]


def _release_count_expectations(report: dict[str, Any], wwdc_quality_count: str) -> dict[str, list[tuple[str, str]]]:
    return {
        "README.md": [
            ("generated schema v6 topic rows", f"- {_fmt(report['topic_count'])} generated schema v6 topic rows"),
            ("WWDC sessions", f"- {_fmt(report['wwdc_session_count'])} WWDC sessions"),
            ("curated examples", f"- {_fmt(report['example_count'])} curated examples"),
            ("source limitation entries", f"- {_fmt(report['limitation_count'])} source limitation entries"),
            ("verified limitation rows", f"- {_fmt(report['verified_limitation_rows'])} verified limitation rows"),
            ("unresolved limitation rows", f"- {_fmt(report['unresolved_limitation_rows'])} unresolved limitation rows"),
            ("verified missing-availability rows", f"- {_fmt(report['verified_missing_availability_count'])} verified missing-availability rows"),
            ("unresolved missing availability rows", f"- {_fmt(report['unresolved_missing_availability_count'])} unresolved missing availability rows"),
            ("parser limitation rows", f"- {_fmt(report['parser_limitation_count'])} parser limitation rows"),
        ],
        "docs/reviews/final-release-audit.md": [
            ("Topic rows:", f"- Topic rows: {_fmt(report['topic_count'])} schema v6 rows."),
            ("WWDC sessions:", f"- WWDC sessions: {_fmt(report['wwdc_session_count'])} public-safe curated sessions."),
            ("Curated examples:", f"- Curated examples: {_fmt(report['example_count'])} examples"),
            ("Source limitation entries:", f"- Source limitation entries: {_fmt(report['limitation_count'])}."),
            ("Verified limitation rows:", f"- Verified limitation rows: {_fmt(report['verified_limitation_rows'])} rows; unresolved limitation rows: {_fmt(report['unresolved_limitation_rows'])}."),
            ("Verified missing-availability rows:", f"- Verified missing-availability rows: {_fmt(report['verified_missing_availability_count'])} rows; unresolved missing availability rows: {_fmt(report['unresolved_missing_availability_count'])}."),
            ("Parser limitation count:", f"- Parser limitation count: {_fmt(report['parser_limitation_count'])}."),
        ],
        "docs/runbooks/source-refresh.md": [
            (
                "Current committed final counters:",
                (
                    "- Current committed final counters: "
                    f"{_fmt(report['topic_count'])} topic rows, "
                    f"{_fmt(report['example_count'])} real examples, "
                    f"{wwdc_quality_count} WWDC quality rows, "
                    f"{_fmt(report['verified_limitation_rows'])} verified limitation rows, "
                    f"{_fmt(report['verified_missing_availability_count'])} verified missing-availability rows, "
                    f"{_fmt(report['parser_limitation_count'])} parser limitations, and "
                    f"{_fmt(report['unresolved_limitation_rows'])} unresolved limitations."
                ),
            )
        ],
    }


def _check_release_counts(
    repo_root: Path,
    report: dict[str, Any],
    issues: list[dict[str, str]],
) -> None:
    required_keys = {
        "topic_count",
        "wwdc_session_count",
        "example_count",
        "limitation_count",
        "verified_limitation_rows",
        "unresolved_limitation_rows",
        "verified_missing_availability_count",
        "unresolved_missing_availability_count",
        "parser_limitation_count",
    }
    missing_keys = sorted(required_keys - set(report))
    if missing_keys:
        issues.append(
            _issue(
                "generated/final-review-report.json",
                "release-counts",
                "missing keys: " + ", ".join(missing_keys),
            )
        )
        return

    wwdc_quality_count = _source_quality_wwdc_count(repo_root, issues)
    if not wwdc_quality_count:
        return

    for rel, checks in _release_count_expectations(report, wwdc_quality_count).items():
        try:
            text = (repo_root / rel).read_text(encoding="utf-8")
        except OSError as exc:
            issues.append(_issue(rel, "release-counts", f"could not read document: {exc}"))
            continue
        for marker, phrase in checks:
            if phrase not in text:
                issues.append(_issue(rel, "release-counts", f"missing final-review count phrase: {phrase!r}"))
            for line in text.splitlines():
                if marker in line and phrase not in line:
                    issues.append(_issue(rel, "release-counts", f"stale final-review count line: {line.strip()!r}"))


def _check_verification_docs(repo_root: Path, issues: list[dict[str, str]]) -> None:
    verification_docs = [
        "README.md",
        "docs/reviews/final-release-audit.md",
        "docs/runbooks/source-refresh.md",
    ]
    for rel in verification_docs:
        try:
            text = (repo_root / rel).read_text(encoding="utf-8")
        except OSError as exc:
            issues.append(_issue(rel, "verification-command", f"could not read document: {exc}"))
            continue
        if PORTABLE_DOCS_AUDIT_COMMAND not in text:
            issues.append(_issue(rel, "verification-command", f"missing {PORTABLE_DOCS_AUDIT_COMMAND!r}"))


def _check_final_review_commands(report: dict[str, Any], issues: list[dict[str, str]]) -> None:
    tracks = report.get("independent_review_tracks")
    if not isinstance(tracks, list):
        issues.append(_issue("generated/final-review-report.json", "final-review-commands", "independent_review_tracks must be a list"))
        return

    commands: list[str] = []
    for index, track in enumerate(tracks):
        if not isinstance(track, dict):
            continue
        for command in track.get("commands", []):
            if not isinstance(command, str):
                continue
            commands.append(command)
            if OLD_ROBUST_DOCS_SCRIPT in command or CODEX_HOME_RE.search(command):
                issues.append(
                    _issue(
                        "generated/final-review-report.json",
                        "final-review-commands",
                        f"track {index} uses non-portable command: {command}",
                    )
                )
    if PORTABLE_DOCS_AUDIT_COMMAND not in commands:
        issues.append(
            _issue(
                "generated/final-review-report.json",
                "final-review-commands",
                f"missing {PORTABLE_DOCS_AUDIT_COMMAND!r}",
            )
        )


def audit_docs(repo_root: Path) -> dict[str, Any]:
    repo_root = repo_root.resolve()
    issues: list[dict[str, str]] = []
    tracked_text = _tracked_text_files(repo_root)
    documents_checked = [rel for rel, _ in tracked_text]

    for rel, text in tracked_text:
        if MAINTAINER_HOME in text:
            issues.append(_issue(rel, "local-home-path", "contains maintainer-local home path"))
        if CODEX_HOME_RE.search(text):
            issues.append(_issue(rel, "local-codex-path", "contains local .codex path"))

    report = _read_json(repo_root / "generated" / "final-review-report.json", issues)
    if report:
        _check_release_counts(repo_root, report, issues)
        _check_final_review_commands(report, issues)
    _check_verification_docs(repo_root, issues)

    return {
        "repo_root": str(repo_root),
        "documents_checked": documents_checked,
        "issues": issues,
        "summary": {"total_issues": len(issues)},
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit public documentation portability and release evidence.")
    parser.add_argument("repo_root", nargs="?", default=".", help="Repository root to audit.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    result = audit_docs(Path(args.repo_root))
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=True))
    else:
        for issue in result["issues"]:
            print(f"{issue['path']}: {issue['check']}: {issue['detail']}")
        print(f"Total issues: {result['summary']['total_issues']}")
    return 1 if result["summary"]["total_issues"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
