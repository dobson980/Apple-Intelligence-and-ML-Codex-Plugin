#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_SRC = _ROOT / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from apple_ai_ml_plugin_pipeline import runner as _pipeline
from apple_ai_ml_plugin_pipeline.runner import main as _pipeline_main

if __name__ != "__main__":
    sys.modules[__name__] = _pipeline

if __name__ == "__main__":
    raise SystemExit(_pipeline_main())
