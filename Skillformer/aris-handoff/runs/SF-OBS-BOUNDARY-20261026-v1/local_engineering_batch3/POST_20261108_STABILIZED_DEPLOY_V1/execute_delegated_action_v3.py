"""Execute one delegated v20 action (upload or raw launch) on the live policy (v3).

Sequence, each step recorded in STEPS.json as it happens:
  1. prechecks, all local and read-only: binding review PASS; this action's own read-only probe (v2 record,
     exact command, stdout bytes, age < 15 min, not used before, conservative same-account/GPU check, Claude's
     recorded inspection); the probe is then claimed for this action; live policy has no open entry or active
     occupancy and passes the chain's own conflict and dependency rules; no-argument rasdial shows NEWSLAB442;
     the approval is built from the bindings and the clock record and passes the chain's own validate_approval;
  2. gate init, gate open (each gate step's before-SHA is the previous audit's after-SHA, and every audit is
     checked against the policy bytes);
  3. one runner invocation;
  4. gate close, which is attempted whenever the runner was invoked, whatever the runner did; record-result
     only if close succeeded;
  5. final check: expected status (PASS / LAUNCHED), for the launch remote_occupancy LAUNCHED, and the policy's
     result summary SHA equal to the attempt's SUMMARY.json.
Exit 0 only if every step exited 0 and the final check passed. Any failure is recorded with its details
(timeout partial output; timeout, startup error and local error distinguished) and stops the sequence; nothing
is retried, cleaned up or reconnected, and a wrapper failure never edits a recorded remote outcome. The output
directory is created exclusively before anything else, so a second invocation for the same entry stops before
any process or policy access and leaves the first attempt's records untouched.

usage: python -I -B execute_delegated_action_v3.py {upload|raw_launch} <review_response.md> <probe_label>
"""
from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
import readonly_server_probe_v2 as probe_tool  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, now  # noqa: E402

BINDINGS = HERE / "BINDINGS_V2"
PROBES = HERE / "SERVER_PROBES"
PYTHON = r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe"
GATE = HERE / "a4_action_gate_v20.py"
RUNNER = HERE / "a4_action_runner_v20.py"
CLOCK = {"path": str((HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_raw1107b/CLOCK_MEASURE_ATTEMPT1/"
                               "clock_measurement.json").resolve()),
         "sha256": "b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a"}
ACTIONS = {"upload": ("UPLOAD_FINAL.json", "UPLOAD_REQUEST.md", "PASS"),
           "raw_launch": ("RAW_LAUNCH_FINAL.json", "RAW_LAUNCH_REQUEST.md", "LAUNCHED")}
PROBE_MAX_AGE = 900
UPLOAD_SLACK = 300
GATE_TIMEOUT = 300
RUNNER_EXTRA = 900
GPU_HEADROOM_MIB = 2048  # the remote start rule: free >= cap + 2048 MiB
REVIEW_PASS = re.compile(rb"(?im)^\s*\*{0,2}VERDICT\s*:\s*\*{0,2}PASS\b")
PS_COMMAND = "ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args"
PROBE_CHAIN = ("sh -c " + probe_tool.REMOTE,
               "/usr/bin/timeout -k 5 60 /bin/sh -ec " + probe_tool.COMMANDS,
               "/bin/sh -ec " + probe_tool.COMMANDS,
               PS_COMMAND)
# Same-account processes judged harmless: the user's systemd session (exact comm and args seen on the server) and
# CL98 serve (disk-only; user 2026-11-06). Anything else stops the action for a human decision.
ALLOWED = {
    ("systemd", "/lib/systemd/systemd --user"), ("(sd-pam)", "(sd-pam)"), ("pipewire", "/usr/bin/pipewire"),
    ("pipewire-media-", "/usr/bin/pipewire-media-session"),
    ("user-session-he", "/snap/snapd-desktop-integration/391/usr/bin/user-session-helper "
                        "/snap/snapd-desktop-integration/391/usr/bin/snapd-desktop-integration"),
    ("dbus-daemon", "/usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile "
                    "--systemd-activation --syslog-only"),
    ("xdg-document-po", "/usr/libexec/xdg-document-portal"), ("xdg-permission-", "/usr/libexec/xdg-permission-store"),
    ("python3", "/usr/bin/python3 -B /mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL98_ledger_autobot_training/"
                "production_entry.py --config /mnt/disk1/thsxw/unitraj_av2_v1/configs/"
                "task_CL98_ledger_autobot_training/production.json serve"),
}


