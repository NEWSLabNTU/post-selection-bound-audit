# -*- coding: utf-8 -*-
"""Suite `trainer8ok`: test_trainer8_v1.FailureClassesV8.test_other_kinds alone (about 36 small CPU trainings of trainer
v8 and v7; it did not fit trainer8f's 4,200 s budget on 241 in t241s2c)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I leaves the script's folder off sys.path

import test_trainer8_v1 as t8  # noqa: E402
from test_trainer8_v1 import main  # noqa: E402,F401


class OtherKindsV8(t8.FailureClassesV8):
    pass


for _name in dir(t8.FailureClassesV8):
    if _name.startswith("test") and _name != "test_other_kinds":
        setattr(OtherKindsV8, _name, None)  # not callable: the loader skips it (suite trainer8fr runs it)

if __name__ == "__main__":
    main()
