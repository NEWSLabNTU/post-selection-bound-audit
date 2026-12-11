"""Reusable clock gate with a bounded entry-name suffix.

v3 remains byte-pinned.  The only behavior change is that reusable clock
entry names must be ``scaleout_clock_remeasure_`` plus 1--9 lowercase
alphanumeric/underscore characters.  This keeps the fixed evidence paths
below the reviewed Windows path envelope.
"""
from __future__ import annotations

import hashlib
import re
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V3_SHA256 = "c90b17ddc2edffbe2ef50d6c602232b332834205e57cc4d34d8113f3d82bf0d9"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_FIX_V2")
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS"
ENTRY_NAME = re.compile(r"scaleout_clock_remeasure_[a-z0-9][a-z0-9_]{0,8}")
MAX_ENTRY_NAME_CHARS = len("scaleout_clock_remeasure_") + 9


def _load_exact():
    path = HERE / "update_scaleout_clock_gate_v3.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != GATE_V3_SHA256:
        raise RuntimeError("pinned reusable clock gate v3 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_clock_gate_v3_pinned_for_v4")
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


_v3 = _load_exact()
_v3.RECORDS_BASE = RECORDS_BASE
_v3.ENTRY_NAME = ENTRY_NAME
_v3.__file__ = __file__
_ORIGINAL_CONFIGURE = _v3.configure


def __getattr__(name):
    return getattr(_v3, name)


def configure(entry_name, record_root):
    _v3.require(len(entry_name or "") <= MAX_ENTRY_NAME_CHARS,
                "reusable clock entry name exceeds the fixed length limit")
    return _ORIGINAL_CONFIGURE(entry_name, record_root)


_v3.configure = configure


def run(argv=None):
    return _v3.run(argv)


def main():
    return _v3.main()


if __name__ == "__main__":
    raise SystemExit(main())
