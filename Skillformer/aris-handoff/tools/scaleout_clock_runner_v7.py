"""Short-root T8-file-bound reusable clock runner paired with gate v6.

Runner v6 remains byte-pinned and unchanged.  This adapter changes the records
base, request/gate bindings and pre-SSH coexistence recheck to the user-bound
T8 job/user-file/reply-file SHA tuple.  The remote ``date`` action, transport,
timeout, read/write boundary, one-shot behavior and no-retry rule remain those
of v6.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V6_SHA256 = "d1169459b03982564e94b794f98558351afe3c2f4fd5dd4452e10941ef48d817"
EVIDENCE_V2_SHA256 = "e1b6eb6358cef6c454729be5ad428a4aefb761a000aac4df870ba8ed48e0d215"
RECORDS_BASE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "CLOCK_GENERIC_V1")
REQUEST = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "POST_20261102_T8_COEXISTENCE" /
           "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_T8_V2_DRAFT.md")
GATE = HERE / "update_scaleout_clock_gate_v6.py"
T8_PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
              "local_engineering_batch3" / "POST_20261102_T8_COEXISTENCE")
USER_DECISION = T8_PACKAGE / "USER_T8_COEXISTENCE_DECISION.md"
USER_DECISION_SHA256 = "cc26f2b66d0a7343d34a85b10e7d63d5b9ff1f0a4886b90b22477850848c4269"
OTHER_MAINLINE_REPLY = T8_PACKAGE / "REPLY_SKILLFORMER_DURING_T8.md"
OTHER_MAINLINE_REPLY_SHA256 = "4dc50e13b6bb3fca2ec121140a76d041a921e1fa1525dc8a7b56efda4321697f"
EXPECTED_JOB_NAME = "T8"


def _load_exact(path, wanted_sha, name):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != wanted_sha:
        raise RuntimeError("pinned dependency SHA-256 mismatch: " + path.name)
    module = types.ModuleType(name)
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


_v6 = _load_exact(HERE / "scaleout_clock_runner_v6.py",
                  RUNNER_V6_SHA256,
                  "_skillformer_clock_runner_v6_pinned_for_v7")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v2.py",
                        EVIDENCE_V2_SHA256,
                        "_skillformer_t8_coexistence_for_clock_runner_v7")
_base = _v6._base


def validate_mainline_facts(approval):
    try:
        _evidence.validate_approval_fields(
            approval,
            expected_job_name=EXPECTED_JOB_NAME,
            user_decision_path=USER_DECISION,
            expected_user_decision_sha256=USER_DECISION_SHA256,
            other_mainline_reply_path=OTHER_MAINLINE_REPLY,
            expected_other_mainline_reply_sha256=OTHER_MAINLINE_REPLY_SHA256)
    except _evidence.CoexistenceEvidenceError as exc:
        raise _base.Refused(str(exc)) from exc


_base.RECORDS_BASE = RECORDS_BASE
_base.REQUEST = REQUEST
_base.GATE = GATE
_base.validate_mainline_facts = validate_mainline_facts
_base.__file__ = __file__
_base._v2.__file__ = __file__


def __getattr__(name):
    return getattr(_v6, name)


def configure(entry_name, record_root):
    return _v6.configure(entry_name, record_root)


def run():
    return _v6.run()


def main():
    return _v6.main()


if __name__ == "__main__":
    raise SystemExit(main())
