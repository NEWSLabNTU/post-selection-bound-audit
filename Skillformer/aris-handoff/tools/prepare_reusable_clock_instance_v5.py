"""Prepare a short-root job-agnostic clock instance, never policy or SSH.

The pinned v3 preparer still creates unchanged init controls. Optional generic
v1 decision/reply snapshots accompany an explicitly unauthorized template.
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
GATE = HERE / "update_scaleout_clock_gate_v7.py"
GATE_SHA256 = "57d838a058f8da9c1601be32721778433779ae7f7b595acd2e54e856451ebee7"
RUNNER = HERE / "scaleout_clock_runner_v8.py"
RUNNER_SHA256 = "38c2c671e3b41dfab2fed7f470a9422dd46ff1cea993cc72b3346c7ea894c93a"
REQUEST = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "POST_20261103_CLOCK_GENERIC_COEXISTENCE_V1" /
           "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V4_DRAFT.md")
REQUEST_SHA256 = "e122ee072afc9ca4f80b59a70690647756462289678e2baf5fdae945446aefe0"


def _load_exact():
    path = HERE / "prepare_reusable_clock_instance_v3.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PREPARER_V3_SHA256:
        raise RuntimeError("pinned reusable clock preparer v3 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_clock_preparer_v3_pinned_for_v5")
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


def load_gate():
    raw = GATE.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == GATE_SHA256, "new gate SHA differs")
    module = types.ModuleType("_generic_clock_gate_v7_for_preparer_v5")
    module.__file__ = str(GATE)
    sys.modules[module.__name__] = module
    exec(compile(raw, str(GATE), "exec"), module.__dict__)
    return module


def source_bytes(path):
    require(path.is_absolute() and path.is_file() and not path.is_symlink()
            and 0 < path.stat().st_size <= 1 << 20, "coexistence source file absent/non-plain/over cap")
    raw = path.read_bytes()
    require(len(raw) <= 1 << 20, "coexistence source file grew over cap")
    return raw


def prepare(entry_name, decision_path=None, decision_sha=None, reply_path=None, test_base=None):
    gate = load_gate()
    context = None
    require((decision_path is None and decision_sha is None and reply_path is None)
            or all(x is not None for x in (decision_path, decision_sha, reply_path)),
            "decision path/SHA and reply file must be provided together")
    if decision_path is not None:
        dpath = Path(decision_path).resolve()
        dbytes = source_bytes(dpath)
        require(hashlib.sha256(dbytes).hexdigest() == decision_sha, "decision input SHA differs")
        decision = gate._evidence.validate_approval_fields({
            "other_mainline_server_action_running_user_confirmed": True,
            "coexistence_decision_path": str(dpath), "coexistence_decision_sha256": decision_sha,
            "coexistence_other_mainline_job_name": _v3._v2._v1.json.loads(dbytes)["other_mainline_job_name"],
            "coexistence_user_decision_verbatim": _v3._v2._v1.json.loads(dbytes)["user_coexistence_decision_verbatim"],
            "coexistence_other_mainline_reply_sha256": _v3._v2._v1.json.loads(dbytes)["other_mainline_reply_sha256"]})
        rbytes = source_bytes(Path(reply_path).resolve())
        require(hashlib.sha256(rbytes).hexdigest() == decision["other_mainline_reply_sha256"],
                "reply input SHA differs from decision")
        context = (decision, dbytes, rbytes)
    selected = gate.select_records_base(test_base)
    for module in (_v3, _v3._v2, _v3._v2._v1):
        module.RECORDS_BASE = selected
    result = _v3.prepare(entry_name)
    root = Path(result["record_root"])
    fields = gate._evidence.null_fields()
    if context is not None:
        decision, dbytes, rbytes = context
        (root / "COEXISTENCE_DECISION_V1.json").write_bytes(dbytes)
        (root / gate.REPLY_BASENAME).write_bytes(rbytes)
        fields.update(coexistence_decision_path=str(root / "COEXISTENCE_DECISION_V1.json"),
            coexistence_decision_sha256=decision_sha,
            coexistence_other_mainline_job_name=decision["other_mainline_job_name"],
            coexistence_user_decision_verbatim=decision["user_coexistence_decision_verbatim"],
            coexistence_other_mainline_reply_sha256=decision["other_mainline_reply_sha256"])
    approval = {name: None for name in gate.APPROVAL_KEYS}
    approval.update(schema=gate.APPROVAL_SCHEMA, entry_name=entry_name, record_root=str(root),
        attempt_number=1, other_mainline_server_action_running_user_confirmed=context is not None,
        occupancy_hold_user_guaranteed=False, vpn_connected_user_confirmed=False,
        local_awake_user_confirmed=False, review_status="NOT_REVIEWED",
        request_document_sha256=REQUEST_SHA256, runner_sha256=RUNNER_SHA256,
        clock_tool_sha256=_v3._v2._v1.CLOCK_TOOL_SHA256,
        driver_formula_source_sha256=_v3._v2._v1.DRIVER_SHA256, **fields)
    gate.validate_coexistence(approval)
    template = root / "CLOCK_APPROVAL_TEMPLATE_NOT_AUTHORIZED_V1.json"
    template.write_bytes(_v3._v2._v1.canonical(approval))
    result.update(approval_template=str(template), approval_template_sha256=_v3._v2._v1.sha256_file(template),
        coexistence_fields=fields, status="LOCAL_PREP_ONLY_NOT_AUTHORIZED")
    return result


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry")
    parser.add_argument("--coexistence-decision-json", type=Path)
    parser.add_argument("--coexistence-decision-sha256")
    parser.add_argument("--coexistence-reply-file", type=Path)
    parser.add_argument("--test-records-base", type=Path)
    args = parser.parse_args(argv)
    try:
        result = prepare(args.entry, args.coexistence_decision_json, args.coexistence_decision_sha256,
                         args.coexistence_reply_file, args.test_records_base)
    except (Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(_v3._v2._v1.json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
