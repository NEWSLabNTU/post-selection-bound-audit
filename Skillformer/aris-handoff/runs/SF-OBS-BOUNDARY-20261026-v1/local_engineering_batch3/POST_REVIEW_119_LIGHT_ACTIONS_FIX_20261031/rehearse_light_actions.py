"""One-off, local only: the whole light-action sequence on a mirror of the project.

Real gate CLI, real runner functions, real transport run_step, real driver.run_worker and a copy of
the real policy.  ssh and scp are replaced by local children; nothing connects to the server.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PY = sys.executable
HANDOFF = Path(r"D:\Codex\Skillformer\aris-handoff")
REL = "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031"
sha = lambda path: hashlib.sha256(Path(path).read_bytes()).hexdigest()
FAKE_SSH = r'''
import json, re, sys, time
command = sys.argv[1]
if "date -u" in command:
    print("%.9f" % (time.time() - 240))
elif "handshake_probe" in command:
    worker = sys.argv[2]
    sys.stdout.buffer.write(b"SKILLFORMER_READY " + worker.encode() + b"\n"); sys.stdout.buffer.flush()
    started = time.monotonic()
    assert sys.stdin.buffer.readline() == b"SKILLFORMER_GO\n"
    sys.stdout.buffer.write(json.dumps({"schema": "skillformer_handshake_probe_result_v1", "go_accepted": True,
        "seconds_from_ready_to_go": time.monotonic() - started, "data_opened": False, "files_written": False}).encode())
else:
    text = sys.stdin.buffer.read().decode("ascii")
    for name, value in re.findall(r"^finalize_one (\S+) (\S+)$", text, re.M):
        print("FINAL %s %s mode=400 nlink=1" % (name, value))
    print("SCRIPT_DONE")
'''
FAKE_SCP = "import sys\nassert len(sys.argv) == 3\n"
WRAPPER = r'''
import importlib.util, sys
from pathlib import Path
tools = Path(sys.argv[1]); action = sys.argv[2]; child = sys.argv[3]; scp = sys.argv[4]; worker = sys.argv[5]
sys.path.insert(0, str(tools))
spec = importlib.util.spec_from_file_location("runner", tools / "scaleout_light_runner_v2.py")
runner = importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
real = runner.load_transport
def load():
    v3 = real()
    v3.ssh_argv = lambda command: [sys.executable, "-I", "-B", child, command, worker]
    v3.SCP = Path(sys.executable)
    v3.SCP_OPTIONS = ["-I", "-B", scp]
    return v3
runner.load_transport = load
raise SystemExit(runner.main([action]))
'''

with tempfile.TemporaryDirectory(prefix="rehearse_") as temp:
    root = Path(temp).resolve() / "aris-handoff"
    shutil.copytree(str(HANDOFF / "tools"), str(root / "tools"), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (root / "config").mkdir()
    shutil.copy2(str(HANDOFF / "config/execution_policy.json"), str(root / "config"))
    prep = root / REL
    prep.mkdir(parents=True)
    for name in ("tool_upload_manifest.json", "tool_upload_prepare_v2.sh", "tool_upload_finalize_v2.sh", "LIGHT_ACTIONS_EXECUTION_REQUEST_V2.md"):
        shutil.copy2(str(HANDOFF / REL / name), str(prep))
    policy = root / "config/execution_policy.json"
    gate_tool, runner_tool = root / "tools/update_execution_policy_gate_v7.py", root / "tools/scaleout_light_runner_v2.py"
    work = Path(temp) / "gate_files"
    work.mkdir()
    (work / "ssh.py").write_text(FAKE_SSH, encoding="ascii")
    (work / "scp.py").write_text(FAKE_SCP, encoding="ascii")
    (work / "wrapper.py").write_text(WRAPPER, encoding="ascii")
    worker_sha = sha(root / "tools/formal_scaleout_remote_worker_v11.py")
    request_sha = sha(prep / "LIGHT_ACTIONS_EXECUTION_REQUEST_V2.md")
    original = json.loads(policy.read_bytes())
    count = [0]

    def gate(mode, *args, expect=0):
        count[0] += 1
        audit = work / ("%02d_%s_audit.json" % (count[0], mode))
        done = subprocess.run([PY, "-I", "-B", str(gate_tool), "--mode", mode, "--policy", str(policy), "--audit", str(audit)] + list(args),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(mode, done.returncode, (done.stderr or done.stdout).decode()[:170].strip())
        assert done.returncode == expect, done.stderr
        return audit

    init = work / "init.json"
    init.write_text(json.dumps({"schema": "skillformer_scaleout_light_init_v1", "approved_gate_sha256": sha(gate_tool),
                                "approved_runner_sha256": sha(runner_tool),
                                "request_document_sha256": {a: request_sha for a in ("tool-upload", "clock-measure", "handshake-probe")}}), encoding="ascii")
    gate("init", "--init-json", str(init), "--expected-before-sha256", sha(policy))
    review = work / "review.md"
    review.write_text("PASS\n", encoding="ascii")

    def approval(action, attempt):
        path = work / ("approval_%s_%d.json" % (action, attempt))
        path.write_text(json.dumps({
            "schema": "skillformer_scaleout_light_user_approval_v1", "action": action, "attempt_number": attempt,
            "user_approval_verbatim": "rehearsal", "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "request_document_sha256": request_sha, "runner_sha256": sha(runner_tool),
            "review_response_sha256": sha(review), "review_status": "PASS"}), encoding="ascii")
        return path

    gate("open", "--approval-json", str(approval("handshake-probe", 1)), "--expected-before-sha256", sha(policy), expect=2)
    for action in ("tool-upload", "clock-measure", "handshake-probe"):
        opened = gate("open", "--approval-json", str(approval(action, 1)), "--expected-before-sha256", sha(policy))
        done = subprocess.run([PY, "-I", "-B", str(work / "wrapper.py"), str(root / "tools"), action, str(work / "ssh.py"), str(work / "scp.py"), worker_sha],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(action, "runner exit", done.returncode, done.stderr.decode()[:300])
        record = prep / {"tool-upload": "SCALEOUT_LIGHT_TOOL_UPLOAD_ATTEMPT1", "clock-measure": "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1",
                         "handshake-probe": "SCALEOUT_LIGHT_HANDSHAKE_PROBE_ATTEMPT1"}[action]
        gate("close", "--open-audit", str(opened), "--execution-started", "no", expect=2)
        gate("close", "--open-audit", str(opened), "--execution-started", "yes")
        summary = json.loads((record / "SUMMARY.json").read_bytes())
        print(" ", summary["status"], [s["name"] for s in summary["steps"]], summary["result"] if action != "tool-upload" else "")
        assert done.returncode == 0
        report = work / (action + "_acceptance.md")
        report.write_text("ok\n", encoding="ascii")
        gate("record-result", "--action", action, "--attempt-number", "1", "--result", "PASS", "--summary-status", summary["status"],
             "--summary-sha256", sha(record / "SUMMARY.json"), "--acceptance-report", str(report), "--review-response", str(review),
             "--review-response-sha256", sha(review), "--expected-before-sha256", sha(policy))
    gate("open", "--approval-json", str(approval("clock-measure", 2)), "--expected-before-sha256", sha(policy), expect=2)
    final = json.loads(policy.read_bytes())
    entry = final["scaleout_light_actions_v2_20261031"]
    assert {k: final[k] for k in original} == original and list(final)[:-1] == list(original)
    assert not [k for k in entry if k.endswith("_authorized") and entry[k]] and entry["execution_forbidden"] is True
    print("final locked; other entries same; statuses", {a: entry["actions"][a]["result_status"] for a in entry["actions"]})
    sys.path.insert(0, str(root / "tools"))
    import formal_scaleout_driver_v11 as driver
    from datetime import datetime, timezone
    measurement = prep / "SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json"
    value = json.loads(measurement.read_bytes())
    driver.validate_clock_measurement({"path": str(measurement), "sha256": sha(measurement)}, value["server_clock_offset_seconds"], datetime.now(timezone.utc))
    print("driver accepts the clock record, offset", value["server_clock_offset_seconds"])

print("real tree, closed policy:")
for action in ("tool-upload", "clock-measure", "handshake-probe"):
    done = subprocess.run([PY, "-I", "-B", str(HANDOFF / "tools/scaleout_light_runner_v2.py"), action], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(action, done.returncode, done.stderr.decode().strip()[:120])
print("real policy", sha(HANDOFF / "config/execution_policy.json")[:12])
