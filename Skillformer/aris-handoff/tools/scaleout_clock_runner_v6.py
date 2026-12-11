"""Reusable clock runner paired with generic-coexistence clock gate v5.

Runner v5 remains byte-pinned.  Entry/root bounds, clock tool, formula source,
transport and timeout behavior are unchanged.  This adapter uses the new
generic request/records root, points the runner at gate v5, and rechecks the
same SHA-bound generic coexistence evidence stored by that gate.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V5_SHA256 = "4d56c5ae4fe00160d9184f4ae8df96957c9489f287ca8fdbcc1fced8ebedb1ab"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
GATE = HERE / "update_scaleout_clock_gate_v5.py"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1")
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS_GENERIC_V1"
REQUEST = PACKAGE / "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V3_DRAFT.md"


def _load_exact(path, wanted_sha, name):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != wanted_sha:
        raise RuntimeError("pinned %s SHA-256 mismatch" % name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


_v5 = _load_exact(HERE / "scaleout_clock_runner_v5.py",
                  RUNNER_V5_SHA256,
                  "_skillformer_clock_runner_v5_pinned_for_v6")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256,
                        "_skillformer_generic_coexistence_for_clock_runner_v6")
_base = _v5._v4
Refused = _base.Refused
require = _base.require


def validate_mainline_facts(approval):
    try:
        _evidence.validate_approval_fields(approval)
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc


_base.GATE = GATE
_base.RECORDS_BASE = RECORDS_BASE
_base.REQUEST = REQUEST
_base.validate_mainline_facts = validate_mainline_facts
_base.__file__ = __file__
_base._v2.__file__ = __file__


def __getattr__(name):
    return getattr(_v5, name)


def configure(entry_name, record_root):
    return _v5.configure(entry_name, record_root)


def run():
    return _v5.run()


def main():
    return _v5.main()


if __name__ == "__main__":
    raise SystemExit(main())

