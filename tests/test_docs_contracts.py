from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCAL_COMMANDS = (
    ".venv/bin/python scripts/apple_doc_pipeline.py validate",
    ".venv/bin/python -m pytest -q",
    "PYTHONPATH=. .venv/bin/python tests/test_plugin_contract.py",
)
REQUIRED_HEADER_FIELDS = (
    "Type",
    "For",
    "Answers",
    "Prerequisites",
    "Not covered",
    "Canonical sources",
)


def text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_readme_and_runbook_use_local_venv_commands() -> None:
    combined = text("README.md") + "\n" + text("docs/runbooks/source-refresh.md")
    for command in LOCAL_COMMANDS:
        assert command in combined
    assert "uv " not in combined


def test_ci_uses_setup_python_binary() -> None:
    ci = text(".github/workflows/ci.yml")
    assert "python scripts/apple_doc_pipeline.py validate" in ci
    assert "python -m pytest -q" in ci
    assert "PYTHONPATH=. python tests/test_plugin_contract.py" in ci


def test_substantial_doc_headers_follow_robust_docs_contract() -> None:
    for rel in ["README.md", "CONTRIBUTING.md", "SECURITY.md", "docs/index.md", "docs/runbooks/source-refresh.md"]:
        body = text(rel)
        for field in REQUIRED_HEADER_FIELDS:
            assert f"> **{field}:** " in body, f"{rel} missing {field}"
