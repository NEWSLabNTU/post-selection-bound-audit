"""Execute one delegated v20 action (upload or raw launch) on the live policy (v5).

Sequence, each step recorded in STEPS.json as it happens:
  1. prechecks, all local and read-only: the binding review (first non-empty line VERDICT: PASS, no other verdict line,
     and its sibling REQUEST_RECORD.json lists this executor and this action's request document with their current
     SHA-256); this action's own read-only probe (v2 record of the exact command, stdout bytes, conservative
     same-account/GPU reading, Claude's recorded inspection), claimed for this action; live policy has no open entry or
     active occupancy, does not contain the entry, and passes the chain's conflict and dependency rules; no-argument
     rasdial shows NEWSLAB442; the approval is built from the bindings and the clock record and passes the chain's own
     validate_approval;
  2. gate init, then gate open; each gate step's before-SHA is the previous audit's after-SHA and each audit is checked;
  3. one runner invocation;
  4. finalization, entered whenever gate open was attempted, whatever happened after that (a failed or uncertain open,
     a refusal before the runner, any runner outcome, a local exception, or any BaseException such as
     KeyboardInterrupt or SystemExit, which is recorded and re-raised only after finalization): the policy entry is read; if it is OPEN_ONCE
     (open committed) the gate close is attempted, with --execution-started from the attempt's record directory, then
     record-result if close succeeded; if open did not commit (LOCKED_NOT_STARTED) nothing is closed; any other or
     unreadable state is recorded as unresolved;
  5. final check: expected status (PASS / LAUNCHED), for the launch remote_occupancy LAUNCHED, the policy's result
     summary SHA equal to the attempt's SUMMARY.json, locked and hold kept.
Time-dependent preconditions are rechecked immediately before the action they guard: the probe must have at least
180 s of its 15-minute life left before init, 120 s before open and must still be valid before the runner (a refusal
after open goes through finalization, so the gate is re-locked without invoking the runner); approval expiry, VPN and
clock ages are enforced by the gate at open and by the runner before SSH.
Exit 0 only if every recorded step exited 0, every record write succeeded (including the last STEPS.json write and the
method record) and the final check passed; the success value is decided after all writes and the printed/recorded
wrapper_success always equals the exit status. Recording never raises (a failed STEPS.json write is kept in memory and
fails the wrapper). Nothing is retried, cleaned up or
reconnected; a wrapper failure never edits a recorded remote outcome. The output directory is created exclusively
first, so a second invocation for the same entry stops before any process or policy access.

usage: python -I -B execute_delegated_action_v5.py {upload|raw_launch} <review dir>/RESPONSE_TEXT.md <probe_label>
(the review directory also holds the REQUEST_RECORD.json manifest of the reviewed files)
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

BINDINGS = HERE / "BINDINGS_V4"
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
PROBE_LEFT = {"before_init": 180, "before_open": 120, "before_runner": 0}
UPLOAD_SLACK = 300
GATE_TIMEOUT = 300
RUNNER_EXTRA = 900  # beyond the runner's own transport wall, which ends SSH itself
GPU_HEADROOM_MIB = 2048  # the remote start rule: free >= cap + 2048 MiB
VERDICT_LINE = re.compile(r"^[\s*_`#>\-]*verdict[\s*_`]*[:：]", re.IGNORECASE)  # any line stating a verdict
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
    """A recorded refusal: the sequence ends here (finalization still runs if open was attempted)."""


def utcnow():
    """The executor's clock for freshness checks (one place, so tests can advance it)."""
    return now()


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


def error_text(exc):
    return "%s: %s" % (type(exc).__name__, str(exc)[:800])


