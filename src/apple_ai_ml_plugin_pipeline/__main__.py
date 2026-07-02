from __future__ import annotations

import argparse
import json

from .runner import collect_contract_smoke


def main() -> int:
    parser = argparse.ArgumentParser(prog="apple_ai_ml_plugin_pipeline")
    parser.add_argument("--contract-smoke", action="store_true")
    args = parser.parse_args()
    if args.contract_smoke:
        print(json.dumps(collect_contract_smoke(), sort_keys=True))
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
