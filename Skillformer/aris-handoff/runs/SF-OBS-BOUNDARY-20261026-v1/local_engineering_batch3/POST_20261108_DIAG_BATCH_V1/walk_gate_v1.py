# -*- coding: utf-8 -*-
"""Test-only gate entry for the server walk: applies walk_patch_v1 (from SF_WALK_LABEL), then runs the real gate v23."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
if not os.environ.get("SF_WALK_LABEL"):
    raise SystemExit("walk gate requires SF_WALK_LABEL")
import walk_patch_v1  # noqa: E402,F401
import a4_action_gate_v23 as gate  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(gate.main(sys.argv[1:]))
