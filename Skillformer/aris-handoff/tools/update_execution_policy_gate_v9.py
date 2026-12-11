"""T7-coexistence-aware keyed gate for one scale-out extraction batch.

Version 8 remains unchanged.  This adapter preserves every v8 state-machine,
authorization, retry, result and byte-preservation rule.  It changes only the
approval schema: the old no-other-mainline-action path remains available, and
an already-running T7 may coexist only when the approval carries the exact
user coexistence decision and the fixed SHA-256 of the other mainline reply.

This program only edits the policy path supplied by the caller.  It never
connects to a server.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V8 = HERE / "update_execution_policy_gate_v8.py"
GATE_V8_SHA256 = "febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6"

T7_COEXISTENCE_USER_VERBATIM = (
    "我决定接受 SkillFormer 的 CPU 提取和时钟测量与另一主线 T7 重叠，并接受这些代价："
    "T7 运行期的吞吐读数会被污染，内存争用无法排除。"
)
T7_COEXISTENCE_REPLY_SHA256 = (
    "a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c"
)
APPROVAL_SCHEMA = "skillformer_scaleout_batch_user_approval_v2_t7_coexistence"


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _load_exact():
    raw = GATE_V8.read_bytes()
    if _digest(raw) != GATE_V8_SHA256:
        raise RuntimeError("pinned batch gate v8 SHA-256 differs")
    module = types.ModuleType("_skillformer_batch_gate_v8_pinned_for_v9")
    module.__file__ = str(GATE_V8)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(GATE_V8), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


_v8 = _load_exact()
Refused = _v8.Refused
require = _v8.require
valid_sha = _v8.valid_sha

APPROVAL_KEYS = frozenset(set(_v8.APPROVAL_KEYS) | {
    "t7_coexistence_user_verbatim",
    "t7_coexistence_reply_sha256",
})


def validate_mainline_facts(value):
    """Validate exactly one of the no-overlap and reviewed-T7 paths."""
    running = value["other_mainline_server_action_running_user_confirmed"]
    require(type(running) is bool, "other-mainline running confirmation is not boolean")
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
    value, raw = _v8.read_json(path, "approval record")
    require(set(value) == set(APPROVAL_KEYS),
            "approval record keys differ; switch names are forbidden")
    require(value["schema"] == APPROVAL_SCHEMA, "approval schema differs")
    require(value["action"] in _v8.ACTION_ORDER, "approval action is unknown")
    require(type(value["attempt_number"]) is int and value["attempt_number"] > 0,
            "attempt number differs")
    require(isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip(),
            "user approval verbatim is empty")
    require(isinstance(value["other_mainline_hold_until_release_verbatim"], str)
            and value["other_mainline_hold_until_release_verbatim"].strip(),
            "the other mainline's hold confirmation is empty")
    validate_mainline_facts(value)
    minutes = value[
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]
    require(type(minutes) is int
            and minutes >= _v8.QUIET_WINDOW_MINUTES[value["action"]],
            "other-mainline quiet-window confirmation is too short")
    require(valid_sha(value["request_document_sha256"])
            and valid_sha(value["runner_sha256"])
            and valid_sha(value["plan_sha256"])
            and valid_sha(value["review_response_sha256"])
            and value["review_status"] == "PASS",
            "approval bindings/review PASS differ")
    return value, raw


# Functions defined in v8 resolve these names in the pinned module.  Point only
# the approval parser and version identity at this adapter; every other rule is
# the reviewed v8 implementation.
_v8.APPROVAL_SCHEMA = APPROVAL_SCHEMA
_v8.APPROVAL_KEYS = APPROVAL_KEYS
_v8.read_approval = read_approval
_v8.AUDIT_SCHEMA = "skillformer_policy_batch_gate_audit_v2_t7_coexistence"
_v8.__file__ = __file__


def __getattr__(name):
    return getattr(_v8, name)


def run(argv=None):
    return _v8.run(argv)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
