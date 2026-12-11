"""One-off: archive a same-family acceptance as a trace and record the result.  usage: record_batch.py ACTION CALL RESULT PURPOSE"""
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BATCH, action, call_number, result, purpose = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5]
ROOT = Path(r"D:\Codex\Skillformer")
H = ROOT / "aris-handoff"
B = H / "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031" / BATCH
POLICY = H / "config/execution_policy.json"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
tag, folder, summary_name = {"control-upload": ("CONTROL_UPLOAD", "CONTROL_UPLOAD_ATTEMPT1", "SUMMARY.json"),
                             "batch-extract": ("BATCH_EXTRACT", "BATCH_EXTRACT_ATTEMPT1", "batch_summary.json")}[action]
summary = json.loads((B / folder / summary_name).read_bytes())
report = B / (tag + "_ACCEPTANCE_REPORT.md")
trace = ROOT / ".aris/traces/experiment-bridge/2026-10-27_run02"
name = "%d-%s-same-family-acceptance" % (call_number, purpose)
response = trace / (name + ".response.md")
shutil.copyfile(str(report), str(response))
meta = {"call_number": call_number, "purpose": purpose + "-same-family-acceptance", "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "skill": "experiment-bridge", "backend": "local", "executor": "claude", "code_author_model": "claude-opus-5-5", "reviewer_model": "claude-opus-5-5",
        "model_family": "anthropic", "status": "ok", "verdict": result, "review_independence": "same-family-provisional", "independence_verified": False,
        "independence_note": "the acceptor also executed the action; a cross-family check is still owed", "reviewed_code_executed": True,
        "response_sha256": sha(response), "server_operation": True, "real_data_read": action == "batch-extract", "mini_read": False, "installation": False, "gpu": False}
with open(trace / (name + ".meta.json"), "x", encoding="utf-8") as handle:
    handle.write(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
done = subprocess.run([sys.executable, "-I", "-B", str(H / "tools/update_execution_policy_gate_v8.py"), "--entry", "scaleout_batch_" + BATCH, "--mode", "record-result",
                       "--policy", str(POLICY), "--audit", str(B / (tag + "_record_result_audit.json")), "--action", action, "--attempt-number", "1", "--result", result,
                       "--summary-status", summary["status"], "--summary-sha256", sha(B / folder / summary_name), "--acceptance-report", str(report),
                       "--review-response", str(response), "--review-response-sha256", sha(response), "--expected-before-sha256", sha(POLICY)],
                      stdout=subprocess.PIPE, stderr=subprocess.PIPE)
print(done.returncode, done.stdout.decode().strip()[:150], done.stderr.decode().strip())
print("response", sha(response))
print("policy", sha(POLICY))
sys.exit(done.returncode)
