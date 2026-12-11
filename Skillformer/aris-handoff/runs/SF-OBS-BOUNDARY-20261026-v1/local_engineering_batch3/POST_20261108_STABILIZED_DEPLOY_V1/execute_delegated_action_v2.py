"""Execute one delegated v20 action on the live policy (v2): VPN evidence, approval, gate init/open, one runner
invocation, gate close and record-result, with every audit, the full step log and a method record kept.

v2 (binding review 2): every step's result is checked; any failure is recorded with its details (including
timeout partial output, and timeout versus startup error) and stops the sequence, except that after the runner
has been invoked the local gate close is always attempted, so the one-shot gate is locked whatever the runner
did; record-result runs only if close succeeded. Policy-precheck refusals and VPN failures go through the same
recorded failure path. Success (exit 0) requires every step to exit 0 and the expected final status (PASS for
the upload, LAUNCHED for the raw launch). A wrapper failure never erases a recorded remote outcome, and the
runner is never invoked twice; there is no retry.

usage: python -I -B execute_delegated_action_v2.py {upload|raw_launch} <review_response.md> <probe_label>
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
from a4_action_wire_v3 import canonical, digest, new_file, now  # noqa: E402

B = HERE / "TONIGHT_BINDINGS_V1"
PYTHON = r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe"
CLOCK = {"path": str((HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/CLOCK_MEASURE_ATTEMPT1/"
                               "clock_measurement.json").resolve()),
         "sha256": "b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a"}
OFFSET = -160
APPROVAL_EXPIRES_LOCAL = datetime(2026, 11, 8, 10, 0, tzinfo=timezone.utc)
ACTIONS = {"upload": ("UPLOAD_FINAL_V1.json", "UPLOAD_REQUEST_V1.md", "PASS"),
           "raw_launch": ("RAW_LAUNCH_FINAL_V1.json", "RAW_LAUNCH_REQUEST_V1.md", "LAUNCHED")}


class Stop(Exception):
    """A recorded refusal: the sequence ends here."""


def text(value):
    if value is None:
        return ""
    return value.decode("utf-8", "replace") if isinstance(value, bytes) else str(value)


class Executor:
    def __init__(self, out, process=subprocess.run):
        self.out, self.process, self.log = out, process, []

    def persist(self):
        (self.out / "STEPS.json").write_text(json.dumps(self.log, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    def step(self, label, argv, timeout=1200):
        """One subprocess step, always recorded; returns True only for exit 0."""
        entry = {"step": label, "argv": argv, "started_at_utc": now().isoformat()}
        try:
            done = self.process(argv, capture_output=True, timeout=timeout, shell=False)
            entry.update(outcome="EXITED", exit=done.returncode, stdout=text(done.stdout)[-6000:],
                         stderr=text(done.stderr)[-6000:])
        except subprocess.TimeoutExpired as exc:
            entry.update(outcome="TIMEOUT", exit=None, error=str(exc)[:500], stdout=text(exc.stdout)[-6000:],
                         stderr=text(exc.stderr)[-6000:])
        except OSError as exc:
            entry.update(outcome="STARTUP_ERROR", exit=None, error=(str(exc) or type(exc).__name__)[:500])
        entry["finished_at_utc"] = now().isoformat()
        self.log.append(entry)
        self.persist()
        return entry["exit"] == 0

    def refuse(self, label, reason):
        self.log.append({"step": label, "outcome": "REFUSED", "exit": None, "error": reason,
                         "at_utc": now().isoformat()})
        self.persist()
        raise Stop(label + ": " + reason)

    def finish(self, status, expected, **extra):
        self.persist()
        ok = status == expected and bool(self.log) and all(row.get("exit") == 0 for row in self.log)
        method = {"status": status, "expected_status": expected, "wrapper_success": ok,
                  "runner_invocations": sum(1 for row in self.log if row["step"] == "runner"),
                  "retry": False, "cleanup": False, "reconnect": False,
                  "steps": [(row["step"], row.get("outcome"), row.get("exit")) for row in self.log],
                  "finished_at_utc": now().isoformat(), **extra}
        (self.out / "METHOD_RECORD_V1.json").write_text(
            json.dumps(method, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
        print(json.dumps(method, indent=1, ensure_ascii=False, default=str)[:4000])
        return 0 if ok else 2


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": c.sha(path)}


def main(action, review_path, probe_label, *, policy_path=None, process=subprocess.run, out_root=None):
    plan_name, request_name, expected = ACTIONS[action]
    policy_path = Path(policy_path or c.LIVE_POLICY).resolve()
    plan_pin, request_pin = pin(B / plan_name), pin(B / request_name)
    plan = c.load_plan(plan_pin)
    out = Path(out_root or HERE / "EXECUTION_V2") / plan["entry"]
    out.mkdir(parents=True, exist_ok=False)
    ex = Executor(out, process)
    try:
        return run_sequence(ex, action, expected, review_path, probe_label, policy_path, plan, plan_pin, request_pin)
    except Stop as stop:
        return ex.finish("STOPPED", expected, stop=str(stop))
    except Exception as exc:  # an unexpected local error is still recorded, never silently raised
        ex.log.append({"step": "unexpected", "outcome": "ERROR", "exit": None,
                       "error": "%s: %s" % (type(exc).__name__, str(exc)[:500])})
        return ex.finish("LOCAL_ERROR", expected)


def run_sequence(ex, action, expected, review_path, probe_label, policy_path, plan, plan_pin, request_pin):
    review = pin(review_path)
    if not re.search(rb"(?im)^\s*\*{0,2}VERDICT\s*:\s*\*{0,2}PASS\b", Path(review_path).read_bytes()):
        ex.refuse("review", "binding review is not PASS")
    probe_path = HERE / "SERVER_PROBES" / probe_label / "PROBE.json"
    probe = json.loads(probe_path.read_bytes()) if probe_path.is_file() else {}
    used = HERE / "SERVER_PROBES" / probe_label / "USED_BY.json"
    if (probe.get("outcome") != "COMPLETED" or probe.get("exit_code") != 0 or used.exists()
            or (now() - datetime.fromisoformat(probe["finished_at_utc"])).total_seconds() >= 900):
        ex.refuse("probe", "read-only probe (v2) absent, failed, stale or already used by another action")
    new_file(used, canonical({"entry": plan["entry"], "at_utc": now().isoformat()}))
    policy, policy_sha = c.read_policy(policy_path)
    if [k for k, v in policy.items() if isinstance(v, dict) and v.get("execution_forbidden") is False] or \
            [k for k, v in policy.items() if isinstance(v, dict) and v.get("remote_occupancy") in c.ACTIVE]:
        ex.refuse("policy_precheck", "an action is open or an occupancy is active")
    if not ex.step("rasdial", ["rasdial"], timeout=60):
        ex.refuse("vpn", "rasdial did not complete")
    stdout = ex.log[-1]["stdout"].replace("\r\n", "\n")
    if "NEWSLAB442" not in stdout:
        ex.refuse("vpn", "NEWSLAB442 is not connected")
    vpn_raw = canonical({"argv": ["rasdial"], "exit_code": 0, "method_sha256": c.VPN_METHOD_SHA,
                         "observed_at_utc": now().replace(microsecond=0).isoformat(), "require_escalated": True,
                         "stdout": stdout})
    new_file(ex.out / "VPN_EVIDENCE_V1.json", vpn_raw)
    texts = json.loads((B / "APPROVAL_TEXTS_V1.json").read_bytes())
    approval = {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "entry": plan["entry"], "action": plan["action"],
        "attempt_number": 1, "plan_sha256": plan_pin["sha256"], "request_document_sha256": request_pin["sha256"],
        "review_status": "PASS", "review_response": review, "user_approval_verbatim": texts[action],
        "occupancy_window_id": "read2-final-20261105-hold", "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": APPROVAL_EXPIRES_LOCAL.isoformat(),
        "server_expires_at": (APPROVAL_EXPIRES_LOCAL + timedelta(seconds=OFFSET)).isoformat(),
        "vpn_evidence": {"path": str((ex.out / "VPN_EVIDENCE_V1.json").resolve()), "sha256": digest(vpn_raw)},
        "clock_measurement": CLOCK, c.QUIET: max(60, -(-(c.action_seconds(plan) + 2 + 330) // 60)),
        c.RUNNING: False, c.GPU_QUIET: False, **{field: None for field in c.COEXISTENCE}}
    new_file(ex.out / "APPROVAL_V1.json", canonical(approval))
    approval_pin = pin(ex.out / "APPROVAL_V1.json")
    new_file(ex.out / "APPROVAL_BASIS_V1.json", canonical({
        "delegation_record": pin(HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md"), "probe": pin(probe_path),
        "policy_sha256_before": policy_sha}))
    gate = [PYTHON, "-I", "-B", str(HERE / "a4_action_gate_v20.py")]
    common = ["--policy", str(policy_path), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]]

    def gate_step(mode, *extra):
        return ex.step(mode, gate + [mode, *common, "--before-sha256", c.read_policy(policy_path)[1],
                                     "--audit", str(ex.out / ("POLICY_%s_AUDIT_V1.json" % mode.upper().replace("-", "_"))),
                                     *extra])

    if not gate_step("init", "--request", request_pin["path"], "--request-sha256", request_pin["sha256"]):
        ex.refuse("init", "gate init failed")
    if not gate_step("open", "--approval", approval_pin["path"], "--approval-sha256", approval_pin["sha256"]):
        ex.refuse("open", "gate open failed; the runner was not invoked")
    ex.step("runner", [PYTHON, "-I", "-B", str(HERE / "a4_action_runner_v20.py"), *common])
    record = c.record_path(plan, plan_pin, policy_path)
    opened = ex.out / "POLICY_OPEN_AUDIT_V1.json"
    # always lock the one-shot gate after an invoked runner, whatever the runner's result
    if not gate_step("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                     "--execution-started", "yes" if record.is_dir() else "no"):
        ex.refuse("close", "gate close failed; record-result not attempted")
    if not gate_step("record-result"):
        ex.refuse("record-result", "gate record-result failed")
    entry = c.read_policy(policy_path)[0][plan["entry"]]
    return ex.finish(entry.get("status"), expected, entry=entry, record=str(record))


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
