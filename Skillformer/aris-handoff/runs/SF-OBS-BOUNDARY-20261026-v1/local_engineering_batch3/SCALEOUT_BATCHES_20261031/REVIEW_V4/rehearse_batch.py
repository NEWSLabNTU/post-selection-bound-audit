"""One-off, local only: the real sources file, real builder, gate v8 on a policy copy and the driver's own plan check.

Writes a sample batch under its own folder, with its own ledgers, so no real batch or real ledger exists afterwards.
Connects to nothing; no DB, map or array is opened.
"""
import hashlib
import json
import shutil
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

H = Path(r"D:\Codex\Skillformer\aris-handoff")
sys.path.insert(0, str(H / "tools"))
import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v11 as driver
import formal_scaleout_remote_worker_v11 as worker
import prepare_scaleout_batch_v1 as prepare
import scaleout_batch_runner_v1 as runner
import update_execution_policy_gate_v8 as gate

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ROOT = gate.BATCHES_ROOT
SAMPLE = ROOT / "REHEARSAL_SAMPLE"
SAMPLE.mkdir()
L = H / "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031"
clock = L / "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1/clock_measurement.json"
sources = json.loads((ROOT / "batch_sources_v1.json").read_bytes())
now = datetime.now(timezone.utc)
spec = {"schema": "skillformer_scaleout_batch_request_spec_v1", "batch_id": "sample_calib01", "role": "D0",
        "parents": ["2021.08.25.18.10.09_veh-28"], "clock_offset_measurement": {"path": str(clock), "sha256": sha(clock)},
        "true_start_deadline_utc": (now + timedelta(hours=2)).isoformat(), "true_next_mainline_action_utc": (now + timedelta(hours=3)).isoformat(),
        "mainline_time_clock_basis": "local", "policy_expires_at": (now + timedelta(hours=6)).astimezone(timezone(timedelta(hours=8))).isoformat()}
result = prepare.prepare(spec, sources, root=SAMPLE)
print(json.dumps({k: result[k] for k in ("jobs", "control_upload_script_sha256", "control_upload_manifest_sha256")}, sort_keys=True))
batch_dir = SAMPLE / "sample_calib01"
plan = json.loads((batch_dir / "bundle/plan.json").read_bytes())
job = plan["jobs"][0]
print("role", plan["role"], "parent", job["parent_log"], "attempt", job["attempt_id"])
print("worker path", plan["remote_worker"]["path"], plan["remote_worker"]["sha256"][:12])
print("worker request remote", job["worker_request"]["path"])
local = batch_dir / "bundle" / job["parent_log"]
request = json.loads((local / "extraction_request.json").read_bytes())
stat = json.loads(Path(sources["stat_report"]["path"]).read_bytes())
print("request max_records", request["max_records"], "targets", request["targets"], "archive", request["archive"], "dbs", len(request["db_files"]))
limits_value = json.loads((local / "worker_request.json").read_bytes())
print("limits", limits_value["expected_limits"])
print("attempt root", limits_value["attempt_root"])
print("cutoff inputs", limits_value["true_start_deadline_utc"], limits_value["true_next_mainline_action_utc"], limits_value["server_clock_offset_seconds"])
with tempfile.TemporaryDirectory() as temp:
    temp = Path(temp).resolve()
    policy = temp / "policy.json"
    policy.write_bytes((H / "config/execution_policy.json").read_bytes())
    batches = temp / "batches"
    (batches / "sample_calib01").mkdir(parents=True)
    entry = "scaleout_batch_sample_calib01"
    init = temp / "init.json"
    init.write_bytes(gate.canonical({"schema": "skillformer_scaleout_batch_init_v1", "batch_id": "sample_calib01",
                                     "approved_gate_sha256": sha(gate.__file__), "approved_runner_sha256": sha(runner.__file__),
                                     "approved_plan_sha256": result["plan"]["sha256"], "approved_driver_sha256": sha(driver.__file__),
                                     "approved_ledger_v2_sha256": sha(ledger_v2.__file__), "approved_role": "D0",
                                     "approved_upload_manifest_sha256": result["control_upload_manifest_sha256"], "request_document_sha256": "b" * 64}))
    count = [0]

    def call(mode, *args):
        count[0] += 1
        audit = temp / ("a%d.json" % count[0])
        with mock.patch.object(gate, "BATCHES_ROOT", batches):
            gate.run(["--mode", mode, "--entry", entry, "--policy", str(policy), "--audit", str(audit)] + list(args))
        return audit

    call("init", "--init-json", str(init), "--expected-before-sha256", sha(policy))

    def approval(action):
        path = temp / (action + ".json")
        path.write_bytes(gate.canonical({"schema": gate.APPROVAL_SCHEMA, "batch_id": "sample_calib01", "action": action, "attempt_number": 1,
                                         "user_approval_verbatim": "rehearsal", "other_mainline_hold_until_release_verbatim": "rehearsal",
                                         "other_mainline_server_action_running_user_confirmed": False,
                                         "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 60,
                                         "request_document_sha256": "b" * 64, "runner_sha256": sha(runner.__file__),
                                         "plan_sha256": result["plan"]["sha256"], "review_response_sha256": "9" * 64, "review_status": "PASS"}))
        return path

    opened = call("open", "--approval-json", str(approval("control-upload")), "--expected-before-sha256", sha(policy))
    record = batches / "sample_calib01/CONTROL_UPLOAD_ATTEMPT1"
    record.mkdir()
    call("close", "--open-audit", str(opened), "--execution-started", "yes")
    (record / "SUMMARY.json").write_bytes(gate.canonical({"schema": gate.SUMMARY_SCHEMA["control-upload"], "status": gate.SUCCESS_STATUS["control-upload"]}))
    report = temp / "r.md"
    report.write_text("rehearsal", encoding="ascii")
    call("record-result", "--action", "control-upload", "--attempt-number", "1", "--result", "PASS", "--summary-status", gate.SUCCESS_STATUS["control-upload"],
         "--summary-sha256", sha(record / "SUMMARY.json"), "--acceptance-report", str(report), "--review-response", str(report),
         "--review-response-sha256", sha(report), "--expected-before-sha256", sha(policy))
    call("open", "--approval-json", str(approval("batch-extract")), "--expected-before-sha256", sha(policy))
    validated = driver.validate_plan(plan, result["plan"]["sha256"], str(policy), sha(policy), entry, datetime.now(timezone.utc))
    print("driver.validate_plan accepts; cutoff", validated["cutoff"].isoformat())
    argv = driver.build_worker_argv(plan, job, validated["limits"][job["parent_log"]], validated["cutoff"], plan["stat_report"]["sha256"], validated["map_shas"][job["parent_log"]], validated["clock_binding"])
    print("driver remote command has other-project path:", "unitraj" in argv[-1])
print("real policy", sha(H / "config/execution_policy.json")[:12])
print("real ledgers present:", sorted(p.name for p in (ROOT / "ledgers").iterdir()))
