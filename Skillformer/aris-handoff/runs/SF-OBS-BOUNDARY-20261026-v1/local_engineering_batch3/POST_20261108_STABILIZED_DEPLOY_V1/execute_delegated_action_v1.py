"""Execute one delegated v20 action on the live policy: VPN evidence, approval, gate init/open, one runner
invocation, gate close and record-result, with every audit and a method record kept.

usage: python -I -B execute_delegated_action_v1.py {upload|raw_launch} <review_response.md> <probe_label>
No retry: any refused step stops the sequence and is recorded. The runner is invoked at most once.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, now, require  # noqa: E402

B = HERE / "TONIGHT_BINDINGS_V1"
PYTHON = r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe"
CLOCK = {"path": str((HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/CLOCK_MEASURE_ATTEMPT1/"
                               "clock_measurement.json").resolve()),
         "sha256": "b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a"}
OFFSET = -160
APPROVAL_EXPIRES_LOCAL = datetime(2026, 11, 8, 10, 0, tzinfo=timezone.utc)
ACTIONS = {"upload": ("UPLOAD_FINAL_V1.json", "UPLOAD_REQUEST_V1.md"),
           "raw_launch": ("RAW_LAUNCH_FINAL_V1.json", "RAW_LAUNCH_REQUEST_V1.md")}


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": c.sha(path)}


def run(argv, label, out, log):
    """One subprocess step; a timeout or startup error is recorded as a failed step (exit None), never raised."""
    try:
        done = subprocess.run(argv, capture_output=True, timeout=1200, shell=False)
        code, stdout, stderr, error = done.returncode, done.stdout, done.stderr, None
    except subprocess.TimeoutExpired as exc:
        code, stdout, stderr, error = None, exc.stdout or b"", exc.stderr or b"", "TIMEOUT: " + str(exc)[:300]
    except OSError as exc:
        code, stdout, stderr, error = None, b"", b"", "STARTUP_ERROR: " + (str(exc) or type(exc).__name__)[:300]
    log.append({"step": label, "argv": argv, "exit": code, "error": error,
                "stdout": stdout.decode("utf-8", "replace")[-4000:],
                "stderr": stderr.decode("utf-8", "replace")[-4000:]})
    (out / "STEPS.json").write_text(json.dumps(log, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0 if code == 0 else 2


def main(action, review_path, probe_label):
    plan_name, request_name = ACTIONS[action]
    plan_pin, request_pin = pin(B / plan_name), pin(B / request_name)
    plan = c.load_plan(plan_pin)
    review = pin(review_path)
    require(re.search(rb"(?im)^\s*\*{0,2}VERDICT\s*:\s*\*{0,2}PASS\b", Path(review_path).read_bytes()),
            "binding review is not PASS")
    probe = HERE / "SERVER_PROBES" / probe_label / "PROBE.json"
    probe_record = json.loads(probe.read_bytes())
    require(probe_record.get("outcome") == "COMPLETED" and probe_record["exit_code"] == 0
            and (now() - datetime.fromisoformat(probe_record["finished_at_utc"])).total_seconds() < 900,
            "read-only probe (v2) absent, failed or stale")
    out = HERE / "EXECUTION_V1" / plan["entry"]
    out.mkdir(parents=True, exist_ok=False)
    log = []
    policy, policy_sha = c.read_policy(c.LIVE_POLICY)
    require(not [k for k, v in policy.items() if isinstance(v, dict) and v.get("execution_forbidden") is False]
            and not [k for k, v in policy.items() if isinstance(v, dict) and v.get("remote_occupancy") in c.ACTIVE],
            "an action is open or an occupancy is active")
    texts = json.loads((B / "APPROVAL_TEXTS_V1.json").read_bytes())
    try:
        vpn = subprocess.run(["rasdial"], capture_output=True, timeout=60, shell=False)
    except (subprocess.TimeoutExpired, OSError) as exc:
        log.append({"step": "rasdial", "exit": None, "error": str(exc)[:300]})
        return finish(out, log, "VPN_CHECK_FAILED")
    stdout = vpn.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    if vpn.returncode != 0 or "NEWSLAB442" not in stdout:
        log.append({"step": "rasdial", "exit": vpn.returncode, "stdout": stdout})
        return finish(out, log, "VPN_NOT_CONNECTED")
    vpn_pin = {"path": str((out / "VPN_EVIDENCE_V1.json").resolve()), "sha256": None}
    vpn_raw = canonical({"argv": ["rasdial"], "exit_code": vpn.returncode, "method_sha256": c.VPN_METHOD_SHA,
                         "observed_at_utc": now().replace(microsecond=0).isoformat(), "require_escalated": True,
                         "stdout": stdout})
    new_file(out / "VPN_EVIDENCE_V1.json", vpn_raw)
    vpn_pin["sha256"] = digest(vpn_raw)
    minutes = max(60, -(-(c.action_seconds(plan) + 2 + 330) // 60))
    approval = {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "entry": plan["entry"], "action": plan["action"],
        "attempt_number": 1, "plan_sha256": plan_pin["sha256"], "request_document_sha256": request_pin["sha256"],
        "review_status": "PASS", "review_response": review, "user_approval_verbatim": texts[action],
        "occupancy_window_id": "read2-final-20261105-hold", "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": APPROVAL_EXPIRES_LOCAL.isoformat(),
        "server_expires_at": (APPROVAL_EXPIRES_LOCAL + timedelta(seconds=OFFSET)).isoformat(),
        "vpn_evidence": vpn_pin, "clock_measurement": CLOCK,
        c.QUIET: minutes, c.RUNNING: False, c.GPU_QUIET: False, **{field: None for field in c.COEXISTENCE}}
    approval_pin = {"path": str((out / "APPROVAL_V1.json").resolve()), "sha256": digest(canonical(approval))}
    new_file(out / "APPROVAL_V1.json", canonical(approval))
    basis = {"delegation_record": pin(HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md"),
             "probe": pin(probe), "policy_sha256_before": policy_sha,
             "user_confirmed_fields_basis": "user delegation 2026-11-08 and standing R1 guarantee 2026-11-06 "
             "(verbatim in user_approval_verbatim); Claude's read-only probe; live policy has no open entry or "
             "active occupancy; VPN by rasdial; local machine running"}
    new_file(out / "APPROVAL_BASIS_V1.json", canonical(basis))
    gate = [PYTHON, "-I", "-B", str(HERE / "a4_action_gate_v20.py")]
    common = ["--policy", str(c.LIVE_POLICY), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]]

    def gate_step(mode, *extra):
        return run(gate + [mode, *common, "--before-sha256", c.read_policy(c.LIVE_POLICY)[1],
                           "--audit", str(out / ("POLICY_%s_AUDIT_V1.json" % mode.upper().replace("-", "_"))),
                           *extra], mode, out, log)

    if gate_step("init", "--request", request_pin["path"], "--request-sha256", request_pin["sha256"]):
        return finish(out, log, "INIT_REFUSED")
    if gate_step("open", "--approval", approval_pin["path"], "--approval-sha256", approval_pin["sha256"]):
        return finish(out, log, "OPEN_REFUSED")
    runner_code = run([PYTHON, "-I", "-B", str(HERE / "a4_action_runner_v20.py"), *common], "runner", out, log)
    record = c.record_path(plan, plan_pin, c.LIVE_POLICY.resolve())
    opened = out / "POLICY_OPEN_AUDIT_V1.json"
    gate_step("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
              "--execution-started", "yes" if record.is_dir() else "no")
    gate_step("record-result")
    entry = c.read_policy(c.LIVE_POLICY)[0][plan["entry"]]
    return finish(out, log, entry.get("status"), runner_code=runner_code, entry=entry, record=str(record))


def finish(out, log, status, **extra):
    method = {"status": status, "runner_invocations": sum(1 for row in log if row["step"] == "runner"),
              "retry": False, "cleanup": False, "reconnect": False, "steps": [row["step"] for row in log],
              "exits": [row["exit"] for row in log], "finished_at_utc": now().isoformat(), **extra}
    (out / "METHOD_RECORD_V1.json").write_text(json.dumps(method, indent=1, ensure_ascii=False, default=str) + "\n",
                                               encoding="utf-8")
    print(json.dumps(method, indent=1, ensure_ascii=False, default=str)[:3000])
    return 0 if status in {"PASS", "LAUNCHED"} else 2


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
