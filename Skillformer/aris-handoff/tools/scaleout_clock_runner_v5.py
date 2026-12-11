"""Reusable clock runner with the same bounded entry-name suffix as gate v4."""
from __future__ import annotations

import hashlib
import re
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V4_SHA256 = "3562bc24bd22376768712b6e68050a4e6264f85d921faf4ecc384fc10b958e01"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_FIX_V2")
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS"
REQUEST = PACKAGE / "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V2.md"
GATE = HERE / "update_scaleout_clock_gate_v4.py"
ENTRY_NAME = re.compile(r"scaleout_clock_remeasure_[a-z0-9][a-z0-9_]{0,8}")
MAX_ENTRY_NAME_CHARS = len("scaleout_clock_remeasure_") + 9


def _load_exact():
    path = HERE / "scaleout_clock_runner_v4.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != RUNNER_V4_SHA256:
        raise RuntimeError("pinned reusable clock runner v4 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_clock_runner_v4_pinned_for_v5")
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


_v4 = _load_exact()
_v4.RECORDS_BASE = RECORDS_BASE
_v4.REQUEST = REQUEST
_v4.GATE = GATE
_v4.ENTRY_NAME = ENTRY_NAME
_v4.__file__ = __file__
_ORIGINAL_CONFIGURE = _v4.configure


def __getattr__(name):
    return getattr(_v4, name)


def configure(entry_name, record_root):
    _v4.require(len(entry_name or "") <= MAX_ENTRY_NAME_CHARS,
                "reusable clock entry name exceeds the fixed length limit")
    return _ORIGINAL_CONFIGURE(entry_name, record_root)


_v4.configure = configure


def run():
    return _v4.run()


def main():
    return _v4.main()


if __name__ == "__main__":
    raise SystemExit(main())
