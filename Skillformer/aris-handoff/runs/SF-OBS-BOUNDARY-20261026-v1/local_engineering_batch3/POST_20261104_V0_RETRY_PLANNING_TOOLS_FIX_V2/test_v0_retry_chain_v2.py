"""Local retry-chain tests; only the final worker SSH Popen is substituted.

The source V0 ledger is copied into this package's evidence root.  The real
retry preparer v2, validator v2, gate v11, runner v7 and driver v16 then run on
that copy.  The authoritative policy and ledger are read-only throughout.
"""
from __future__ import annotations

import hashlib
import io
import json
import platform
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock


ROOT = Path(r"D:\Codex\Skillformer")
HANDOFF = ROOT / "aris-handoff"
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v16 as driver
import prepare_v0_retry_batch_v2 as preparer
import scaleout_batch_runner_v7 as runner
import update_execution_policy_gate_v11 as gate
import validate_v0_retry_bundle_v2 as validator


PKG = Path(__file__).resolve().parent
EVIDENCE = PKG / "test-evidence" / "V2_CHAIN_ATTEMPT7"
SHORT_BATCH_ROOT = HANDOFF / "rtv2_v7"
REAL_BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
SOURCES = REAL_BATCHES / "batch_sources_v5.json"
REAL_LEDGER_DIR = REAL_BATCHES / "ledgers" / "V0"
PARENT = "2021.07.22.17.54.22_veh-17"
BATCH_ID = "vr04"
ENTRY = "scaleout_batch_" + BATCH_ID
RUNNER_SHA = "d505de405fc16f45222d9913ce4f8169848ac03a0713a303c5cacb45db9e7c58"
DRIVER_SHA = "4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b"
GATE_SHA = "d22f1c5f1c665e8a4ce67590b804ee36146fa869779eeb1853cad246421f750f"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


class FixedDateTime(datetime):
    @classmethod
    def now(cls, tz=None):
        value = cls(2026, 11, 4, 3, 0, 0, tzinfo=timezone.utc)
        return value if tz is None else value.astimezone(tz)


class Monotonic:
    def __init__(self):
        self.value = 0.0

    def __call__(self):
        self.value += 61.0
        return self.value


class FakeSSH:
    calls = []
    ready_sha = None

    def __init__(self, argv, stdin=None, stdout=None, stderr=None, shell=None,
                 bufsize=None):
        if shell is not False:
            raise AssertionError("SSH boundary did not use shell=False")
        self.argv = list(argv)
        self.stdin = io.BytesIO()
        self.stdout = io.BytesIO(
            b"SKILLFORMER_READY "
            + self.ready_sha.encode("ascii") + b"\n")
        self.returncode = 1
        type(self).calls.append(self.argv)

    def poll(self):
        return self.returncode

    def wait(self, timeout=None):
        return self.returncode

    def kill(self):
        self.returncode = -9


def set_control_pass(entry, request_sha):
    action = entry["actions"]["control-upload"]
    action.update({
        "attempts_started": 1,
        "status": "RESULT_PASS_RECORDED",
        "result_status": "PASS",
        "request_document_sha256": request_sha,
        "active_approval": None,
        "attempt_history": [{
            "attempt_number": 1,
            "approval_sha256": "2" * 64,
            "execution_started": True,
            "record_directory": str(EVIDENCE / "CONTROL_UPLOAD_ATTEMPT1"),
        }],
        "not_run_history": [],
        "result_history": [{
            "attempt_number": 1,
            "result_status": "PASS",
            "summary_status": "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
            "summary_sha256": "3" * 64,
            "acceptance_report_sha256": "4" * 64,
            "review_response_sha256": "5" * 64,
            "recorded_at_utc": "2026-11-04T10:45:00+08:00",
        }],
    })


def gate_call(args):
    code = gate.run(args)
    if code != 0:
        raise AssertionError("gate returned %s" % code)


