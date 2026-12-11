"""Fail-closed waiting metadata runner for the historical first D0.

v2 remains byte-pinned and unchanged.  This adapter moves the request and
record directory to the v3 package, binds the matching gate v2, and changes
the rendered pressure-gate call from an ``||`` list to a standalone command.
That keeps ``set -e`` active inside every sample/format check.  Thresholds,
wait duration, receipt command and all read/write boundaries are unchanged.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_FIRST_D0_METADATA_FIX_V3")
REQUEST = PACKAGE / "FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V4.md"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "FIRST_D0_METADATA_RECEIPT_V3_ATTEMPT1"
GATE = HERE / "update_first_d0_metadata_receipt_gate_v2.py"
ENTRY = "first_d0_metadata_receipt_v2_20261102"
RUNNER_V2_SHA256 = "e3f7b2ccd3ae701294ea82cb705cb29f6c35750fa560a38a22b5d5ce810a52f0"


def _load_exact():
    path = HERE / "first_d0_metadata_receipt_runner_v2.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != RUNNER_V2_SHA256:
        raise RuntimeError("pinned first-D0 metadata runner v2 differs")
    module = types.ModuleType("_skillformer_first_d0_metadata_v2_pinned_for_v3")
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


_v2 = _load_exact()
Refused = _v2.Refused
require = _v2.require

_v2.PACKAGE = PACKAGE
_v2.REQUEST = REQUEST
_v2.RECORD_ROOT = RECORD_ROOT
_v2.RECORD = RECORD
_v2._v1.PACKAGE = PACKAGE
_v2._v1.REQUEST = REQUEST
_v2._v1.RECORD_ROOT = RECORD_ROOT
_v2._v1.RECORD = RECORD
_v2._v1.GATE = GATE
_v2._v1.ENTRY = ENTRY
_ORIGINAL_BUILD_REMOTE_SCRIPT = _v2.build_remote_script


def build_remote_script():
    raw = _ORIGINAL_BUILD_REMOTE_SCRIPT()
    old = b"\nread_pressure || fail pressure_gate_timeout\n"
    new = b"\nread_pressure\n"
    require(raw.count(old) == 1,
            "pinned v2 pressure-gate call was not found exactly once")
    result = raw.replace(old, new)
    require(old not in result and result.count(new) == 1,
            "standalone pressure-gate call differs")
    require(result.index(new) < result.index(
        b'/usr/bin/mkdir -m 700 -- "$WORK"'),
        "standalone pressure gate is not before the first remote write")
    require(len(result) <= _v2._v1.MAX_REMOTE_SCRIPT_BYTES,
            "metadata v3 script exceeds transport ceiling")
    return result


_v2.build_remote_script = build_remote_script
_v2._v1.build_remote_script = build_remote_script
_v2.__file__ = __file__
_v2._v1.__file__ = __file__


def __getattr__(name):
    return getattr(_v2, name)


def run():
    return _v2.run()


def main():
    return _v2.main()


if __name__ == "__main__":
    raise SystemExit(main())
