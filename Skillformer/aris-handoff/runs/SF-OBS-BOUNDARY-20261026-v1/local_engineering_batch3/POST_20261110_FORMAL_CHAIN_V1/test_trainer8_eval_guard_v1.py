# -*- coding: utf-8 -*-
"""Suite `trainer8eg`: the evaluation/timing and import-guard classes of test_trainer8_v1 (the rest of trainer8b,
split for the server time limit)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves the script's folder off sys.path

from test_trainer8_v1 import EvaluateAndTimingV8, ImportGuardV8, main  # noqa: F401

if __name__ == "__main__":
    main()
