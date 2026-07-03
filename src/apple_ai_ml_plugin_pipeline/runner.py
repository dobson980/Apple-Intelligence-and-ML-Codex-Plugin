#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from . import _core


def run_all() -> int:
    """Run the complete refresh pipeline."""

    return _core.run_all()


def collect_contract_smoke() -> dict[str, Any]:
    """Return the lightweight contract smoke payload used by plugin validation."""

    return _core.collect_contract_smoke()


def main(argv: list[str] | None = None) -> int:
    """Parse CLI flags and dispatch to the pipeline implementation."""

    parser = argparse.ArgumentParser(description="Apple Intelligence and ML plugin source pipeline")
    parser.add_argument(
        "command",
        choices=["discover", "crawl", "normalize", "generate", "all", "validate"],
        nargs="?",
        default="all",
    )
    parser.add_argument(
        "--force-refresh",
        action="store_true",
        help="Fetch public source URLs again even when cached copies exist.",
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Use cached public source files only; fail gracefully when a source is absent.",
    )
    parser.add_argument(
        "--source-root",
        help="Limit the refresh to one configured source root URL.",
    )
    parser.add_argument(
        "--skill",
        help="Limit the refresh to source roots assigned to a skill slug.",
    )
    parser.add_argument(
        "--fail-on-partial",
        action="store_true",
        help="Return a failing exit status when validation reports partial extraction coverage.",
    )
    parser.add_argument(
        "--contract-smoke",
        action="store_true",
        help="Print a small JSON contract payload and exit.",
    )
    args = parser.parse_args(argv)

    _core.FORCE_REFRESH = bool(args.force_refresh)
    _core.OFFLINE = bool(args.offline)
    _core.SOURCE_ROOT_FILTER = args.source_root
    _core.SKILL_FILTER = args.skill
    _core.FAIL_ON_PARTIAL = bool(args.fail_on_partial)

    if args.contract_smoke:
        print(json.dumps(collect_contract_smoke(), sort_keys=True))
        return 0
    if args.command == "discover":
        result = _core.discover()
        print(f"Discovered {len(result.get('roots', []))} roots")
        return 0
    if args.command == "crawl":
        result = _core.crawl()
        print(f"Fetched {len(result.get('fetched', []))} source documents")
        return 0
    if args.command == "normalize":
        rows = _core.normalize()
        print(f"Normalized {len(rows)} topic rows")
        return 0
    if args.command == "generate":
        rows = _core.normalize()
        _core.write_topic_index(rows)
        _core.generate_reports(rows, {"fetched": [], "errors": []})
        _core.generate_skill_files(rows, _core.load_or_build_wwdc_sources())
        print(f"Generated reports and skills for {len(rows)} topic rows")
        return 0
    if args.command == "validate":
        return _core.validate()
    if args.command == "all":
        return run_all()
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
