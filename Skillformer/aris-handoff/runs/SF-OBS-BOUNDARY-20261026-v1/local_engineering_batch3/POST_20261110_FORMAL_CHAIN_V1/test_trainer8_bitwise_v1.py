# -*- coding: utf-8 -*-
"""Suite `trainer8b`: the bitwise, evaluation, timing and import-guard tests of test_trainer8_v1 (split for the
server time limit). Successor of test_trainer7_bitwise_v1.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves the script's folder off sys.path

from test_trainer8_v1 import BitwiseV8, EvaluateAndTimingV8, ImportGuardV8, main  # noqa: F401

if __name__ == "__main__":
    main()
