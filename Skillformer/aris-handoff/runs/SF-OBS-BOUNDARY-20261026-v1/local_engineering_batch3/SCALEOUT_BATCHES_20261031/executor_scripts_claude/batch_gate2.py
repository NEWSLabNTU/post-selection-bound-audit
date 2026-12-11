"""One-off: open or close the gate of one approved calib01 action.  usage: batch_gate.py open|close ACTION [yes|no]"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BATCH, mode, action = sys.argv[1], sys.argv[2], sys.argv[3]
H = Path(r"D:\Codex\Skillformer\aris-handoff")
ROOT = H / "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031"
B = ROOT / BATCH
TOOLS = H / "tools"
POLICY = H / "config/execution_policy.json"
GATE = TOOLS / "update_execution_policy_gate_v8.py"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
tag = {"control-upload": "CONTROL_UPLOAD", "batch-extract": "BATCH_EXTRACT"}[action]
base = [sys.executable, "-I", "-B", str(GATE), "--entry", "scaleout_batch_" + BATCH, "--policy", str(POLICY)]
if mode == "open":
    entry = json.loads(POLICY.read_bytes())["scaleout_batch_" + BATCH]
    approval = B / (tag + "_approval.json")
    with open(approval, "x", encoding="utf-8") as handle:
        json.dump({"schema": "skillformer_scaleout_batch_user_approval_v1", "batch_id": BATCH, "action": action, "attempt_number": 1,
                   "user_approval_verbatim": (B / (tag + "_APPROVAL_TEXT.txt")).read_text(encoding="utf-8").strip(),
                   "other_mainline_hold_until_release_verbatim": (B / "HOLD_TEXT.txt").read_text(encoding="utf-8").strip(),
                   "other_mainline_server_action_running_user_confirmed": False,
                   "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": {"control-upload": 20, "batch-extract": 60}[action],
                   "request_document_sha256": sha(ROOT / "BATCH_EXECUTION_REQUEST_V4.md"), "runner_sha256": sha(TOOLS / "scaleout_batch_runner_v1.py"),
                   "plan_sha256": entry["approved_plan_sha256"],
                   "review_response_sha256": "3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3", "review_status": "PASS"},
                  handle, ensure_ascii=False, indent=1, sort_keys=True)
    argv = base + ["--mode", "open", "--audit", str(B / (tag + "_open_audit.json")), "--approval-json", str(approval), "--expected-before-sha256", sha(POLICY)]
else:
    argv = base + ["--mode", "close", "--audit", str(B / (tag + "_close_audit.json")), "--open-audit", str(B / (tag + "_open_audit.json")), "--execution-started", sys.argv[4]]
done = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
print(datetime.now().astimezone().isoformat(timespec="seconds"), done.returncode, done.stdout.decode().strip(), done.stderr.decode().strip())
sys.exit(done.returncode)
