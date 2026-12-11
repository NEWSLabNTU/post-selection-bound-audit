"""One-off: generate one real calibration batch and add its locked policy entry.  usage: make_batch.py BATCH ROLE PARENT...  Connects to nothing."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

batch_id, role, parents = sys.argv[1], sys.argv[2], sys.argv[3:]
H = Path(r"D:\Codex\Skillformer\aris-handoff")
sys.path.insert(0, str(H / "tools"))
import prepare_scaleout_batch_v1 as prepare

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ROOT = prepare.BATCHES_ROOT
L = ROOT.parent / "POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031"
TOOLS = H / "tools"
pins = dict(line.split()[::-1] for line in (ROOT / "REVIEW_V4" / "FILE_MANIFEST.txt").read_text(encoding="ascii").splitlines())
for name in ("update_execution_policy_gate_v8.py", "scaleout_batch_runner_v1.py", "prepare_scaleout_batch_v1.py", "scaleout_light_runner_v4.py",
             "formal_scaleout_driver_v11.py", "formal_scaleout_remote_worker_v11.py", "proc_io_supervisor_v9.py", "formal_scaleout_batch_builder_v2.py",
             "formal_parent_receipt_v3.py", "formal_extraction_ledger_v2.py", "scaleout_release_check_v2.py"):
    assert sha(TOOLS / name) == pins[name], name
print("tools match the manifest review 131 saw")
now = datetime.now(timezone.utc)
clock = L / "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1/clock_measurement.json"
spec = {"schema": "skillformer_scaleout_batch_request_spec_v1", "batch_id": batch_id, "role": role, "parents": parents,
        "clock_offset_measurement": {"path": str(clock), "sha256": sha(clock)},
        "true_start_deadline_utc": (now + timedelta(hours=2)).replace(microsecond=0).isoformat(),
        "true_next_mainline_action_utc": (now + timedelta(hours=3)).replace(microsecond=0).isoformat(),
        "mainline_time_clock_basis": "local",
        "policy_expires_at": (now + timedelta(hours=6)).replace(microsecond=0).astimezone(timezone(timedelta(hours=8))).isoformat()}
sources = json.loads((ROOT / "batch_sources_v1.json").read_bytes())
result = prepare.prepare(spec, sources)
batch_dir = ROOT / batch_id
(batch_dir / "batch_spec.json").write_text(json.dumps(spec, indent=1, sort_keys=True) + "\n", encoding="ascii")
request = sha(ROOT / "BATCH_EXECUTION_REQUEST_V4.md")
gate_tool, runner_tool = TOOLS / "update_execution_policy_gate_v8.py", TOOLS / "scaleout_batch_runner_v1.py"
init = batch_dir / "init.json"
init.write_text(json.dumps({"schema": "skillformer_scaleout_batch_init_v1", "batch_id": batch_id, "approved_gate_sha256": sha(gate_tool),
                            "approved_runner_sha256": sha(runner_tool), "approved_plan_sha256": result["plan"]["sha256"],
                            "approved_driver_sha256": result["driver_sha256"], "approved_ledger_v2_sha256": result["ledger_tool_sha256"],
                            "approved_role": role, "approved_upload_manifest_sha256": result["control_upload_manifest_sha256"],
                            "request_document_sha256": request}, indent=1, sort_keys=True) + "\n", encoding="ascii")
policy = H / "config/execution_policy.json"
before = sha(policy)
original = json.loads(policy.read_bytes())
entry_name = "scaleout_batch_" + batch_id
done = subprocess.run([sys.executable, "-I", "-B", str(gate_tool), "--mode", "init", "--entry", entry_name, "--policy", str(policy),
                       "--audit", str(batch_dir / "init_audit.json"), "--init-json", str(init), "--expected-before-sha256", before],
                      stdout=subprocess.PIPE, stderr=subprocess.PIPE)
assert done.returncode == 0, done.stderr
after = json.loads(policy.read_bytes())
entry = after[entry_name]
assert {k: after[k] for k in original} == original and not [k for k in entry if k.endswith("_authorized") and entry[k]] and entry["execution_forbidden"] is True
local = lambda value: datetime.fromisoformat(value).astimezone(timezone(timedelta(hours=8))).strftime("%H:%M:%S")
cutoff = min(datetime.fromisoformat(spec["true_start_deadline_utc"]), datetime.fromisoformat(spec["true_next_mainline_action_utc"]) - timedelta(seconds=2880)) - timedelta(seconds=300)
print("start deadline", local(spec["true_start_deadline_utc"]), "next mainline", local(spec["true_next_mainline_action_utc"]), "cutoff", local(cutoff.isoformat()))
print("policy", before[:12], "->", sha(policy))
print("plan", result["plan"]["sha256"])
print("script", result["control_upload_script_sha256"])
print("manifest", result["control_upload_manifest_sha256"])
print("runner", sha(runner_tool))
print("gate", sha(gate_tool))
print("driver", result["driver_sha256"])
print("request", request)
ledger = json.loads(Path(result["role_ledger"]["path"]).read_bytes())
print("ledger", result["role_ledger"]["sha256"], "revision", ledger["revision"], "parents", len(ledger["entries"]), "not started", sum(1 for row in ledger["entries"] if row["state"] == "NOT_STARTED"))
for parent in parents:
    worker = json.loads((batch_dir / "bundle" / parent / "worker_request.json").read_bytes())
    extraction = json.loads((batch_dir / "bundle" / parent / "extraction_request.json").read_bytes())
    print(parent, "max_records", worker["expected_limits"]["max_records"], "output cap", worker["expected_limits"]["output_cap_bytes"], "shard bytes", worker["expected_limits"]["shard_bytes"],
          "map bytes", worker["expected_limits"]["map_bytes"], "dbs", len(extraction["db_files"]), "targets", extraction["targets"], "archive", extraction["archive"], "map", list(extraction["map_files"]))
