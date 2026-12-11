# -*- coding: utf-8 -*-
"""Suite `trainer8f`: the request-resolution, failure-class, NUMERIC-FIRST masking, V0-scan and latch-window tests of
test_trainer8_v1 (split for the server time limit). Successor of test_trainer7_fail_v1.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves the script's folder off sys.path

from test_trainer8_v1 import (FailureClassesV8, LatchWindowsV8, MaskingV8, OtherScanV8, ResolveV8,  # noqa: F401
                              main)

if __name__ == "__main__":
    main()