def main():
    if EVIDENCE.exists() or SHORT_BATCH_ROOT.exists():
        raise RuntimeError("test evidence target already exists")
    EVIDENCE.mkdir(parents=True)
    batches = SHORT_BATCH_ROOT
    ledger_copy = batches / "ledgers" / "V0"
    ledger_copy.parent.mkdir(parents=True)
    shutil.copytree(REAL_LEDGER_DIR, ledger_copy)

    spec = {
        "schema": "skillformer_scaleout_batch_request_spec_v1",
        "batch_id": BATCH_ID,
        "role": "V0",
        "parents": [PARENT],
        "clock_offset_measurement": {
            "path": str(REAL_BATCHES / ".." / "CLOCK_GENERIC_V1" /
                        "scaleout_clock_remeasure_wk1103b" /
                        "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json"),
            "sha256": "31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056",
        },
        "true_start_deadline_utc": "2026-11-04T12:00:00+08:00",
        "true_next_mainline_action_utc": "2026-11-04T14:00:00+08:00",
        "mainline_time_clock_basis": "local",
        "policy_expires_at": "2026-11-04T12:45:00+08:00",
    }
    # Resolve the fixed clock path without changing its pinned bytes.
    spec["clock_offset_measurement"]["path"] = str(
        HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "CLOCK_GENERIC_V1" /
        "scaleout_clock_remeasure_wk1103b" / "CLOCK_MEASURE_ATTEMPT1" /
        "clock_measurement.json")
    auth = {
        "schema": "skillformer_v0_preserved_failure_retry_authorization_v1",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "role": "V0",
        "parent_log": PARENT,
        "decision": "AUTHORIZE_ONE_RETRY",
        "user_decision_verbatim": "local synthetic authorization for reviewed retry tooling",
        "approved_at_utc": "2026-11-04T10:30:00+08:00",
    }
    spec_path = EVIDENCE / "batch_spec.json"
    auth_path = EVIDENCE / "retry_authorization.json"
    spec_path.write_bytes(canonical(spec))
    auth_path.write_bytes(canonical(auth))
    sources = json.loads(SOURCES.read_bytes())
    result = preparer.prepare_retry(sources, spec, auth, root=batches)
    plan_path = Path(result["plan"]["path"])
    plan_sha = result["plan"]["sha256"]
    retry_sha = result["approved_retry_approval_sha256"]
    if retry_sha != sha(result["retry_approval"]["path"]):
        raise AssertionError("preparer retry pin differs")

    plan_value = json.loads(plan_path.read_bytes())
    FakeSSH.ready_sha = plan_value["remote_worker"]["sha256"]
    built_batch_spec = {
        "schema": "skillformer_scaleout_batch_spec_v1",
        "batch_id": BATCH_ID,
        "role": "V0",
        "parents": [PARENT],
        "role_ledger": plan_value["role_ledger"],
        "clock_offset_measurement": plan_value["clock_offset_measurement"],
        "true_start_deadline_utc": plan_value["true_start_deadline_utc"],
        "true_next_mainline_action_utc": plan_value["true_next_mainline_action_utc"],
        "mainline_time_clock_basis": plan_value["mainline_time_clock_basis"],
        "server_clock_offset_seconds": plan_value["server_clock_offset_seconds"],
        "policy_expires_at": spec["policy_expires_at"],
        "created_at_utc": auth["approved_at_utc"],
    }
    built_batch_spec_path = EVIDENCE / "canonical_batch_spec.json"
    built_batch_spec_path.write_bytes(canonical(built_batch_spec))
    validation_spec = {
        "schema": "skillformer_scaleout_bundle_validation_spec_v2",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "batch_sources": {"path": str(SOURCES), "sha256": sha(SOURCES)},
        "batch_spec": {"path": str(built_batch_spec_path),
                       "sha256": sha(built_batch_spec_path)},
        "bundle_root": str(plan_path.parent),
        "plan": result["plan"],
        "upload_list": {"path": str(plan_path.parent / "upload_list.json"),
                        "sha256": sha(plan_path.parent / "upload_list.json")},
        "control_upload_script": {
            "path": str(batches / BATCH_ID / "control_upload.sh"),
            "sha256": result["control_upload_script_sha256"],
        },
        "control_upload_manifest": {
            "path": str(batches / BATCH_ID / "control_upload_manifest.json"),
            "sha256": result["control_upload_manifest_sha256"],
        },
        "record_root": str(batches / BATCH_ID / "BATCH_EXTRACT_ATTEMPT1"),
        "created_at_utc": auth["approved_at_utc"],
        "max_local_evidence_path_length": 240,
    }
    validation_spec_path = EVIDENCE / "validation_spec.json"
    validation_spec_path.write_bytes(canonical(validation_spec))
    validation_output = EVIDENCE / "validation_result.json"
    validated = validator.validate(str(validation_spec_path), sha(validation_spec_path),
                                   retry_sha, str(validation_output))
    if validated["worker_checks"][0]["ledger_state"] != "FAILED_PRESERVED":
        raise AssertionError("real pre-run state was not reported")
    wrong_output = EVIDENCE / "wrong_pin_result.json"
    try:
        validator.validate(str(validation_spec_path), sha(validation_spec_path),
                           "0" * 64, str(wrong_output))
    except Exception:
        pass
    else:
        raise AssertionError("wrong external retry pin was accepted")
    if wrong_output.exists():
        raise AssertionError("wrong-pin refusal wrote a result")

    request = EVIDENCE / "request.md"
    request.write_text("local-only retry boundary request\n", encoding="utf-8")
    init = {
        "schema": "skillformer_scaleout_batch_init_v1",
        "batch_id": BATCH_ID,
        "approved_gate_sha256": GATE_SHA,
        "approved_runner_sha256": RUNNER_SHA,
        "approved_plan_sha256": plan_sha,
        "approved_driver_sha256": DRIVER_SHA,
        "approved_ledger_v2_sha256": sha(ledger_v2.__file__),
        "approved_role": "V0",
        "approved_upload_manifest_sha256": result["control_upload_manifest_sha256"],
        "approved_retry_approval_sha256": retry_sha,
        "request_document_sha256": sha(request),
    }
    init_path = EVIDENCE / "init.json"
    init_path.write_bytes(canonical(init))
    policy = EVIDENCE / "policy.json"
    policy.write_bytes(REAL_POLICY.read_bytes())

    gate._base.BATCHES_ROOT = batches
    base_runner = runner._v5._v4._v3._v1
    base_runner.BATCHES_ROOT = batches
    base_runner.POLICY = policy
    init_audit = EVIDENCE / "init_audit.json"
    gate_call(["--mode", "init", "--policy", str(policy), "--audit", str(init_audit),
               "--expected-before-sha256", sha(policy), "--init-json", str(init_path),
               "--entry", ENTRY])
    policy_value = json.loads(policy.read_bytes())
    set_control_pass(policy_value[ENTRY], init["request_document_sha256"])
    policy.write_bytes((json.dumps(policy_value, ensure_ascii=False, indent=2) + "\n").encode())

    approval = {
        "schema": "skillformer_scaleout_batch_user_approval_v3_generic_coexistence",
        "batch_id": BATCH_ID,
        "action": "batch-extract",
        "attempt_number": 1,
        "user_approval_verbatim": "local-only boundary test approval",
        "other_mainline_hold_until_release_verbatim": "local-only test hold",
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 60,
        "request_document_sha256": sha(request),
        "runner_sha256": RUNNER_SHA,
        "plan_sha256": plan_sha,
        "review_response_sha256": "6" * 64,
        "review_status": "PASS",
        "coexistence_decision_path": None,
        "coexistence_decision_sha256": None,
        "coexistence_other_mainline_job_name": None,
        "coexistence_user_decision_verbatim": None,
        "coexistence_other_mainline_reply_sha256": None,
    }
    approval_path = EVIDENCE / "approval.json"
    approval_path.write_bytes(canonical(approval))
    open_audit = EVIDENCE / "open_audit.json"
    gate_call(["--mode", "open", "--policy", str(policy), "--audit", str(open_audit),
               "--expected-before-sha256", sha(policy), "--approval-json", str(approval_path),
               "--entry", ENTRY])

    # A mismatched policy pin must stop before any worker SSH launch.
    opened = json.loads(policy.read_bytes())
    opened[ENTRY]["approved_retry_approval_sha256"] = "7" * 64
    policy.write_bytes((json.dumps(opened, ensure_ascii=False, indent=2) + "\n").encode())
    platform.system()  # cache the Windows probe before Popen is replaced
    loaded_driver = runner.load_driver()
    runner.load_driver = lambda: loaded_driver
    loaded_driver._core.datetime = FixedDateTime
    loaded_driver._core.time.monotonic = Monotonic()
    FakeSSH.calls = []
    with mock.patch.object(loaded_driver._core.subprocess, "Popen", FakeSSH):
        bad_code = runner.main([BATCH_ID, "batch-extract"])
    if bad_code == 0 or FakeSSH.calls:
        raise AssertionError("wrong policy retry pin reached SSH")

    opened = json.loads(policy.read_bytes())
    opened[ENTRY]["approved_retry_approval_sha256"] = retry_sha
    policy.write_bytes((json.dumps(opened, ensure_ascii=False, indent=2) + "\n").encode())
    loaded_driver._core.time.monotonic = Monotonic()
    FakeSSH.calls = []
    with mock.patch.object(loaded_driver._core.subprocess, "Popen", FakeSSH):
        good_code = runner.main([BATCH_ID, "batch-extract"])
    if good_code == 0 or len(FakeSSH.calls) != 1:
        raise AssertionError("correct policy pin did not reach exactly one SSH Popen")

    summary = {
        "schema": "skillformer_v0_retry_chain_test_v2",
        "status": "PASS",
        "real_policy_modified": False,
        "server_connected": False,
        "only_substitution": "final worker SSH subprocess.Popen",
        "retry_parent": PARENT,
        "real_pre_run_ledger_state": "FAILED_PRESERVED",
        "validation_shadow_state": "NOT_STARTED",
        "retry_approval_sha256": retry_sha,
        "wrong_validator_pin_refused_without_output": True,
        "wrong_policy_pin_refused_before_popen": True,
        "correct_policy_pin_reached_ssh_popen": True,
        "ssh_popen_calls": 1,
        "runner_v5_pin_correct": runner.RUNNER_V5_SHA256,
        "runner_exit_after_fake_worker_failure": good_code,
    }
    output = EVIDENCE / "TEST_RESULT_V2.json"
    output.write_bytes(canonical(summary))
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
