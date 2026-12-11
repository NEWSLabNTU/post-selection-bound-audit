"""Prepare a generic-coexistence reusable-clock instance locally.

Version 2 remains byte-pinned.  This adapter changes only the reviewed future
request, gate, runner and records-root bindings.  It never edits policy and it
never starts a process or opens a network connection.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREPARER_V2_SHA256 = "7bf365a4ba7ae5f49fd66774ac19c4436bb07e6ff07022963bbda8e9b6ecce6d"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1")
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS_GENERIC_V1"
GATE = HERE / "update_scaleout_clock_gate_v5.py"
GATE_SHA256 = "21cf4cfd08024ef903d71360a65b8589d8983beda264a5e805cafdb8a0c25b2c"
RUNNER = HERE / "scaleout_clock_runner_v6.py"
RUNNER_SHA256 = "d1169459b03982564e94b794f98558351afe3c2f4fd5dd4452e10941ef48d817"
REQUEST = PACKAGE / "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V3_DRAFT.md"
REQUEST_SHA256 = "93bd4394088809adc5c1cfe75168723726ca6a81e55feb71044f3ad179bcd856"


def _load_exact():
    path = HERE / "prepare_reusable_clock_instance_v2.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PREPARER_V2_SHA256:
        raise RuntimeError("pinned reusable clock preparer v2 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_clock_preparer_v2_pinned_for_v3")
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
for _module in (_v2, _v2._v1):
    _module.RECORDS_BASE = RECORDS_BASE
    _module.GATE = GATE
    _module.GATE_SHA256 = GATE_SHA256
    _module.RUNNER = RUNNER
    _module.RUNNER_SHA256 = RUNNER_SHA256
    _module.REQUEST = REQUEST
    _module.REQUEST_SHA256 = REQUEST_SHA256
Refused = _v2.Refused
require = _v2.require


def prepare(entry_name):
    return _v2.prepare(entry_name)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1,
                "usage: prepare_reusable_clock_instance_v3.py ENTRY")
        result = prepare(argv[0])
    except (Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(_v2._v1.json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
