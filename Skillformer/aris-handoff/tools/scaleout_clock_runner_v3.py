"""T7-coexistence-aware adapter for the fixed server-clock runner v2.

The clock measurement, SSH command, timeout, seven-field record and formula
implementation are the byte-pinned v2 code.  This version binds a new request,
gate, evidence root and policy entry, and accepts an already-running T7 only
with the exact reviewed coexistence evidence.  No retry is added.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V2 = HERE / "scaleout_clock_runner_v2.py"
RUNNER_V2_SHA256 = "7f6c1fbeb373bc91de52844f81e6c707495ead5dae55bd6005d6253664bea932"

ENTRY = "scaleout_clock_remeasure_v2_t7_coexistence_20261101"
ENTRY_SCHEMA = "skillformer_scaleout_clock_remeasure_action_v2_t7_coexistence"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_REVIEW_164_T7_COEXISTENCE_GATES_LOCAL_PREP_20261101")
REQUEST = PACKAGE / "SERVER_CLOCK_REMEASURE_REQUEST_V4.md"
GATE = HERE / "update_scaleout_clock_gate_v2.py"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "CLOCK_MEASURE_ATTEMPT1"

T7_COEXISTENCE_USER_VERBATIM = (
    "我决定接受 SkillFormer 的 CPU 提取和时钟测量与另一主线 T7 重叠，并接受这些代价："
    "T7 运行期的吞吐读数会被污染，内存争用无法排除。"
)
T7_COEXISTENCE_REPLY_SHA256 = (
    "a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c"
)


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _load_exact():
    raw = RUNNER_V2.read_bytes()
    if _digest(raw) != RUNNER_V2_SHA256:
        raise RuntimeError("pinned clock runner v2 SHA-256 differs")
    module = types.ModuleType("_skillformer_clock_runner_v2_pinned_for_v3")
    module.__file__ = str(RUNNER_V2)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(RUNNER_V2), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


_v2 = _load_exact()
Refused = _v2.Refused
require = _v2.require


def validate_mainline_facts(approval):
    running = approval.get("other_mainline_server_action_running_user_confirmed")
    require(type(running) is bool,
            "other-mainline running confirmation is not boolean")
    if running is False:
        require(approval.get("t7_coexistence_user_verbatim") is None
                and approval.get("t7_coexistence_reply_sha256") is None,
                "T7 coexistence evidence must be null when no other-mainline action is running")
        return
    require(approval.get("t7_coexistence_user_verbatim")
            == T7_COEXISTENCE_USER_VERBATIM,
            "exact user T7 coexistence decision differs")
    require(approval.get("t7_coexistence_reply_sha256")
            == T7_COEXISTENCE_REPLY_SHA256,
            "T7 coexistence reply SHA-256 differs")


def validate_policy():
    raw = _v2.POLICY.read_bytes()
    entry = json.loads(raw.decode("utf-8")).get(ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == ENTRY_SCHEMA,
            "clock policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == _v2.ALLOWED_TRUE
            and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "clock-measure",
            "clock policy gate is not exactly open")
    require(entry.get("attempts_started") == 1
            and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "clock attempt state differs")
    require(entry.get("approved_gate_sha256") == _v2.sha256_file(GATE)
            and entry.get("approved_runner_sha256") == _v2.sha256_file(__file__)
            and entry.get("approved_clock_tool_sha256") == _v2.CLOCK_TOOL_SHA256
            and entry.get("approved_driver_formula_source_sha256")
                == _v2.DRIVER_FORMULA_SOURCE_SHA256
            and entry.get("approved_request_document_sha256")
                == _v2.sha256_file(REQUEST),
            "clock approved bytes differ")
    approval = entry.get("active_approval")
    require(isinstance(approval, dict)
            and isinstance(approval.get("user_approval_verbatim"), str)
            and approval["user_approval_verbatim"].strip()
            and isinstance(approval.get("occupancy_window_id"), str)
            and approval["occupancy_window_id"].strip()
            and approval.get("occupancy_hold_user_guaranteed") is True
            and approval.get("occupancy_released_user_confirmed") is False
            and type(approval.get(
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")) is int
            and approval[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and approval.get("vpn_connected_user_confirmed") is True
            and approval.get("local_awake_user_confirmed") is True
            and approval.get("review_status") == "PASS",
            "clock approval/active-hold facts differ")
    validate_mainline_facts(approval)
    require(not os.path.lexists(RECORD), "clock attempt record already exists")
    return entry, _v2.digest(raw)


# Redirect the reviewed implementation to this version's fixed identity.
_v2.ENTRY = ENTRY
_v2.ENTRY_SCHEMA = ENTRY_SCHEMA
_v2.PACKAGE = PACKAGE
_v2.REQUEST = REQUEST
_v2.GATE = GATE
_v2.RECORD_ROOT = RECORD_ROOT
_v2.RECORD = RECORD
_v2.validate_policy = validate_policy
_v2.__file__ = __file__


def __getattr__(name):
    return getattr(_v2, name)


def run():
    return _v2.run()


def main():
    try:
        require(sys.argv[1:] == ["clock-measure"],
                "usage: scaleout_clock_runner_v3.py clock-measure")
        summary = run()
    except (Refused, OSError, ValueError, KeyError, TypeError, ImportError,
            AttributeError, UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": summary["status"]}, sort_keys=True))
    return 0 if summary["status"] == "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