class Executor:
    def __init__(self, out, process):
        self.out, self.process, self.log, self.write_errors = out, process, [], []

    def _write_steps(self, raw):
        (self.out / "STEPS.json").write_text(raw, encoding="utf-8")

    def persist(self):
        """Never raises: a failed write is kept in memory, recorded in the method record, and fails the wrapper."""
        try:
            self._write_steps(json.dumps(self.log, indent=1, ensure_ascii=False, default=str) + "\n")
        except Exception as exc:  # noqa: BLE001
            self.write_errors.append({"after_step": self.log[-1]["step"] if self.log else None,
                                      "error": error_text(exc), "at_utc": now().isoformat()})

    def step(self, label, argv, timeout):
        """One subprocess step, always recorded; returns True only for exit 0. Raises only a recorded BaseException."""
        entry = {"step": label, "argv": [str(item) for item in argv], "timeout_seconds": timeout,
                 "started_at_utc": now().isoformat()}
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
            entry.update(outcome="LOCAL_ERROR", exit=None, error=error_text(exc))
        except BaseException as exc:  # KeyboardInterrupt / SystemExit: recorded, then re-raised to main()
            entry.update(outcome="INTERRUPTED", exit=None, error=error_text(exc),
                         finished_at_utc=now().isoformat())
            self.log.append(entry)
            self.persist()
            raise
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

    def _write_method(self, raw):
        (self.out / "METHOD_RECORD_V1.json").write_text(raw, encoding="utf-8")

    def finish(self, status, expected, **extra):
        """Write the last STEPS.json first, then decide success from everything, then write the method record; a
        failed method-record write turns the result into failure in the printed record and the exit status alike."""
        self.persist()
        ok = (status == expected and bool(self.log) and all(row.get("exit") == 0 for row in self.log)
              and extra.get("final_check") == "PASS" and not self.write_errors)
        method = {"status": status, "expected_status": expected, "wrapper_success": ok,
                  "runner_invocations": sum(1 for row in self.log if row["step"] == "runner"),
                  "retry": False, "cleanup": False, "reconnect": False,
                  "steps": [(row["step"], row.get("outcome"), row.get("exit")) for row in self.log],
                  "record_write_errors": list(self.write_errors), "finished_at_utc": now().isoformat(), **extra}
        # an interrupt that lands on the close subprocess itself is honoured, not retried: say so plainly
        state = extra.get("gate_state")
        method["gate_left_open"] = isinstance(state, dict) and state.get("status") == "OPEN_ONCE"
        try:
            method["executor"] = pin(__file__)
        except Exception as exc:  # noqa: BLE001
            method["executor"] = error_text(exc)
        try:
            self._write_method(json.dumps(method, indent=1, ensure_ascii=False, default=str) + "\n")
        except Exception as exc:  # noqa: BLE001
            ok = False
            method.update(wrapper_success=False, method_record_write_error=error_text(exc))
        print(json.dumps(method, indent=1, ensure_ascii=False, default=str)[:4000])
        return 0 if ok else 2


def check_review(path, required):
    """The binding review must PASS by its required first line and be the review of these exact files."""
    path = Path(path).resolve()
    lines = path.read_bytes().decode("utf-8", "strict").splitlines()
    filled = [line.strip() for line in lines if line.strip()]
    verdicts = [line for line in lines if VERDICT_LINE.match(line)]
    if not filled or filled[0].strip("*").strip() != "VERDICT: PASS" or len(verdicts) != 1:
        raise ValueError("the first non-empty line must be VERDICT: PASS and no other verdict line may appear")
    record = json.loads((path.parent / "REQUEST_RECORD.json").read_bytes())
    files = record["files"]
    missing = [str(p) for p, sha in required.items() if files.get(str(p)) != sha]
    if missing:
        raise ValueError("the review's request record does not cover the current bytes of: %s" % missing)
    return {"path": str(path), "sha256": c.sha(path), "request_record": pin(path.parent / "REQUEST_RECORD.json")}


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
    summary = parse_probe(stdout_raw.decode("utf-8", "strict"), gpu_needed_mib=gpu_needed_mib)
    inspection_path = folder / "INSPECTION.json"
    inspection = json.loads(inspection_path.read_bytes())
    if not (inspection.get("probe_label") == label and inspection.get("stdout_sha256") == record["stdout_sha256"]
            and inspection.get("verdict") == "CLEAR" and str(inspection.get("inspected_by", "")).strip()):
        raise ValueError("Claude's recorded inspection is missing, not CLEAR, or for other bytes")
    return record, utc(record["finished_at_utc"]), summary, pin(inspection_path)


def fresh(ex, ctx, point):
    """Refuse unless the probe still has PROBE_LEFT[point] seconds of its PROBE_MAX_AGE life left."""
    age = (utcnow() - ctx["probe_finished"]).total_seconds()
    left = PROBE_MAX_AGE - age
    if not (age >= 0 and left > PROBE_LEFT[point]):
        ex.refuse("probe_fresh_" + point, "probe age %.0f s leaves %.0f s, need more than %d s"
                  % (age, left, PROBE_LEFT[point]))
    ex.note("probe_fresh_" + point, "OK", probe_age_seconds=round(age, 1))


