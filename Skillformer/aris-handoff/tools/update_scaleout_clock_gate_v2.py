"""T7-coexistence-aware keyed gate for one fixed clock measurement.

The reviewed v1 state machine remains byte-pinned and unchanged.  This version
uses a new, still-uninitialized policy entry and approval schema.  It permits
the legacy no-other-mainline-action path, or an already-running T7 only when
the approval carries the exact user coexistence decision and the fixed reply
SHA-256.  It never connects to a server.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V1 = HERE / "update_scaleout_clock_gate_v1.py"
GATE_V1_SHA256 = "a4aee7bf8f152988da46a635164678c14ce3438b20e84ae09d2d2a177d7bc902"

ENTRY = "scaleout_clock_remeasure_v2_t7_coexistence_20261101"
ENTRY_SCHEMA = "skillformer_scaleout_clock_remeasure_action_v2_t7_coexistence"
INIT_SCHEMA = "skillformer_scaleout_clock_remeasure_init_v2_t7_coexistence"
APPROVAL_SCHEMA = "skillformer_scaleout_clock_remeasure_user_approval_v2_t7_coexistence"
AUDIT_SCHEMA = "skillformer_scaleout_clock_gate_audit_v2_t7_coexistence"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_REVIEW_164_T7_COEXISTENCE_GATES_LOCAL_PREP_20261101")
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
    raw = GATE_V1.read_bytes()
    if _digest(raw) != GATE_V1_SHA256:
        raise RuntimeError("pinned clock gate v1 SHA-256 differs")
    module = types.ModuleType("_skillformer_clock_gate_v1_pinned_for_v2")
    module.__file__ = str(GATE_V1)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(GATE_V1), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


_v1 = _load_exact()
Refused = _v1.Refused
require = _v1.require
valid_sha = _v1.valid_sha
sha256_file = _v1.sha256_file
read_json = _v1.read_json

APPROVAL_KEYS = frozenset(set(_v1.APPROVAL_KEYS) | {
    "t7_coexistence_user_verbatim",
    "t7_coexistence_reply_sha256",
})


def validate_mainline_facts(value):
    running = value["other_mainline_server_action_running_user_confirmed"]
    require(type(running) is bool,
            "other-mainline running confirmation is not boolean")
    if running is False:
        require(value["t7_coexistence_user_verbatim"] is None
                and value["t7_coexistence_reply_sha256"] is None,
                "T7 coexistence evidence must be null when no other-mainline action is running")
        return
    require(value["t7_coexistence_user_verbatim"] == T7_COEXISTENCE_USER_VERBATIM,
            "exact user T7 coexistence decision differs")
    require(value["t7_coexistence_reply_sha256"] == T7_COEXISTENCE_REPLY_SHA256,
            "T7 coexistence reply SHA-256 differs")


def read_approval(path):
    value, raw = read_json(path, "clock approval")
    require(set(value) == set(APPROVAL_KEYS)
            and value["schema"] == APPROVAL_SCHEMA,
            "clock approval fields differ")
    require(value["attempt_number"] == 1
            and isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip()
            and isinstance(value["occupancy_window_id"], str)
            and _v1.WINDOW_ID.fullmatch(value["occupancy_window_id"]) is not None
            and value["occupancy_hold_user_guaranteed"] is True
            and value["occupancy_released_user_confirmed"] is False
            and type(value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]) is int
            and value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and value["vpn_connected_user_confirmed"] is True
            and value["local_awake_user_confirmed"] is True,
            "clock approval/active-hold facts differ")
    validate_mainline_facts(value)
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "clock_tool_sha256",
        "driver_formula_source_sha256", "review_response_sha256"))
        and value["review_status"] == "PASS",
        "clock approval bindings/review differ")
    return value, raw


def configure_base():
    _v1.base.POLICY_ENTRY = ENTRY
    _v1.base.RECORD_ROOT = RECORD_ROOT
    _v1.base.AUTHORIZATION_SWITCHES = _v1.AUTH
    _v1.base.true_switches = _v1.true_switches
    _v1.base.AUDIT_SCHEMA = AUDIT_SCHEMA
    _v1.base.__file__ = __file__


# Redirect the pinned v1 state machine to this version's identity and parser.
_v1.ENTRY = ENTRY
_v1.ENTRY_SCHEMA = ENTRY_SCHEMA
_v1.INIT_SCHEMA = INIT_SCHEMA
_v1.APPROVAL_SCHEMA = APPROVAL_SCHEMA
_v1.APPROVAL_KEYS = APPROVAL_KEYS
_v1.PACKAGE = PACKAGE
_v1.RECORD_ROOT = RECORD_ROOT
_v1.RECORD = RECORD
_v1.read_approval = read_approval
_v1.configure_base = configure_base
_v1.__file__ = __file__


def __getattr__(name):
    return getattr(_v1, name)


def run(argv=None):
    return _v1.run(argv)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
