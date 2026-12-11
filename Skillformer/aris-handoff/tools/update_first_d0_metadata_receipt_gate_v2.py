"""Record-aligned one-shot gate for first-D0 metadata runner v3.

The reviewed v1 state machine remains byte-pinned.  This adapter changes only
the fixed entry, request and record paths and makes v2's own bytes the gate
identity.  Gate and runner therefore inspect the same attempt directory.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V1_SHA256 = "1041b4964545fa4c539dd2f9920a7ef526a1846bad68830fb7fe4f6bc5953f31"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_FIRST_D0_METADATA_FIX_V3")
REQUEST = PACKAGE / "FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V4.md"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "FIRST_D0_METADATA_RECEIPT_V3_ATTEMPT1"
ENTRY = "first_d0_metadata_receipt_v2_20261102"


def _load_exact():
    path = HERE / "update_first_d0_metadata_receipt_gate_v1.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != GATE_V1_SHA256:
        raise RuntimeError("pinned first-D0 metadata gate v1 differs")
    module = types.ModuleType("_skillformer_first_d0_metadata_gate_v1_for_v2")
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


_v1 = _load_exact()
_v1.PACKAGE = PACKAGE
_v1.REQUEST = REQUEST
_v1.RECORD_ROOT = RECORD_ROOT
_v1.RECORD = RECORD
_v1.ENTRY = ENTRY
_v1.__file__ = __file__

for _name in dir(_v1):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v1, _name))


def run(argv=None):
    return _v1.run(argv)


def main():
    return _v1.main()


if __name__ == "__main__":
    raise SystemExit(main())