class Stop(Exception):
    """A recorded refusal: the sequence ends here."""


def text(value):
    if value is None:
        return ""
    return value.decode("utf-8", "replace") if isinstance(value, bytes) else str(value)


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": c.sha(path)}


def utc(value):
    when = datetime.fromisoformat(value)
    if when.tzinfo is None:
        raise ValueError("timestamp without timezone: " + value)
    return when.astimezone(timezone.utc)


class Executor:
    def __init__(self, out, process):
        self.out, self.process, self.log = out, process, []

    def persist(self):
        (self.out / "STEPS.json").write_text(json.dumps(self.log, indent=1, ensure_ascii=False) + "\n",
                                             encoding="utf-8")

    def step(self, label, argv, timeout):
        """One subprocess step, always recorded; returns True only for exit 0."""
        entry = {"step": label, "argv": argv, "timeout_seconds": timeout, "started_at_utc": now().isoformat()}
        try:
            done = self.process(argv, capture_output=True, timeout=timeout, shell=False)
            entry.update(outcome="EXITED", exit=done.returncode, stdout=text(done.stdout)[-6000:],
                         stderr=text(done.stderr)[-6000:])
        except subprocess.TimeoutExpired as exc:
            entry.update(outcome="TIMEOUT", exit=None, error=str(exc)[:500], stdout=text(exc.stdout)[-6000:],
                         stderr=text(exc.stderr)[-6000:])
        except OSError as exc:
            entry.update(outcome="STARTUP_ERROR", exit=None, error=(str(exc) or type(exc).__name__)[:500])
        except Exception as exc:  # noqa: BLE001  (recorded, never raised)
            entry.update(outcome="LOCAL_ERROR", exit=None, error="%s: %s" % (type(exc).__name__, str(exc)[:500]))
        entry["finished_at_utc"] = now().isoformat()
        self.log.append(entry)
        self.persist()
        return entry["exit"] == 0

    def note(self, step_name, outcome, /, **fields):
        self.log.append({"step": step_name, "outcome": outcome, "exit": 0 if outcome == "OK" else None,
                         "at_utc": now().isoformat(), **fields})
        self.persist()

    def refuse(self, label, reason):
        self.note(label, "REFUSED", error=reason)
        raise Stop(label + ": " + reason)

    def finish(self, status, expected, **extra):
        ok = (status == expected and bool(self.log) and all(row.get("exit") == 0 for row in self.log)
              and extra.get("final_check") == "PASS")
        method = {"executor": pin(__file__), "status": status, "expected_status": expected, "wrapper_success": ok,
                  "runner_invocations": sum(1 for row in self.log if row["step"] == "runner"),
                  "retry": False, "cleanup": False, "reconnect": False,
                  "steps": [(row["step"], row.get("outcome"), row.get("exit")) for row in self.log],
                  "finished_at_utc": now().isoformat(), **extra}
        self.persist()
        (self.out / "METHOD_RECORD_V1.json").write_text(
            json.dumps(method, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
        print(json.dumps(method, indent=1, ensure_ascii=False, default=str)[:4000])
        return 0 if ok else 2


def parse_probe(stdout, *, gpu_needed_mib=None):
    """Conservative reading of the probe output; returns a summary or raises ValueError naming the reason."""
    lines = stdout.replace("\r\n", "\n").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if lines.count("===GPU") != 1 or lines.count("===APPS") != 1:
        raise ValueError("probe output sections are not exactly ps, ===GPU, ===APPS")
    g, a = lines.index("===GPU"), lines.index("===APPS")
    if not (0 < g < a) or not lines[0].split()[:1] == ["PID"]:
        raise ValueError("probe output section order or ps header differs")
    rows = []
    for line in lines[1:g]:
        parts = line.split(None, 6)
        if len(parts) != 7 or not all(p.isdigit() for p in parts[:3]):
            raise ValueError("unparsable ps row: " + line[:200])
        rows.append({"pid": int(parts[0]), "ppid": int(parts[1]), "comm": parts[5], "args": parts[6]})
    sshd = [r for r in rows if r["args"].startswith("sshd:")]
    if len(sshd) != 1 or sshd[0]["args"] != "sshd: thsxw@notty":
        raise ValueError("expected exactly one same-account sshd (this probe's own); found %d" % len(sshd))
    parent = sshd[0]["pid"]
    for args in PROBE_CHAIN:
        link = [r for r in rows if r["args"] == args]
        if len(link) != 1 or link[0]["ppid"] != parent:
            raise ValueError("probe's own process chain differs at: " + args[:60])
        parent = link[0]["pid"]
    own = {sshd[0]["pid"]} | {r["pid"] for r in rows if r["args"] in PROBE_CHAIN}
    others = [r for r in rows if r["pid"] not in own]
    unknown = [r for r in others if (r["comm"], r["args"]) not in ALLOWED]
    if unknown:
        raise ValueError("unrecognized same-account process (needs a human decision): %s"
                         % "; ".join("%d %s" % (r["pid"], r["args"][:120]) for r in unknown))
    if len({(r["comm"], r["args"]) for r in others}) != len(others):
        raise ValueError("duplicate same-account process rows")
    gpu = lines[g + 1:a]
    if len(gpu) != 1:
        raise ValueError("expected exactly one GPU line")
    used, total, util = (int(v.strip()) for v in gpu[0].split(","))
    apps = []
    for line in lines[a + 1:]:
        pid, mem = (int(v.strip()) for v in line.split(","))
        apps.append({"pid": pid, "used_mib": mem})
    same = sorted({p["pid"] for p in apps} & {r["pid"] for r in rows})
    if same:
        raise ValueError("same-account process on the GPU: %s" % same)
    free = total - used
    if gpu_needed_mib is not None and free < gpu_needed_mib:
        raise ValueError("GPU free %d MiB below the remote start rule %d MiB" % (free, gpu_needed_mib))
    return {"same_account_processes": len(rows), "allowed_others": [r["args"][:80] for r in others],
            "gpu_used_mib": used, "gpu_total_mib": total, "gpu_util_pct": util, "gpu_free_mib": free,
            "gpu_apps": apps, "gpu_needed_mib": gpu_needed_mib}


def check_probe(folder, label, gpu_needed_mib):
    record = json.loads((folder / "PROBE.json").read_bytes())
    stdout_raw = (folder / "stdout.txt").read_bytes()
    expected_argv = [str(item) for item in probe_tool.transport.ssh_argv(probe_tool.REMOTE)]
    if not (record.get("label") == label and record.get("outcome") == "COMPLETED" and record.get("exit_code") == 0
            and record.get("read_only") is True and record.get("connections") == 1 and record.get("retry") is False
            and record.get("argv") == expected_argv and record.get("stdout_sha256") == digest(stdout_raw)):
        raise ValueError("probe record is not a completed v2 probe of the exact command with matching stdout")
    age = (now() - utc(record["finished_at_utc"])).total_seconds()
    if not 0 <= age < PROBE_MAX_AGE:
        raise ValueError("probe age %.0f s outside [0, %d)" % (age, PROBE_MAX_AGE))
    summary = parse_probe(stdout_raw.decode("utf-8", "strict"), gpu_needed_mib=gpu_needed_mib)
    inspection_path = folder / "INSPECTION.json"
    inspection = json.loads(inspection_path.read_bytes())
    if not (inspection.get("probe_label") == label and inspection.get("stdout_sha256") == record["stdout_sha256"]
            and inspection.get("verdict") == "CLEAR" and str(inspection.get("inspected_by", "")).strip()):
        raise ValueError("Claude's recorded inspection is missing, not CLEAR, or for other bytes")
    return record, summary, pin(inspection_path)


def main(action, review_path, probe_label, *, policy_path=None, process=subprocess.run, out_root=None,
         bindings=None, probe_root=None):
    plan_name, request_name, expected = ACTIONS[action]
    policy_path = Path(policy_path or c.LIVE_POLICY).resolve()
    live = policy_path == c.LIVE_POLICY.resolve()
    bindings, probe_root = Path(bindings or BINDINGS).resolve(), Path(probe_root or PROBES).resolve()
    plan_pin, request_pin = pin(bindings / plan_name), pin(bindings / request_name)
    plan = c.load_plan(plan_pin)
    out = Path(out_root or HERE / "EXECUTION_V3") / plan["entry"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.mkdir(exist_ok=False)  # exclusive: a second invocation stops here, before any process or policy access
    ex = Executor(out, process)
    ctx = {"plan": plan, "plan_pin": plan_pin, "request_pin": request_pin, "policy_path": policy_path,
           "live": live, "bindings": bindings, "action": action, "expected": expected}
    try:
        prepare(ex, ctx, review_path, probe_root, probe_label)
    except Stop as stop:
        return ex.finish("STOPPED", expected, stop=str(stop), runner_invoked=False)
    except Exception as exc:  # noqa: BLE001  (an unexpected local error is recorded, never silently raised)
        ex.note("unexpected", "LOCAL_ERROR", error="%s: %s" % (type(exc).__name__, str(exc)[:500]))
        return ex.finish("LOCAL_ERROR", expected, runner_invoked=False)
    wall = c.action_seconds(plan) if plan["action"] == "upload" else c.transport_seconds(plan) + 45
    ex.step("runner", [PYTHON, "-I", "-B", str(RUNNER), *ctx["common"]], timeout=wall + RUNNER_EXTRA)
    try:
        return finalize(ex, ctx)
    except Stop as stop:
        return ex.finish("STOPPED", expected, stop=str(stop), runner_invoked=True, **ctx.get("report", {}))
    except Exception as exc:  # noqa: BLE001
        ex.note("unexpected", "LOCAL_ERROR", error="%s: %s" % (type(exc).__name__, str(exc)[:500]))
        return ex.finish("LOCAL_ERROR", expected, runner_invoked=True, **ctx.get("report", {}))


def guarded(ex, label, call):
    try:
        return call()
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
        ex.refuse(label, "%s: %s" % (type(exc).__name__, str(exc)[:800]))


def prepare(ex, ctx, review_path, probe_root, probe_label):
    plan, plan_pin, request_pin, policy_path = ctx["plan"], ctx["plan_pin"], ctx["request_pin"], ctx["policy_path"]
    action = ctx["action"]
    if ctx["live"] and (probe_root != PROBES.resolve() or probe_label.upper().startswith("TEST")):
        ex.refuse("probe", "the live policy accepts only real probes under SERVER_PROBES")
    review = guarded(ex, "review", lambda: pin(review_path))
    if not REVIEW_PASS.search(Path(review["path"]).read_bytes()):
        ex.refuse("review", "binding review is not PASS")
    ex.note("review", "OK", review=review)
    gpu_needed = None
    if plan["action"] == "task-launch":
        request = c.task_config(plan)[1]
        gpu_needed = request["limits"]["gpu_memory_cap_mib"] + GPU_HEADROOM_MIB
    folder = probe_root / probe_label
    used = folder / "USED_BY.json"
    if used.exists():
        ex.refuse("probe", "probe already used by another action")
    record, summary, inspection = guarded(ex, "probe", lambda: check_probe(folder, probe_label, gpu_needed))
    guarded(ex, "probe_claim", lambda: new_file(used, canonical({"entry": plan["entry"], "at_utc": now().isoformat(),
                                                                 "out": str(ex.out)})))
    ex.note("probe", "OK", label=probe_label, summary=summary, inspection=inspection)

    policy, policy_sha = c.read_policy(policy_path)
    if [k for k, v in policy.items() if isinstance(v, dict) and v.get("execution_forbidden") is False] or \
            [k for k, v in policy.items() if isinstance(v, dict) and v.get("remote_occupancy") in c.ACTIVE]:
        ex.refuse("policy_precheck", "an action is open or an occupancy is active")
    if plan["entry"] in policy:
        ex.refuse("policy_precheck", "entry already present in the policy")
    guarded(ex, "policy_precheck", lambda: (c.conflict(policy, plan), c.dependencies(policy, plan)))
    ex.note("policy_precheck", "OK", policy_sha256=policy_sha)

    if not ex.step("rasdial", ["rasdial"], timeout=60):
        ex.refuse("vpn", "rasdial did not complete")
    stdout = ex.log[-1]["stdout"].replace("\r\n", "\n")
    if re.search(r"(?m)^\s*NEWSLAB442\s*$", stdout) is None:
        ex.refuse("vpn", "NEWSLAB442 is not connected")
    vpn_raw = canonical({"argv": ["rasdial"], "exit_code": 0, "method_sha256": c.VPN_METHOD_SHA,
                         "observed_at_utc": now().replace(microsecond=0).isoformat(), "require_escalated": True,
                         "stdout": stdout})
    new_file(ex.out / "VPN_EVIDENCE_V1.json", vpn_raw)

    texts = json.loads((ctx["bindings"] / "APPROVAL_TEXTS.json").read_bytes())
    r1 = texts["r1_template"].format(label=probe_label, finished=record["finished_at_utc"],
                                     stdout=record["stdout_sha256"], inspection=inspection["sha256"])
    clock = guarded(ex, "clock", lambda: c.json_pin(CLOCK, canonical_required=False))
    offset = clock["server_clock_offset_seconds"]
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    required = c.action_seconds(plan) + margin
    if plan["action"] == "task-launch":
        server_expiry = utc(c.task_config(plan)[2]["expires_at"]) + timedelta(seconds=margin)
    else:
        server_expiry = (now() + timedelta(seconds=offset + required + UPLOAD_SLACK)).replace(microsecond=0)
    local_expiry = server_expiry - timedelta(seconds=offset)
    approval = {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "entry": plan["entry"], "action": plan["action"],
        "attempt_number": 1, "plan_sha256": plan_pin["sha256"], "request_document_sha256": request_pin["sha256"],
        "review_status": "PASS", "review_response": review, "user_approval_verbatim": texts[action] + " " + r1,
        "occupancy_window_id": c.HOLD, "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": local_expiry.isoformat(), "server_expires_at": server_expiry.isoformat(),
        "vpn_evidence": {"path": str((ex.out / "VPN_EVIDENCE_V1.json").resolve()), "sha256": digest(vpn_raw)},
        "clock_measurement": CLOCK, c.QUIET: max(60, -(-required // 60)),
        c.RUNNING: False, c.GPU_QUIET: False, **{field: None for field in c.COEXISTENCE}}
    new_file(ex.out / "APPROVAL_V1.json", canonical(approval))
    approval_pin = pin(ex.out / "APPROVAL_V1.json")
    cutoff = guarded(ex, "approval_precheck", lambda: c.validate_approval(
        c.json_pin(approval_pin), plan, plan_pin["sha256"], request_pin["sha256"], at_open=True))
    ex.note("approval_precheck", "OK", approval=approval_pin, server_cutoff=cutoff.isoformat())
    new_file(ex.out / "APPROVAL_BASIS_V1.json", canonical({
        "delegation_record": pin(HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md"),
        "probe": pin(folder / "PROBE.json"), "probe_stdout": pin(folder / "stdout.txt"), "inspection": inspection,
        "probe_summary": summary, "policy_sha256_before": policy_sha, "bindings_texts": pin(ctx["bindings"] /
                                                                                         "APPROVAL_TEXTS.json")}))
    ctx.update(common=["--policy", str(policy_path), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]],
               expected_sha=policy_sha, approval_pin=approval_pin)
    if gate_step(ex, ctx, "init", lambda: ["--request", request_pin["path"],
                                           "--request-sha256", request_pin["sha256"]]) != "OK":
        ex.refuse("init", "gate init failed")
    state = gate_step(ex, ctx, "open", lambda: ["--approval", approval_pin["path"],
                                                "--approval-sha256", approval_pin["sha256"]])
    if state == "AUDIT_MISMATCH":
        # the open subprocess succeeded but its audit does not chain: re-lock without invoking the runner; the
        # gate's own close checks still decide, from the current policy bytes
        ctx["expected_sha"] = c.read_policy(policy_path)[1]
        opened = ex.out / "POLICY_OPEN_AUDIT_V1.json"
        gate_step(ex, ctx, "close", lambda: ["--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                                             "--execution-started", "no"])
    if state != "OK":
        ex.refuse("open", "gate open failed (%s); the runner was not invoked" % state)


def gate_step(ex, ctx, mode, extra):
    """One gate subprocess whose before-SHA is the last audited after-SHA; its audit must match the policy.

    Returns OK, FAILED (the subprocess did not exit 0 or could not be built) or AUDIT_MISMATCH (it exited 0 but
    its audit does not chain to the policy bytes)."""
    audit = ex.out / ("POLICY_%s_AUDIT_V1.json" % mode.upper().replace("-", "_"))
    try:
        argv = [PYTHON, "-I", "-B", str(GATE), mode, *ctx["common"], "--before-sha256", ctx["expected_sha"],
                "--audit", str(audit), *extra()]
    except Exception as exc:  # noqa: BLE001
        ex.note(mode, "LOCAL_ERROR", error="%s: %s" % (type(exc).__name__, str(exc)[:500]))
        return "FAILED"
    if not ex.step(mode, argv, timeout=GATE_TIMEOUT):
        return "FAILED"
    try:
        record = json.loads(audit.read_bytes())
        current = c.read_policy(ctx["policy_path"])[1]
        good = (record["mode"] == mode and record["policy_sha256_before"] == ctx["expected_sha"]
                and record["policy_sha256_after"] == current and record["target_entry"] == ctx["plan"]["entry"])
    except Exception as exc:  # noqa: BLE001
        ex.note(mode + "_audit", "LOCAL_ERROR", error="%s: %s" % (type(exc).__name__, str(exc)[:500]))
        return "AUDIT_MISMATCH"
    if not good:
        ex.note(mode + "_audit", "REFUSED", error="audit does not chain to the policy bytes")
        return "AUDIT_MISMATCH"
    ctx["expected_sha"] = current
    ex.note(mode + "_audit", "OK", policy_sha256_after=current)
    return "OK"


def finalize(ex, ctx):
    plan, plan_pin, policy_path = ctx["plan"], ctx["plan_pin"], ctx["policy_path"]
    record = c.record_path(plan, plan_pin, policy_path)
    started = record.is_dir()
    opened = ex.out / "POLICY_OPEN_AUDIT_V1.json"
    if gate_step(ex, ctx, "close", lambda: ["--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                                            "--execution-started", "yes" if started else "no"]) != "OK":
        ex.refuse("close", "gate close failed or did not chain; record-result not attempted")
    if gate_step(ex, ctx, "record-result", lambda: []) != "OK":
        ex.refuse("record-result", "gate record-result failed or did not chain")
    entry = c.read_policy(policy_path)[0][plan["entry"]]
    summary_path = record / "SUMMARY.json"
    summary = json.loads(summary_path.read_bytes()) if summary_path.is_file() else {}
    report = {"entry": entry, "record": str(record), "summary_status": summary.get("status"),
              "policy_sha256_after": ctx["expected_sha"]}
    checks = {
        "status": entry.get("status") == ctx["expected"],
        "summary": summary_path.is_file() and entry.get("result_summary_sha256") == c.sha(summary_path)
        and summary.get("status") == ctx["expected"],
        "occupancy": plan["action"] != "task-launch" or entry.get("remote_occupancy") == "LAUNCHED",
        "locked": entry.get("execution_forbidden") is True and entry.get("hold_released_by_gate") is False,
    }
    ex.note("final_check", "OK" if all(checks.values()) else "REFUSED", checks=checks)
    return ex.finish(entry.get("status"), ctx["expected"], final_check="PASS" if all(checks.values()) else "FAIL",
                     runner_invoked=True, **report)


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