def main(action, review_path, probe_label, *, policy_path=None, process=subprocess.run, out_root=None,
         bindings=None, probe_root=None):
    plan_name, request_name, expected = ACTIONS[action]
    policy_path = Path(policy_path or c.LIVE_POLICY).resolve()
    live = policy_path == c.LIVE_POLICY.resolve()
    bindings, probe_root = Path(bindings or BINDINGS).resolve(), Path(probe_root or PROBES).resolve()
    plan_pin, request_pin = pin(bindings / plan_name), pin(bindings / request_name)
    plan = c.load_plan(plan_pin)
    record = c.record_path(plan, plan_pin, policy_path)  # computed before any action, so finalization cannot fail on it
    out = Path(out_root or HERE / "EXECUTION_V5") / plan["entry"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.mkdir(exist_ok=False)  # exclusive: a second invocation stops here, before any process or policy access
    ex = Executor(out, process)
    ctx = {"plan": plan, "plan_pin": plan_pin, "request_pin": request_pin, "policy_path": policy_path,
           "live": live, "bindings": bindings, "action": action, "expected": expected, "record": record,
           "open_attempted": False, "runner_invoked": False,
           "common": ["--policy", str(policy_path), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]]}
    stop, interrupt, code = None, None, 2
    try:
        prepare(ex, ctx, review_path, probe_root, probe_label)
        open_and_run(ex, ctx)
    except Stop as exc:
        stop = str(exc)
    except Exception as exc:  # noqa: BLE001  (an unexpected local error is recorded, never silently raised)
        ex.note("unexpected", "LOCAL_ERROR", error=error_text(exc))
        stop = "LOCAL_ERROR: " + error_text(exc)
    except BaseException as exc:  # KeyboardInterrupt / SystemExit: finalize first, re-raise at the end
        interrupt = exc
        ex.note("interrupted", "INTERRUPTED", error=error_text(exc))
        stop = "INTERRUPTED: " + error_text(exc)
    try:
        if not ctx["open_attempted"]:
            code = ex.finish("STOPPED", expected, stop=stop, open_attempted=False, runner_invoked=False,
                             interrupted=interrupt is not None, gate_state=observe(ctx))
        else:
            code = finalize(ex, ctx, stop, interrupted=interrupt is not None)
    except Stop as exc:
        code = ex.finish("STOPPED", expected, stop=stop, finalization_stop=str(exc), open_attempted=True,
                         runner_invoked=ctx["runner_invoked"], interrupted=interrupt is not None,
                         gate_state=observe(ctx))
    except Exception as exc:  # noqa: BLE001
        ex.note("unexpected_finalization", "LOCAL_ERROR", error=error_text(exc))
        code = ex.finish("LOCAL_ERROR", expected, stop=stop, finalization_stop=error_text(exc), open_attempted=True,
                         runner_invoked=ctx["runner_invoked"], interrupted=interrupt is not None,
                         gate_state=observe(ctx))
    except BaseException as exc:  # a second interrupt during finalization: record it; no step is retried
        ex.note("interrupted_finalization", "INTERRUPTED", error=error_text(exc))
        ex.finish("INTERRUPTED", expected, stop=stop, finalization_stop="INTERRUPTED: " + error_text(exc),
                  open_attempted=ctx["open_attempted"], runner_invoked=ctx["runner_invoked"], interrupted=True,
                  gate_state=observe(ctx))
        interrupt = interrupt or exc
    if interrupt is not None:
        raise interrupt  # interrupt semantics kept, after finalization and the method record
    return code


def observe(ctx):
    """Read-only view of this entry in the policy for the record; never raises."""
    try:
        row = c.read_policy(ctx["policy_path"])[0].get(ctx["plan"]["entry"])
        if row is None:
            return {"entry_present": False}
        return {key: row.get(key) for key in ("status", "execution_forbidden", "attempts_started", "remote_occupancy",
                                              "completed_action", "active_action")}
    except Exception as exc:  # noqa: BLE001
        return {"unreadable": error_text(exc)}


def guarded(ex, label, call):
    try:
        return call()
    except (ValueError, KeyError, TypeError, OSError, AttributeError, StopIteration) as exc:
        ex.refuse(label, error_text(exc))


