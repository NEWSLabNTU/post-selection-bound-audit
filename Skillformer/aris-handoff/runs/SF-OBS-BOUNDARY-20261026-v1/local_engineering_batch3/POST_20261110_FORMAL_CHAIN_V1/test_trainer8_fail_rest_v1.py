# -*- coding: utf-8 -*-
"""Suite `trainer8fr`: the failure tests of test_trainer8_v1 except test_other_kinds (split from trainer8f, which ran out
its 4,200 s budget on 241 in t241s2c inside test_other_kinds; that test runs alone as `trainer8ok`)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves the script's folder off sys.path

import test_trainer8_v1 as t8  # noqa: E402  (module import: its FailureClassesV8 is not collected under its own name)
from test_trainer8_v1 import LatchWindowsV8, MaskingV8, OtherScanV8, ResolveV8, main  # noqa: E402,F401


class FailureClassesRestV8(t8.FailureClassesV8):
    test_other_kinds = None  # not callable: the loader skips it (suite trainer8ok runs it)


if __name__ == "__main__":
    main()
