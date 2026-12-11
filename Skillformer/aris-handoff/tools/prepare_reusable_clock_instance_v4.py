"""Prepare a short-root T8-bound reusable-clock instance locally.

Preparer v3 remains byte-pinned and unchanged.  This adapter binds the short
``CLOCK_GENERIC_V1`` records root, clock gate v6, runner v7 and the T8 request
v2 draft.  It never edits policy, starts a process or opens a network
connection.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREPARER_V3_SHA256 = "0aba145d50091d9bed5515595f26b82e33421aa6b1fb8f33070d7d637caa4345"
RECORDS_BASE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "CLOCK_GENERIC_V1")
GATE = HERE / "update_scaleout_clock_gate_v6.py"
GATE_SHA256 = "4ce42d5132412ef33199a8abf58b622ca69b06d1f62d7ad97a5e4803cd0828eb"
RUNNER = HERE / "scaleout_clock_runner_v7.py"
RUNNER_SHA256 = "6040f3c119a2f187b6b41ab50823053892c21ec0bf9978106a9e5427a1d6202b"
REQUEST = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "POST_20261102_T8_COEXISTENCE" /
           "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_T8_V2_DRAFT.md")
REQUEST_SHA256 = "d61a3dfcc4de67790d8a939f7fe2d603291a089e064060cadf5807e6eea4e245"


def _load_exact():
    path = HERE / "prepare_reusable_clock_instance_v3.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PREPARER_V3_SHA256:
        raise RuntimeError("pinned reusable clock preparer v3 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_clock_preparer_v3_pinned_for_v4")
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
for _module in (_v3, _v3._v2, _v3._v2._v1):
    _module.RECORDS_BASE = RECORDS_BASE
    _module.GATE = GATE
    _module.GATE_SHA256 = GATE_SHA256
    _module.RUNNER = RUNNER
    _module.RUNNER_SHA256 = RUNNER_SHA256
    _module.REQUEST = REQUEST
    _module.REQUEST_SHA256 = REQUEST_SHA256
Refused = _v3.Refused
require = _v3.require


def prepare(entry_name):
    return _v3.prepare(entry_name)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1,
                "usage: prepare_reusable_clock_instance_v4.py ENTRY")
        result = prepare(argv[0])
    except (Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(_v3._v2._v1.json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