def prepare(ex, ctx, review_path, probe_root, probe_label):
    plan, plan_pin, request_pin, policy_path = ctx["plan"], ctx["plan_pin"], ctx["request_pin"], ctx["policy_path"]
    action = ctx["action"]
    if ctx["live"] and (probe_root != PROBES.resolve() or probe_label.upper().startswith("TEST")):
        ex.refuse("probe", "the live policy accepts only real probes under SERVER_PROBES")
    review = guarded(ex, "review", lambda: check_review(review_path, {
        str(Path(__file__).resolve()): c.sha(__file__), request_pin["path"]: request_pin["sha256"]}))
    ex.note("review", "OK", review=review)
    gpu_needed = None
    if plan["action"] == "task-launch":
        gpu_needed = c.task_config(plan)[1]["limits"]["gpu_memory_cap_mib"] + GPU_HEADROOM_MIB
    folder = probe_root / probe_label
    used = folder / "USED_BY.json"
    if used.exists():
        ex.refuse("probe", "probe already used by another action")
    record, finished, summary, inspection = guarded(ex, "probe", lambda: check_probe(folder, probe_label, gpu_needed))
    ctx["probe_finished"] = finished
    fresh(ex, ctx, "before_init")
    guarded(ex, "probe_claim", lambda: new_file(used, canonical({"entry": plan["entry"], "at_utc": now().isoformat(),
                                                                 "out": str(ex.out)})))
    ex.note("probe", "OK", probe_label=probe_label, summary=summary, inspection=inspection)

    policy, policy_sha = guarded(ex, "policy_precheck", lambda: c.read_policy(policy_path))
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
    guarded(ex, "vpn", lambda: new_file(ex.out / "VPN_EVIDENCE_V1.json", vpn_raw))

    texts = guarded(ex, "approval", lambda: json.loads((ctx["bindings"] / "APPROVAL_TEXTS.json").read_bytes()))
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
        "review_status": "PASS", "review_response": {"path": review["path"], "sha256": review["sha256"]},
        "user_approval_verbatim": texts[action] + " " + r1,
        "occupancy_window_id": c.HOLD, "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": local_expiry.isoformat(), "server_expires_at": server_expiry.isoformat(),
        "vpn_evidence": {"path": str((ex.out / "VPN_EVIDENCE_V1.json").resolve()), "sha256": digest(vpn_raw)},
        "clock_measurement": CLOCK, c.QUIET: max(60, -(-required // 60)),
        c.RUNNING: False, c.GPU_QUIET: False, **{field: None for field in c.COEXISTENCE}}
    guarded(ex, "approval", lambda: new_file(ex.out / "APPROVAL_V1.json", canonical(approval)))
    approval_pin = pin(ex.out / "APPROVAL_V1.json")
    cutoff = guarded(ex, "approval_precheck", lambda: c.validate_approval(
        c.json_pin(approval_pin), plan, plan_pin["sha256"], request_pin["sha256"], at_open=True))
    ex.note("approval_precheck", "OK", approval=approval_pin, server_cutoff=cutoff.isoformat())
    guarded(ex, "approval", lambda: new_file(ex.out / "APPROVAL_BASIS_V1.json", canonical({
        "delegation_record": pin(HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md"),
        "probe": pin(folder / "PROBE.json"), "probe_stdout": pin(folder / "stdout.txt"), "inspection": inspection,
        "probe_summary": summary, "policy_sha256_before": policy_sha, "review": review,
        "bindings_texts": pin(ctx["bindings"] / "APPROVAL_TEXTS.json")})))
    ctx.update(expected_sha=policy_sha, approval_pin=approval_pin)
    fresh(ex, ctx, "before_init")
    if gate_step(ex, ctx, "init", lambda: ["--request", request_pin["path"],
                                           "--request-sha256", request_pin["sha256"]]) != "OK":
        ex.refuse("init", "gate init failed or did not chain; open not attempted")


def open_and_run(ex, ctx):
    approval_pin = ctx["approval_pin"]
    fresh(ex, ctx, "before_open")
    ctx["open_attempted"] = True  # from here on finalization runs, whatever happens
    state = gate_step(ex, ctx, "open", lambda: ["--approval", approval_pin["path"],
                                                "--approval-sha256", approval_pin["sha256"]])
    if state != "OK":
        ex.refuse("open", "gate open %s; the runner was not invoked" % state)
    fresh(ex, ctx, "before_runner")
    plan = ctx["plan"]
    wall = c.action_seconds(plan) if plan["action"] == "upload" else c.transport_seconds(plan) + 45
    ctx["runner_invoked"] = True
    ex.step("runner", [PYTHON, "-I", "-B", str(RUNNER), *ctx["common"]], timeout=wall + RUNNER_EXTRA)


def gate_step(ex, ctx, mode, extra, before=None):
    """One gate subprocess whose before-SHA is the last audited after-SHA (or `before`); its audit must match the
    policy bytes. Returns OK, FAILED (did not exit 0, or could not be built) or AUDIT_MISMATCH (exited 0, audit does
    not chain). The caller decides the next step from the policy itself, never from this value alone."""
    audit = ex.out / ("POLICY_%s_AUDIT_V1.json" % mode.upper().replace("-", "_"))
    try:
        argv = [PYTHON, "-I", "-B", str(GATE), mode, *ctx["common"], "--before-sha256", before or ctx["expected_sha"],
                "--audit", str(audit), *extra()]
    except Exception as exc:  # noqa: BLE001
        ex.note(mode, "LOCAL_ERROR", error=error_text(exc), observed=observe(ctx))
        return "FAILED"
    if not ex.step(mode, argv, timeout=GATE_TIMEOUT):
        ex.note(mode + "_observed", "FAILED_STEP", observed=observe(ctx))
        return "FAILED"
    try:
        record = json.loads(audit.read_bytes())
        current = c.read_policy(ctx["policy_path"])[1]
        good = (record["mode"] == mode and record["policy_sha256_before"] == argv[argv.index("--before-sha256") + 1]
                and record["policy_sha256_after"] == current and record["target_entry"] == ctx["plan"]["entry"])
    except Exception as exc:  # noqa: BLE001
        ex.note(mode + "_audit", "LOCAL_ERROR", error=error_text(exc), observed=observe(ctx))
        return "AUDIT_MISMATCH"
    if not good:
        ex.note(mode + "_audit", "REFUSED", error="audit does not chain to the policy bytes", observed=observe(ctx))
        return "AUDIT_MISMATCH"
    ctx["expected_sha"] = current
    ex.note(mode + "_audit", "OK", policy_sha256_after=current)
    return "OK"


def finalize(ex, ctx, stop, *, interrupted=False):
    """Entered whenever open was attempted. Decides from the policy entry, not from exit codes."""
    plan, policy_path, record = ctx["plan"], ctx["policy_path"], ctx["record"]
    state = observe(ctx)
    ex.note("relock_observed", "OK" if state.get("status") in {"OPEN_ONCE", "LOCKED_NOT_STARTED"} else "UNRESOLVED",
            observed=state)
    if state.get("status") == "LOCKED_NOT_STARTED":
        return ex.finish("STOPPED", ctx["expected"], stop=stop, open_attempted=True, open_committed=False,
                         runner_invoked=ctx["runner_invoked"], interrupted=interrupted, gate_state=state)
    if state.get("status") != "OPEN_ONCE":
        ex.refuse("relock", "entry neither open nor unopened after an open attempt; state left unresolved")
    started = record.is_dir()
    opened = ex.out / "POLICY_OPEN_AUDIT_V1.json"
    # close binds itself to the audited open (the gate checks the open audit's after-SHA against the policy), so its
    # before-SHA is the current policy, also after an open that committed but failed or did not chain
    current = guarded(ex, "close", lambda: c.read_policy(policy_path)[1])
    if gate_step(ex, ctx, "close", lambda: ["--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                                            "--execution-started", "yes" if started else "no"], before=current) != "OK":
        ex.refuse("close", "gate close failed or did not chain; record-result not attempted")
    if gate_step(ex, ctx, "record-result", lambda: []) != "OK":
        ex.refuse("record-result", "gate record-result failed or did not chain")
    entry = c.read_policy(policy_path)[0][plan["entry"]]
    summary_path = record / "SUMMARY.json"
    summary = json.loads(summary_path.read_bytes()) if summary_path.is_file() else {}
    checks = {
        "runner_invoked": ctx["runner_invoked"],
        "status": entry.get("status") == ctx["expected"],
        "summary": summary_path.is_file() and entry.get("result_summary_sha256") == c.sha(summary_path)
        and summary.get("status") == ctx["expected"],
        "occupancy": plan["action"] != "task-launch" or entry.get("remote_occupancy") == "LAUNCHED",
        "locked": entry.get("execution_forbidden") is True and entry.get("hold_released_by_gate") is False,
    }
    passed = stop is None and all(checks.values())
    ex.note("final_check", "OK" if passed else "REFUSED", checks=checks, earlier_stop=stop)
    return ex.finish(entry.get("status"), ctx["expected"], final_check="PASS" if passed else "FAIL", stop=stop,
                     open_attempted=True, open_committed=True, runner_invoked=ctx["runner_invoked"],
                     interrupted=interrupted, entry=entry, record=str(record), summary_status=summary.get("status"),
                     policy_sha256_after=ctx["expected_sha"], gate_state=observe(ctx))


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
