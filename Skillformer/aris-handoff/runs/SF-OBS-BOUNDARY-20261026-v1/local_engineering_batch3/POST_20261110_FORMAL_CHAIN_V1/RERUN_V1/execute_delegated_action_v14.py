"""Execute one delegated v23 action (diagnostic batch upload, launch or readback) on the live policy (v13).

v13 (2026-11-08 diagnostic batch; derived from v12 by derive_executor_v13.py, every change listed there):
- the gate and runner are the chain v23 entries (a4_action_gate_v23.py / a4_action_runner_v23.py beside this file);
  v23 carries the coexistence rule itself, so the v21 coexistence module is not used;
- the actions are the diagnostic batch's upload, launch and readback from BINDINGS_V1 beside this file;
- other-mainline processes never stop an action and may hold the GPU (user, 2026-11-09: "我再重新重申一遍，后续所有的
  任务只要不kill另一主线的进程就行，这几天另一主线上只有一个进程。我们这边可以挤占资源，不kill就行。"). A same-account
  process belongs to the other mainline when its command line contains OTHER_MAINLINE_ROOT. The approval then binds
  POST_20261108_CL107_COEXISTENCE/OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json with its sibling reply. Same-account
  processes that are neither ours, nor listed in ALLOWED, nor other-mainline still stop the action for a human
  decision (they may be ours). Nothing of the other mainline is ever signalled;
- the launch needs no free GPU memory at probe time: the batch is admitted run by run on the server (stage v17
  admission control) and the launch itself starts no training;
- the launch's server expiry is the 18 runs' shared authorization expiry plus the margin.

v12 (Codex review 11): `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed` is no longer
filled by the executor. It comes from the user's own confirmation for this action, QUIET_CONFIRMATION.json in the
bindings (bound by the review): the question and answer verbatim, the window start and its length in minutes. At
approval time the remaining window is floor(minutes - elapsed); it must be at least max(60, ceil(action window /
60)), the same requirement v20 applies, or the run stops before init. The field is set to that remaining value and
the approval text adds the quiet-window sentence. The probe (current processes), the CL107 decision (running
alongside the existing job) and this confirmation (no new preflight or launch) each support their own condition.

v11 (user decision 2026-11-08 ~17:35, CL107 runs on the GPU for days): the gate and runner run through the v21
entries (a4_action_gate_v21.py / a4_action_runner_v21.py with a4_action_coexist_v21.py), which keep every v20 chain
file byte for byte and accept a running other-mainline GPU job only for the readback, bound to the user's
coexistence decision and the reply (BINDINGS_V10). For the readback the probe may also show exactly the processes
listed in COEXISTENCE_PROCESSES.json, each within its maximum count, and those processes may hold the GPU. The
approval states what the probe saw: with CL107 present, other_mainline_server_action_running and
other_mainline_gpu_job_or_waiter_running are true and the coexistence fields bind the decision; without it both
are false and the fields are null (the v20 path). The review must also cover the three v21 files and the three
coexistence files. Upload and launch are unchanged (no allow-list, the v20 GPU rule).

v10 (Codex review 9): one init per entry, ever. After every precheck has passed and immediately before the first init,
the run creates INIT_CLAIM.json exclusively in the entry's attempt parent directory (record_path(plan).parent, fixed by
the v20 chain, so it does not depend on this executor's version or output root). The claim is kept whatever init does
(committed, refused, failed before committing, interrupted). An existing claim refuses a run before it claims its probe
and VPN inputs and before any gate step; the exclusive create also refuses a concurrent run that passed the prechecks at
the same time. So two interleaved runs cannot both reach init, and an init that failed before committing cannot be tried
again with new inputs. A refusal before the claim still leaves nothing behind.

v9 (Codex review 8): every invocation writes its records to a new exclusive run directory
<out>/<entry>/R<utc to ms>_<random>/ (kept short: Windows paths here are limited to 260 characters), so a refusal
before any gate step (for example a probe that still sees the task running) never blocks a later invocation.
After any gate step, the state recorded is read from the policy for every entry that step writes: for the
readback also the target entry (target_state in every method record) and, once reconcile was invoked, a
reconcile_state of NOT_COMMITTED, COMMITTED_RELEASED, COMMITTED_RUNNING_BY_READBACK or UNVERIFIABLE, decided
from the reconcile audit and the current policy bytes, never from the exit status.

v8 adds the raw readback: the clock record is an input (a passing entry of the existing clock tool, bound
policy entry -> SUMMARY.json -> clock_measurement.json); the policy precheck lets exactly the readback's own
target hold an active occupancy; after READBACK_PASS the gate's reconcile runs once; the readback final check
requires the target released with terminal_by_readback naming this readback and a terminal outcome.

Sequence, each step recorded in STEPS.json as it happens:
  1. prechecks, all local and read-only:
     - the binding review: first non-empty line (ignoring surrounding * and spaces) is VERDICT: PASS, no other line states
       a verdict, and its sibling REQUEST_RECORD.json lists, with their current SHA-256, this executor, the action's
       request document, the action's plan file and APPROVAL_TEXTS.json; the approval texts are then parsed from the very
       bytes that were compared;
     - this action's own read-only probe (v2 record of the exact command, stdout bytes, conservative same-account/GPU
       reading, Claude's recorded inspection), claimed for this action;
     - this action's own VPN check, done literally by the user's method: one escalated call whose whole command is the
       bare `rasdial`, recorded before and after by vpn_record_v2.py (never escalated). The check is bound to that one
       call: BEGIN.json, METHOD_RECORD.json, stdout.txt and VPN_EVIDENCE_V1.json must agree (same label and start time;
       the evidence time equals the start time floored to the second; finish within the recorder's span; the stdout
       bytes decoded as UTF-8 equal the record text and the evidence text; NEWSLAB442 present); claimed for this action;
     - both input labels are plain names and their directories lie directly under their roots;
     - live policy has no open entry, no active occupancy except (for the readback) exactly its own target, does not
       contain the entry, and passes the chain's conflict and dependency rules;
     - the clock record named by the clock label: the policy entry of that label is a recorded PASS of the existing
       clock tool bound to its directory, its SUMMARY.json has the recorded SHA, and clock_measurement.json equals the
       summary's result;
     - the approval, built from the bindings, the VPN evidence and the clock record, passes the chain's validate_approval;
  2. gate init, then gate open; each gate step's before-SHA is the previous audit's after-SHA and each audit is checked;
  3. one runner invocation;
  4. finalization, guaranteed by a `finally` once gate open has been attempted, whatever was raised (Stop, Exception or
     any BaseException such as KeyboardInterrupt or SystemExit, including one raised while recording another): the FIRST
     action is the gate close subprocess, preceded only by local reads (open audit present, its SHA, the current policy
     SHA, the record directory) during which interrupts are deferred, not obeyed; close is skipped only when no open audit
     exists (the policy writer writes the audit before the policy, so open cannot have committed). The gate's own close
     checks decide whether anything is closed. Only after close are observations recorded; record-result follows a
     successful close. Once the close subprocess has been invoked it is never invoked again; an interrupt during it is
     recorded with the observed gate state (open / closed / unknown) and re-raised;
  5. for the readback, after READBACK_PASS: the gate's reconcile, once (its audit names the target entry);
  6. final check: expected status (PASS / LAUNCHED / READBACK_PASS), the policy's result summary SHA equal to the
     attempt's SUMMARY.json, locked and hold kept; for the launch remote_occupancy LAUNCHED; for the readback the target
     released with terminal_by_readback naming this readback and an outcome in the chain's RELEASE_OUTCOMES.
Time-limited inputs are rechecked immediately before the action they guard: the probe (15 min) needs more than 180 s
left before init, 120 s before open and must be valid before the runner; the VPN evidence needs more than 120 s left of
the gate's 300 s at init, 60 s at open, and must be within the runner's 900 s.
Exit 0 only if every recorded step exited 0, every record write succeeded (including the last STEPS.json write and the
method record) and the final check passed; the success value is decided after all writes and the printed/recorded
wrapper_success always equals the exit status. An interrupt is re-raised after finalization and the method record.
Nothing is retried, cleaned up or reconnected; a wrapper failure never edits a recorded remote outcome. Each
invocation's records go to a new exclusive run directory and earlier runs' records are never touched.

v14 round 3 (2026-11-10): the probe's other-mainline rows are exactly coexistence_evidence_v2.attribute's rows (own
command line under its root, or a parent chain reaching such a row), the same attribution the coverage checks use.
v14 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): chain v24 (gate and
runner v24, common v24). Differences from v13:
- actions: upload, launch, readback1, readback2, readback3, each from the rerun's own bindings folder (given);
- the approval comes from RERUN_APPROVAL.json (the request Claude sent and the user's reply, verbatim, bound to the
  plan SHAs and to the per-action review), never from earlier delegation texts or templates;
- the window confirmation WINDOW_CONFIRMATION.json (v6 wording) replaces QUIET_CONFIRMATION.json;
- coexistence: P1 (unrecognised same-account process) kept from v13; P2 by coexistence_evidence_v2 (waiter
  evidence refuses for every other-mainline process; GPU work needs a listed job reply record); R1 is the user's
  window fact, RUNNING the probe fact;
- the probe, the VPN record and the clock measurement are each single use (USED_BY.json);
- a launch needs 10,240 MiB free at the probe, and its precheck recomputes amended_state_v1 on the current policy:
  same NEXT_ATTEMPT(R, k) and the same ledger view SHA as the approved manifest.
usage: python -I -B execute_delegated_action_v14.py {upload|launch|readback1|readback2|readback3}
       <review dir>/RESPONSE_TEXT.md --bindings <rerun bindings folder>
       <probe_label> <vpn_label> <clock_label>
"""
from __future__ import annotations

import json
import math
import os
import re
import secrets
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
DEPLOY = B3 / "POST_20261108_STABILIZED_DEPLOY_V1"
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402  (puts the v23 and deploy folders on the import path)
import amended_state_v1 as amended  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402
import readonly_server_probe_v2 as probe_tool  # noqa: E402
import vpn_record_v2 as vpn_tool  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, now  # noqa: E402

RERUN_APPROVAL = "RERUN_APPROVAL.json"
WINDOW_FILE = "WINDOW_CONFIRMATION.json"
COEXIST_DIR = B3 / "POST_20261108_CL107_COEXISTENCE"
DECISION_FILE, REPLY_FILE = "OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json", "OTHER_MAINLINE_REPLY_V1.md"
OTHER_MAINLINE_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1"
INIT_CLAIM = "INIT_CLAIM.json"
PROBES = DEPLOY / "SERVER_PROBES"
VPNS = vpn_tool.ROOT
PYTHON = r"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe"
GATE = HERE / "a4_action_gate_v24.py"
RUNNER = HERE / "a4_action_runner_v24.py"
CLOCKS = B3 / "CLOCK_GENERIC_V1"
ACTIONS = {"upload": ("UPLOAD_FINAL.json", "UPLOAD_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           **{"readback%d" % i: ("READBACK_R%d_FINAL.json" % i, "READBACK_R%d_REQUEST.md" % i, "READBACK_PASS")
              for i in (1, 2, 3)}}
PROBE_MAX_AGE = 900
PROBE_LEFT = {"before_init": 180, "before_open": 120, "before_runner": 0}
VPN_LIMITS = {"before_init": (300, 120), "before_open": (300, 60), "before_runner": (900, 0)}  # (gate limit, margin)
UPLOAD_SLACK = 300
GATE_TIMEOUT = 300
RUNNER_EXTRA = 900  # beyond the runner's own transport wall, which ends SSH itself
LOCAL_READ_TRIES = 3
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


def is_interrupt(exc):
    return isinstance(exc, BaseException) and not isinstance(exc, Exception)


class Executor:
    def __init__(self, out, process):
        self.out, self.process, self.log, self.write_errors = out, process, [], []

    def _write_steps(self, raw):
        (self.out / "STEPS.json").write_text(raw, encoding="utf-8")

    def _write_method(self, raw):
        (self.out / "METHOD_RECORD_V1.json").write_text(raw, encoding="utf-8")

    def persist(self):
        """Never raises an Exception: a failed write is kept in memory, recorded in the method record, and fails the
        wrapper."""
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
        except BaseException as exc:  # KeyboardInterrupt / SystemExit: recorded, then re-raised
            entry.update(outcome="INTERRUPTED", exit=None, error=error_text(exc), finished_at_utc=now().isoformat())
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

    def finish(self, status, expected, **extra):
        """Write the last STEPS.json first, then decide success from everything, then write the method record; a
        failed method-record write turns the result into failure in the printed record and the exit status alike."""
        self.persist()
        ok = (status == expected and bool(self.log) and all(row.get("exit") == 0 for row in self.log)
              and extra.get("final_check") == "PASS" and not self.write_errors)
        method = {"status": status, "expected_status": expected, "wrapper_success": ok,
                  # subprocess rows carry argv; refusal notes reuse the step name but are not invocations
                  "runner_invocations": sum(1 for row in self.log if row["step"] == "runner" and "argv" in row),
                  "close_invocations": sum(1 for row in self.log if row["step"] == "close" and "argv" in row),
                  "retry": False, "cleanup": False, "reconnect": False,
                  "steps": [(row["step"], row.get("outcome"), row.get("exit")) for row in self.log],
                  "record_write_errors": list(self.write_errors), "finished_at_utc": now().isoformat(), **extra}
        state = extra.get("gate_state")
        method["gate_left_open"] = ("UNKNOWN" if not isinstance(state, dict) or "unreadable" in state
                                    else state.get("status") == "OPEN_ONCE")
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


def check_review(path, required, request_pin):
    """The binding review must PASS by its required first line and be the review of these exact files, as listed in
    the review request record the user's approval pins (round 2 item 3)."""
    path = Path(path).resolve()
    if not c.review_passes(path.read_bytes()):
        raise ValueError("the first non-empty line must be VERDICT: PASS and no other verdict line may appear")
    if c.reviewed_request(path.read_bytes()) != request_pin["sha256"]:  # round 3 item 3: reviewer-originated binding
        raise ValueError("the review response names another request record than the one the approval pins")
    record = json.loads(c.read_pin(request_pin))
    files = record["files"]
    missing = [str(p) for p, sha in required.items() if files.get(str(p)) != sha]
    if missing:
        raise ValueError("the review's request record does not cover the current bytes of: %s" % missing)
    return {"path": str(path), "sha256": c.sha(path), "request_record": request_pin}


def parse_probe(stdout, *, gpu_needed_mib=None, coexist=None, own_root=None):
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
        rows.append({"pid": int(parts[0]), "ppid": int(parts[1]), "sid": int(parts[2]), "comm": parts[5],
                     "args": parts[6]})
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
    if own_root:  # a readback: the authorized target's own tree, by exact command lines and session (round 2 item 4)
        own |= c.target_tree(rows, own_root["identity"], own_root["spec_sha"], own_root["launch_sha"])
    # other-mainline processes (command line under its root) may run and hold the GPU; they are never signalled
    shared = [r for r in rows if r["pid"] not in own and coexist and OTHER_MAINLINE_ROOT in r["args"]]
    # round 3 review item 2: one shared attribution. The other mainline's processes are exactly the rows that
    # coexistence_evidence_v2.attribute assigns (own command line under its root, or a parent chain reaching such a
    # row); the coverage checks (waiter refusal, then GPU work needs a listed job) apply to the same rows
    if coexist:
        if c.coexist.OTHER_ROOT != OTHER_MAINLINE_ROOT:
            raise ValueError("coexistence root differs from the executor's other-mainline root")
        attributed = c.coexist.attribute([r for r in rows if r["pid"] not in own])
        shared = [r for r in rows if r["pid"] in attributed]
    others = [r for r in rows if r["pid"] not in own and r not in shared]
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
    shared_pids = {r["pid"] for r in shared}
    same = sorted({p["pid"] for p in apps} & ({r["pid"] for r in rows} - shared_pids - own))
    if same:
        raise ValueError("same-account process on the GPU: %s" % same)
    free = total - used
    if gpu_needed_mib is not None and free < gpu_needed_mib:
        raise ValueError("GPU free %d MiB below the remote start rule %d MiB" % (free, gpu_needed_mib))
    return {"rows": rows, "same_account_processes": len(rows), "allowed_others": [r["args"][:80] for r in others],
            "gpu_used_mib": used, "gpu_total_mib": total, "gpu_util_pct": util, "gpu_free_mib": free,
            "gpu_apps": apps, "gpu_needed_mib": gpu_needed_mib, "coexist_rows": len(shared),
            "coexist_gpu_mib": sum(p["used_mib"] for p in apps if p["pid"] in shared_pids)}


def check_probe(folder, label, gpu_needed_mib, coexist=None, own_root=None):
    record = json.loads((folder / "PROBE.json").read_bytes())
    stdout_raw = (folder / "stdout.txt").read_bytes()
    expected_argv = [str(item) for item in probe_tool.transport.ssh_argv(probe_tool.REMOTE)]
    if not (record.get("label") == label and record.get("outcome") == "COMPLETED" and record.get("exit_code") == 0
            and record.get("read_only") is True and record.get("connections") == 1 and record.get("retry") is False
            and record.get("argv") == expected_argv and record.get("stdout_sha256") == digest(stdout_raw)):
        raise ValueError("probe record is not a completed v2 probe of the exact command with matching stdout")
    summary = parse_probe(stdout_raw.decode("utf-8", "strict"), gpu_needed_mib=gpu_needed_mib, coexist=coexist,
                          own_root=own_root)
    inspection_path = folder / "INSPECTION.json"
    inspection = json.loads(inspection_path.read_bytes())
    if not (inspection.get("probe_label") == label and inspection.get("stdout_sha256") == record["stdout_sha256"]
            and inspection.get("verdict") == "CLEAR" and str(inspection.get("inspected_by", "")).strip()):
        raise ValueError("Claude's recorded inspection is missing, not CLEAR, or for other bytes")
    return record, utc(record["finished_at_utc"]), summary, pin(inspection_path)


def input_dir(root, label, kind):
    """An input directory: a plain-name label directly under its root (no path, no `..`, no absolute label)."""
    if not isinstance(label, str) or vpn_tool.LABEL.fullmatch(label) is None:
        raise ValueError("%s label must be a plain name matching %s" % (kind, vpn_tool.LABEL.pattern))
    base = Path(root).resolve()
    path = (base / label).resolve()
    if path.parent != base:
        raise ValueError("%s directory is not directly under its root" % kind)
    return path


def check_vpn(folder, label):
    """The user's VPN check done literally (one escalated bare rasdial), bound to that one call across its four files."""
    start = json.loads((folder / "BEGIN.json").read_bytes())
    record_raw = (folder / "METHOD_RECORD.json").read_bytes()
    record = json.loads(record_raw)
    stdout_raw = (folder / "stdout.txt").read_bytes()
    evidence_raw = (folder / "VPN_EVIDENCE_V1.json").read_bytes()
    evidence = json.loads(evidence_raw)
    if canonical(evidence) != evidence_raw or canonical(record) != record_raw:
        raise ValueError("VPN method record or evidence is not canonical JSON")
    text = stdout_raw.decode("utf-8").replace("\r\n", "\n")  # the recorder's rule
    begin_at = utc(start["begin_at_utc"])
    span = (utc(record["finish_at_utc"]) - begin_at).total_seconds()
    if not (start.get("schema") == vpn_tool.BEGIN_SCHEMA and start.get("label") == label
            and record.get("schema") == vpn_tool.RECORD_SCHEMA and record.get("label") == label
            and record.get("begin_at_utc") == start["begin_at_utc"]
            and record.get("observed_at_utc") == vpn_tool.observed_from(start["begin_at_utc"])
            and 0 <= span <= vpn_tool.MAX_SPAN
            and record.get("argv") == ["rasdial"] and record.get("separate_call") is True
            and record.get("escalated_call") in vpn_tool.ESCALATED_CALLS
            and type(record.get("exit_code")) is int and record["exit_code"] == 0
            and record.get("newslab442_present") is True and record.get("vpn_check_pass") is True
            and record.get("reconnect_attempted") is False and record.get("credentials_entered") is False
            and record.get("server_connection_attempted") is False
            and record.get("method_document_sha256") == c.VPN_METHOD_SHA
            and record.get("stdout_sha256") == digest(stdout_raw) and record.get("stdout") == text):
        raise ValueError("VPN method record is not one passing escalated bare-rasdial check bound to its start and stdout")
    if not (evidence.get("argv") == ["rasdial"] and evidence.get("exit_code") == 0
            and evidence.get("method_sha256") == c.VPN_METHOD_SHA and evidence.get("require_escalated") is True
            and evidence.get("stdout") == text and evidence.get("observed_at_utc") == record["observed_at_utc"]
            and re.search(r"(?m)^\s*NEWSLAB442\s*$", text) is not None):
        raise ValueError("VPN evidence is not the record of that same call (text, time) or lacks NEWSLAB442")
    return record, utc(evidence["observed_at_utc"]), {"path": str((folder / "VPN_EVIDENCE_V1.json").resolve()),
                                                      "sha256": digest(evidence_raw)}


def check_clock(policy, root, label):
    """A passing clock measurement of the existing clock tool, bound policy entry -> SUMMARY.json -> measurement."""
    folder = input_dir(root, label, "clock")
    row = policy.get(label)
    if not (isinstance(row, dict) and row.get("schema") == "skillformer_reusable_clock_measurement_action_v1"
            and row.get("bound_entry_name") == label and row.get("bound_record_root") == str(folder)
            and row.get("status") == "RESULT_PASS_RECORDED" and row.get("result_status") == "PASS"
            and row.get("execution_forbidden") is True and row.get("attempts_started") == 1
            and isinstance(row.get("result_history"), list) and len(row["result_history"]) == 1):
        raise ValueError("clock label is not one recorded PASS of the clock tool bound to its directory")
    attempt = folder / "CLOCK_MEASURE_ATTEMPT1"
    summary_raw = (attempt / "SUMMARY.json").read_bytes()
    summary = json.loads(summary_raw)
    measurement_raw = (attempt / "clock_measurement.json").read_bytes()
    if not (row["result_history"][0].get("result_status") == "PASS"
            and row["result_history"][0].get("summary_sha256") == digest(summary_raw)
            and summary.get("status") == "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE"
            and json.loads(measurement_raw) == summary.get("result")):
        raise ValueError("clock measurement is not the recorded summary's result")
    return {"path": str((attempt / "clock_measurement.json").resolve()), "sha256": digest(measurement_raw)}


def fresh(ex, ctx, point):
    """Refuse unless the probe, the VPN evidence and (once derived) the user's quiet window still have the required
    life left at this point."""
    when = utcnow()
    probe_age = (when - ctx["probe_finished"]).total_seconds()
    probe_left = PROBE_MAX_AGE - probe_age
    limit, margin = VPN_LIMITS[point]
    vpn_age = (when - ctx["vpn_observed"]).total_seconds()
    vpn_left = limit - vpn_age
    if not (probe_age >= 0 and probe_left > PROBE_LEFT[point]):
        ex.refuse("fresh_" + point, "probe age %.0f s leaves %.0f s, need more than %d s"
                  % (probe_age, probe_left, PROBE_LEFT[point]))
    if not (vpn_age >= 0 and vpn_left > margin):
        ex.refuse("fresh_" + point, "VPN evidence age %.0f s leaves %.0f s of %d s, need more than %d s"
                  % (vpn_age, vpn_left, limit, margin))
    quiet_left = None
    if "quiet_end" in ctx:  # set once the quiet window has been derived from the user's confirmation
        quiet_left = (ctx["quiet_end"] - when).total_seconds()
        if not quiet_left >= ctx["quiet_needed"] * 60:
            ex.refuse("fresh_" + point, "the user's quiet window leaves %.0f s, need at least %d min"
                      % (quiet_left, ctx["quiet_needed"]))
    ex.note("fresh_" + point, "OK", probe_age_seconds=round(probe_age, 1), vpn_age_seconds=round(vpn_age, 1),
            quiet_left_seconds=None if quiet_left is None else round(quiet_left, 1))


def observe(ctx):
    """Read-only view of this entry in the policy for the record; never raises an Exception."""
    try:
        row = c.read_policy(ctx["policy_path"])[0].get(ctx["plan"]["entry"])
        if row is None:
            return {"entry_present": False}
        return {key: row.get(key) for key in ("status", "execution_forbidden", "attempts_started", "remote_occupancy",
                                              "completed_action", "active_action")}
    except Exception as exc:  # noqa: BLE001
        return {"unreadable": error_text(exc)}


def flag(ctx, interrupted):
    """Interrupted, also when the only interrupt was one deferred while preparing close (re-raised at the end)."""
    return bool(interrupted) or any(is_interrupt(exc) for exc in ctx["deferred"])


def observe_target(ctx):
    """Read-only view of the readback's target entry (None for other actions); never raises an Exception."""
    if ctx["plan"]["action"] != "task-readback":
        return None
    try:
        row = c.read_policy(ctx["policy_path"])[0].get(ctx["plan"]["payload"]["target_entry"])
        if row is None:
            return {"entry_present": False}
        return {key: row.get(key) for key in ("status", "remote_occupancy", "execution_forbidden",
                                              "terminal_by_readback")}
    except Exception as exc:  # noqa: BLE001
        return {"unreadable": error_text(exc)}


def reconcile_state(ctx):
    """What reconcile did, from its audit and the current policy (never from the exit status); never raises."""
    if not ctx["reconcile_invoked"]:
        return None
    try:
        current = c.read_policy(ctx["policy_path"])[1]
        target = c.read_policy(ctx["policy_path"])[0].get(ctx["plan"]["payload"]["target_entry"]) or {}
        audit_path = ctx["out"] / "POLICY_RECONCILE_AUDIT_V1.json"
        committed = audit_path.is_file() and json.loads(audit_path.read_bytes()).get("policy_sha256_after") == current
    except Exception:  # noqa: BLE001
        return "UNVERIFIABLE"
    terminal = target.get("terminal_by_readback") or {}
    if not committed:
        untouched = target.get("remote_occupancy") in c.ACTIVE and target.get("remote_occupancy") != \
            "RUNNING_BY_READBACK" and not terminal
        return "NOT_COMMITTED" if untouched and ctx["expected_sha"] == current else "UNVERIFIABLE"
    if target.get("remote_occupancy") == "RELEASED" and terminal.get("readback_entry") == ctx["plan"]["entry"]:
        return "COMMITTED_RELEASED"
    if target.get("remote_occupancy") == "RUNNING_BY_READBACK" and not terminal:
        return "COMMITTED_RUNNING_BY_READBACK"
    return "UNVERIFIABLE"


def report(ctx):
    return {"init_claimed": ctx["init_claimed"], "open_attempted": ctx["open_attempted"], "runner_invoked": ctx["runner_invoked"],
            "close_invoked": ctx["close_invoked"], "close_state": ctx["close_state"],
            "deferred_during_close_preparation":
                [error_text(exc) for exc in ctx["deferred"]], "gate_state": observe(ctx),
            "target_state": observe_target(ctx), "reconcile_invoked": ctx["reconcile_invoked"],
            "reconcile_state": reconcile_state(ctx)}


def main(action, review_path, probe_label, vpn_label, clock_label, *, policy_path=None, process=subprocess.run,
         out_root=None, bindings=None, probe_root=None, vpn_root=None, clock_root=None, monitor_label=None,
         monitor_root=None, calls_root=None):
    plan_name, request_name, expected = ACTIONS[action]
    policy_path = Path(policy_path or c.LIVE_POLICY).resolve()
    live = policy_path == c.LIVE_POLICY.resolve()
    c.require(bindings is not None, "the rerun's bindings folder is required")
    bindings = Path(bindings).resolve()
    probe_root, vpn_root = Path(probe_root or PROBES).resolve(), Path(vpn_root or VPNS).resolve()
    clock_root = Path(clock_root or CLOCKS).resolve()
    plan_pin, request_pin = pin(bindings / plan_name), pin(bindings / request_name)
    plan = c.load_plan(plan_pin)
    record = c.record_path(plan, plan_pin, policy_path)  # computed before any action, so finalization cannot fail on it
    runs = Path(out_root or HERE / "EXECUTION_V14") / plan["entry"]
    runs.mkdir(parents=True, exist_ok=True)
    stamp = now()
    out = runs / ("R%s%03d_%s" % (stamp.strftime("%Y%m%dT%H%M%S"), stamp.microsecond // 1000, secrets.token_hex(2)))
    out.mkdir(exist_ok=False)  # a new run directory per invocation; earlier runs' records are never touched
    ex = Executor(out, process)
    ctx = {"plan": plan, "plan_pin": plan_pin, "request_pin": request_pin, "policy_path": policy_path,
           "live": live, "bindings": bindings, "action": action, "expected": expected, "record": record,
           "clock_root": clock_root, "clock_label": clock_label, "monitor_label": monitor_label,
           "calls_root": Path(calls_root or HERE / "BATCH_CALLS").resolve(),
           "monitor_root": Path(monitor_root) if monitor_root else HERE / "MONITORS",
           "out": out, "claim": record.parent / INIT_CLAIM, "init_claimed": False, "open_attempted": False, "runner_invoked": False, "close_invoked": False, "close_state": None,
           "reconcile_invoked": False, "deferred": [],
           "common": ["--policy", str(policy_path), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]]}
    stop, interrupt, result, handled = None, None, {"code": 2, "late": None}, False
    try:
        try:
            prepare(ex, ctx, review_path, probe_root, probe_label, vpn_root, vpn_label)
            open_and_run(ex, ctx)
        except Stop as exc:
            stop = str(exc)
        except Exception as exc:  # noqa: BLE001  (an unexpected local error is recorded, never silently raised)
            stop = "LOCAL_ERROR: " + error_text(exc)
            ex.note("unexpected", "LOCAL_ERROR", error=error_text(exc))
        except BaseException as exc:  # KeyboardInterrupt / SystemExit: finalize first, re-raise at the end
            interrupt, stop = exc, "INTERRUPTED: " + error_text(exc)
            ex.note("interrupted", "INTERRUPTED", error=error_text(exc))
        handled = True
    finally:
        # reached also when recording inside a handler above is itself interrupted (handled stays False; recording
        # never raises an Exception, so only a BaseException can escape there); that exception propagates afterwards
        if not handled and stop is None:
            stop = "INTERRUPTED: an interrupt escaped while recording"
        result["code"], result["late"] = conclude(ex, ctx, stop, interrupt is not None or not handled)
    if interrupt is not None or result["late"] is not None:
        raise interrupt or result["late"]  # interrupt semantics kept, after finalization and the method record
    return result["code"]


def conclude(ex, ctx, stop, interrupted):
    late = None
    expected = ctx["expected"]
    try:
        if not ctx["open_attempted"]:
            code = ex.finish("STOPPED", expected, stop=stop, interrupted=flag(ctx, interrupted), **report(ctx))
        else:
            code = finalize(ex, ctx, stop, interrupted=interrupted)
    except Stop as exc:
        code = ex.finish("STOPPED", expected, stop=stop, finalization_stop=str(exc), interrupted=flag(ctx, interrupted),
                         **report(ctx))
    except Exception as exc:  # noqa: BLE001
        ex.note("unexpected_finalization", "LOCAL_ERROR", error=error_text(exc))
        code = ex.finish("LOCAL_ERROR", expected, stop=stop, finalization_stop=error_text(exc),
                         interrupted=flag(ctx, interrupted),
                         **report(ctx))
    except BaseException as exc:  # an interrupt after the close subprocess was invoked: recorded, never retried
        late = exc
        ex.note("interrupted_finalization", "INTERRUPTED", error=error_text(exc))
        code = ex.finish("INTERRUPTED", expected, stop=stop, finalization_stop="INTERRUPTED: " + error_text(exc),
                         interrupted=True, **report(ctx))
    if late is None:
        late = next((exc for exc in ctx["deferred"] if is_interrupt(exc)), None)
    return code, late


def guarded(ex, label, call):
    try:
        return call()
    except (ValueError, KeyError, TypeError, OSError, AttributeError, StopIteration) as exc:
        ex.refuse(label, error_text(exc))


def prepare(ex, ctx, review_path, probe_root, probe_label, vpn_root, vpn_label):
    plan, plan_pin, request_pin, policy_path = ctx["plan"], ctx["plan_pin"], ctx["request_pin"], ctx["policy_path"]
    if ctx["live"] and (probe_root != PROBES.resolve() or probe_label.upper().startswith("TEST")
                        or vpn_root != VPNS.resolve() or vpn_label.upper().startswith("TEST")
                        or ctx["clock_root"] != CLOCKS.resolve() or ctx["clock_label"].upper().startswith("TEST")
                        or ctx["calls_root"] != (HERE / "BATCH_CALLS").resolve()):
        ex.refuse("inputs", "the live policy accepts only real probes under SERVER_PROBES, real VPN checks under "
                            "VPN_CHECKS and real clock entries under CLOCK_GENERIC_V1")
    bindings = ctx["bindings"]
    approval_path, window_path = (bindings / RERUN_APPROVAL).resolve(), (bindings / WINDOW_FILE).resolve()
    record_raw = guarded(ex, "approval_record", lambda: approval_path.read_bytes())
    window_raw = guarded(ex, "window", lambda: window_path.read_bytes())
    rerun = guarded(ex, "approval_record", lambda: c.check_rerun_approval(json.loads(record_raw), plan, plan_pin["sha256"]))
    window = guarded(ex, "window", lambda: json.loads(window_raw))
    guarded(ex, "review", lambda: c.require(
        Path(review_path).resolve() == Path(rerun["review_response"]["path"]).resolve()
        and c.sha(review_path) == rerun["review_response"]["sha256"], "review differs from the approval's review pin"))
    records = guarded(ex, "coexistence", lambda: coexistence_records(window, bindings))
    manifest_pin = plan["payload"].get("manifest") if plan["action"] == "task-launch" else None
    required = {str(Path(__file__).resolve()): c.sha(__file__), request_pin["path"]: request_pin["sha256"],
                plan_pin["path"]: plan_pin["sha256"], str(window_path): digest(window_raw),
                **{str(path.resolve()): c.sha(path) for path in (GATE, RUNNER)},
                **{item[key]["path"]: item[key]["sha256"] for item in records.values() for key in ("decision", "reply")}}
    if manifest_pin is not None:
        manifest = guarded(ex, "manifest", lambda: c.json_pin(manifest_pin))
        required.update({manifest_pin["path"]: manifest_pin["sha256"],
                         manifest["amended_state"]["path"]: manifest["amended_state"]["sha256"]})
    if rerun.get("batch_spec") is not None:  # amendment v5.2: a batch member
        guarded(ex, "window", lambda: c.check_batch_window(rerun["batch_spec"], digest(window_raw), records))
        required = {rerun["spec"]["path"]: rerun["spec"]["sha256"]}
    review = guarded(ex, "review", lambda: check_review(review_path, required, rerun["review_request"]))
    ex.note("review", "OK", review=review, plan=plan_pin, approval_record=pin(approval_path))
    if os.path.lexists(ctx["claim"]):  # checked before any input is claimed; the exclusive create below is the guard
        ex.refuse("init_claim", "init was already claimed for this entry (%s); no second init, ever" % ctx["claim"])
    gpu_needed = 10240 if plan["action"] == "task-launch" else None  # launch only with cap + margin free
    folder = guarded(ex, "probe", lambda: input_dir(probe_root, probe_label, "probe"))
    vfolder = guarded(ex, "vpn", lambda: input_dir(vpn_root, vpn_label, "VPN check"))
    cfolder = guarded(ex, "clock", lambda: input_dir(ctx["clock_root"], ctx["clock_label"], "clock"))
    if rerun.get("batch_spec") is not None:  # amendment v5.2 [R3-1]: the member's fixed call slots
        import batch_call_v1 as batch_call
        guarded(ex, "batch_calls", lambda: (
            batch_call.check_evidence(bindings, plan_pin, "probe", probe_label, folder / "PROBE.json", ctx["calls_root"]),
            batch_call.check_evidence(bindings, plan_pin, "clock", ctx["clock_label"], cfolder / "CLOCK_RECORD.json",
                                      ctx["calls_root"])))
    for path, kind in ((folder, "probe"), (vfolder, "vpn"), (cfolder, "clock")):
        if (path / "USED_BY.json").exists():
            ex.refuse(kind, "%s already used by another action (single use)" % kind)
    own_root = None
    if plan["action"] == "task-readback":  # only the authorized target's own tree, by verified identity (round 2)
        target_plan = c.json_pin(plan["payload"]["target_plan"])
        launch_result = (c.read_policy(policy_path)[0].get(plan["payload"]["target_entry"]) or {}).get("launch_result")
        own_root = {"identity": c.action_kind(plan)[1][0],
                    "spec_sha": target_plan["payload"]["files"]["task_spec.json"]["sha256"],
                    "launch_sha": (launch_result or {}).get("launch_sha256")}
    record, finished, summary, inspection = guarded(ex, "probe", lambda: check_probe(folder, probe_label, gpu_needed,
                                                                                    True, own_root))
    probe_stdout = (folder / "stdout.txt").read_bytes()
    processes = coexist.classify(*coexist.parse_rows(probe_stdout.decode("utf-8", "strict")))  # same as the gate's
    monitor_pin, monitor_not_before = None, None
    if plan["action"] == "task-readback":
        monitor_pin, monitor_not_before = guarded(ex, "monitor", lambda: monitor_evidence(ctx, plan))
    vpn_record, observed, vpn_pin = guarded(ex, "vpn", lambda: check_vpn(vfolder, vpn_label))
    ctx.update(probe_finished=finished, vpn_observed=observed)
    fresh(ex, ctx, "before_init")
    claim = canonical({"entry": plan["entry"], "at_utc": now().isoformat(), "out": str(ex.out)})
    for path, kind in ((folder, "probe_claim"), (vfolder, "vpn_claim"), (cfolder, "clock_claim")):
        guarded(ex, kind, lambda path=path: new_file(path / "USED_BY.json", claim))
    ex.note("inputs", "OK", probe_label=probe_label, probe_summary={k: v for k, v in summary.items() if k != "rows"},
            inspection=inspection, vpn_label=vpn_label, vpn_escalated_call=vpn_record["escalated_call"],
            vpn_evidence=vpn_pin, other_mainline=processes)

    policy, policy_sha = guarded(ex, "policy_precheck", lambda: c.read_policy(policy_path))
    active = {k for k, v in c.certified_view(policy).items()
              if isinstance(v, dict) and v.get("remote_occupancy") in c.ACTIVE}
    allowed = {plan["payload"]["target_entry"]} if plan["action"] == "task-readback" else set()
    if [k for k, v in policy.items() if isinstance(v, dict) and v.get("execution_forbidden") is False] or \
            active != allowed:
        ex.refuse("policy_precheck", "an action is open, or the active occupancies %s are not exactly %s"
                  % (sorted(active), sorted(allowed)))
    if plan["entry"] in policy:
        ex.refuse("policy_precheck", "entry already present in the policy")
    guarded(ex, "policy_precheck", lambda: (c.conflict(policy, plan), c.dependencies(policy, plan)))
    if plan["action"] == "task-launch":  # design §3.1 precondition 2: recompute the next step on the current policy
        state = guarded(ex, "amended_state", lambda: amended.decide(policy_path, ctx["record"].parent.parent))
        guarded(ex, "amended_state", lambda: c.require(
            state["outcome"] == "NEXT_ATTEMPT" and state["run_id"] == manifest["run_id"] and state["k"] == manifest["k"]
            and state["view_sha256"] == manifest["view_sha256"] == c.ledger_view_sha(policy),
            "the next step on the current policy differs from the approved manifest"))
        ex.note("amended_state", "OK", next_step=state["outcome"], run_id=state["run_id"], k=state["k"],
                view_sha256=state["view_sha256"])
    ex.note("policy_precheck", "OK", policy_sha256=policy_sha)
    clock_pin = guarded(ex, "clock", lambda: check_clock(policy, ctx["clock_root"], ctx["clock_label"]))
    clock = guarded(ex, "clock", lambda: c.json_pin(clock_pin, canonical_required=False))
    ex.note("clock", "OK", clock_label=ctx["clock_label"], clock_measurement=clock_pin)
    offset = clock["server_clock_offset_seconds"]
    margin = math.ceil(clock["round_trip_seconds"]) + 330
    required_seconds = c.action_seconds(plan) + margin
    needed = max(60, -(-required_seconds // 60))
    window_left = guarded(ex, "window", lambda: coexist.check_window(window, required_seconds, utcnow()))
    remaining = int(window_left // 60)
    guarded(ex, "coexistence", lambda: coexist.check_coverage(processes, set(window["listed_gpu_jobs"]), True))
    flags = coexist.approval_flags(processes, window["listed_gpu_jobs"])
    ex.note("window", "OK", remaining_minutes=remaining, needed_minutes=needed, flags=flags)
    ctx.update(quiet_end=utc(window["window_start_utc"]) + timedelta(minutes=window["minutes"]), quiet_needed=needed)
    if plan["action"] == "task-launch":
        expiries = {auth["expires_at"] for auth in c.task_config(plan)[2].values()}
        server_expiry = utc(expiries.pop()) + timedelta(seconds=margin)
    else:
        server_expiry = (now() + timedelta(seconds=offset + required_seconds + UPLOAD_SLACK)).replace(microsecond=0)
    local_expiry = server_expiry - timedelta(seconds=offset)
    if rerun.get("batch_spec") is not None:
        guarded(ex, "batch_validity", lambda: c.require(
            local_expiry <= c.instant(rerun["batch_valid_until_utc"]),
            "the action's expiry %s does not fit inside the batch validity %s"
            % (local_expiry.isoformat(), rerun["batch_valid_until_utc"])))
    approval = {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "entry": plan["entry"], "action": plan["action"],
        "attempt_number": 1, "plan_sha256": plan_pin["sha256"], "request_document_sha256": request_pin["sha256"],
        "review_status": "PASS", "review_response": rerun["review_response"],
        "user_approval_verbatim": rerun["user_reply_verbatim"],
        "occupancy_window_id": c.HOLD, "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": local_expiry.isoformat(), "server_expires_at": server_expiry.isoformat(),
        "vpn_evidence": vpn_pin, "clock_measurement": clock_pin, c.QUIET: remaining,
        c.RUNNING: flags[c.RUNNING], c.GPU_QUIET: flags[c.GPU_QUIET],
        "rerun_approval": pin(approval_path),
        "coexistence": {"listed_gpu_jobs": window["listed_gpu_jobs"], "records": records,
                        "window_confirmation": pin(window_path), "observed": processes,
                        "probe": {"record": pin(folder / "PROBE.json"), "stdout": pin(folder / "stdout.txt"),
                                  "inspection": pin(folder / "INSPECTION.json"), "used_by": pin(folder / "USED_BY.json")}},
        "monitor": monitor_pin, "monitor_not_before": monitor_not_before}
    guarded(ex, "approval", lambda: new_file(ex.out / "APPROVAL_V1.json", canonical(approval)))
    approval_pin = pin(ex.out / "APPROVAL_V1.json")
    cutoff = guarded(ex, "approval_precheck", lambda: c.validate_approval(
        c.json_pin(approval_pin), plan, plan_pin["sha256"], request_pin["sha256"], at_open=True,
        policy=c.read_policy(policy_path)[0], record_root=ctx["record"].parent.parent))
    ex.note("approval_precheck", "OK", approval=approval_pin, server_cutoff=cutoff.isoformat())
    guarded(ex, "approval", lambda: new_file(ex.out / "APPROVAL_BASIS_V1.json", canonical({
        "rerun_approval": pin(approval_path), "probe": pin(folder / "PROBE.json"), "probe_stdout": pin(folder / "stdout.txt"),
        "inspection": inspection, "vpn_method_record": pin(vfolder / "METHOD_RECORD.json"), "vpn_evidence": vpn_pin,
        "clock": clock_pin, "policy_sha256_before": policy_sha, "review": review, "window": pin(window_path)})))
    ctx.update(expected_sha=policy_sha, approval_pin=approval_pin)
    fresh(ex, ctx, "before_init")
    claim_raw = canonical({"entry": plan["entry"], "plan_sha256": plan_pin["sha256"], "run": str(ex.out),
                           "claimed_at_utc": now().isoformat(), "policy_sha256_before": policy_sha})

    def claim():
        ctx["claim"].parent.mkdir(parents=True, exist_ok=True)
        new_file(ctx["claim"], claim_raw)  # exclusive: a concurrent run that passed the prechecks too stops here
    guarded(ex, "init_claim", claim)
    ctx["init_claimed"] = True
    ex.note("init_claim", "OK", claim={"path": str(ctx["claim"]), "sha256": digest(claim_raw)})
    if gate_step(ex, ctx, "init", lambda: ["--request", request_pin["path"],
                                           "--request-sha256", request_pin["sha256"]]) != "OK":
        ex.refuse("init", "gate init failed or did not chain; open not attempted")


def coexistence_records(window, bindings):
    """Job reply records for the GPU jobs the window confirmation lists (design §5.3). CL107 uses decision V3 and
    its sibling reply; any later job uses COEXISTENCE_<job>_DECISION.json and COEXISTENCE_<job>_REPLY.md in the
    action's bindings."""
    records = {}
    for job in window["listed_gpu_jobs"]:
        if job == coexist.CL107_JOB:
            decision, reply = COEXIST_DIR / DECISION_FILE, COEXIST_DIR / REPLY_FILE
        else:
            decision, reply = bindings / ("COEXISTENCE_%s_DECISION.json" % job), bindings / ("COEXISTENCE_%s_REPLY.md" % job)
        coexist.load_record(decision, reply, job)  # the record must authorize exactly this job
        records[job] = {"decision": pin(decision), "reply": pin(reply)}
    return records


def monitor_evidence(ctx, plan):
    """The monitor record timing this readback (design §5.2; round 2 item 6). `_r1` may go without one after the
    launch window has ended (validate_approval's readback_timing decides); otherwise the record must be the exact
    monitor of this task after the policy-pinned predecessor finished, showing its own state."""
    identity, index = c.action_kind(plan)[1]
    if ctx["monitor_label"] is None:
        c.require(index == 1, "_r2 and _r3 need --monitor <label>")
        return None, None
    c.require(c.vpn_label_ok(ctx["monitor_label"]), "monitor label differs")
    policy, _ = c.read_policy(ctx["policy_path"])
    before = identity["entry"] if index == 1 else identity["readbacks"][index - 2]
    summary = c.predecessor_summary(policy, before, ctx["record"].parent.parent)
    not_before = utc(summary["local_finished_at"])
    folder = ctx["monitor_root"] / identity["entry"] / ctx["monitor_label"]
    c.check_monitor(folder, identity, not_before, utcnow(), policy[identity["entry"]]["task_marker"])
    return pin(folder / "MONITOR.json"), not_before.isoformat()
def open_and_run(ex, ctx):
    approval_pin = ctx["approval_pin"]
    fresh(ex, ctx, "before_open")
    ctx["open_attempted"] = True  # from here on the finally in main() finalizes, whatever happens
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
    if mode == "close":
        ctx["close_invoked"] = True  # set before the subprocess starts: close is never invoked a second time
    if mode == "reconcile":
        ctx["reconcile_invoked"] = True  # likewise: reconcile is never invoked a second time
    if not ex.step(mode, argv, timeout=GATE_TIMEOUT):
        ex.note(mode + "_observed", "FAILED_STEP", observed=observe(ctx))
        return "FAILED"
    try:
        record = json.loads(audit.read_bytes())
        current = c.read_policy(ctx["policy_path"])[1]
        target = ctx["plan"]["payload"]["target_entry"] if mode == "reconcile" else ctx["plan"]["entry"]
        good = (record["mode"] == mode and record["policy_sha256_before"] == argv[argv.index("--before-sha256") + 1]
                and record["policy_sha256_after"] == current and record["target_entry"] == target)
    except Exception as exc:  # noqa: BLE001
        ex.note(mode + "_audit", "LOCAL_ERROR", error=error_text(exc), observed=observe(ctx))
        return "AUDIT_MISMATCH"
    if not good:
        ex.note(mode + "_audit", "REFUSED", error="audit does not chain to the policy bytes", observed=observe(ctx))
        return "AUDIT_MISMATCH"
    ctx["expected_sha"] = current
    ex.note(mode + "_audit", "OK", policy_sha256_after=current)
    return "OK"


def local_read(ctx, call):
    """A local read before the first close: an interrupt here is deferred (kept, re-raised after finalization) and the
    read repeated, so it cannot keep the gate from being closed; it is not a gate step. Gives up after a few tries."""
    for _ in range(LOCAL_READ_TRIES):
        try:
            return call()
        except BaseException as exc:  # noqa: BLE001
            ctx["deferred"].append(exc)
    return None


def finalize(ex, ctx, stop, *, interrupted=False):
    """Entered whenever open was attempted. The first action is the close subprocess; nothing is recorded before it."""
    plan, policy_path, record = ctx["plan"], ctx["policy_path"], ctx["record"]
    opened = ex.out / "POLICY_OPEN_AUDIT_V1.json"
    prep = local_read(ctx, lambda: (opened.is_file() and c.sha(opened), c.read_policy(policy_path)[1],
                                    record.is_dir()))
    close_state = "NOT_INVOKED_LOCAL_READS_FAILED"
    if prep is not None and prep[0] is False:
        close_state = "NOT_NEEDED_NO_OPEN_AUDIT"  # the writer writes the audit before the policy: open did not commit
    elif prep is not None:
        audit_sha, current, started = prep
        # close binds itself to the audited open (the gate checks the open audit's after-SHA against the policy), so its
        # before-SHA is the current policy, also after an open that committed but failed or did not chain; the gate
        # refuses without writing when the entry is not OPEN_ONCE
        close_state = gate_step(ex, ctx, "close", lambda: [
            "--open-audit", str(opened), "--open-audit-sha256", audit_sha,
            "--execution-started", "yes" if started else "no"], before=current)
    ctx["close_state"] = close_state
    state = observe(ctx)
    ex.note("close_result", "OK" if close_state == "OK" else "NOT_CLOSED", close_state=close_state, observed=state,
            deferred=[error_text(exc) for exc in ctx["deferred"]])
    if close_state != "OK":
        if close_state == "NOT_NEEDED_NO_OPEN_AUDIT" or state.get("status") == "LOCKED_NOT_STARTED":
            return ex.finish("STOPPED", ctx["expected"], stop=stop, open_committed=False,
                             interrupted=flag(ctx, interrupted),
                             **report(ctx))
        ex.refuse("close", "gate close %s; record-result not attempted" % close_state)
    if gate_step(ex, ctx, "record-result", lambda: []) != "OK":
        ex.refuse("record-result", "gate record-result failed or did not chain")
    entry = c.read_policy(policy_path)[0][plan["entry"]]
    target_row = None
    outcome = (entry.get("readback_result") or {}).get("outcome")
    nonterminal = {"RUNNING_BY_READBACK", "UNRESOLVED"}
    if plan["action"] == "task-readback" and entry.get("status") == "READBACK_PASS" and outcome != "UNRESOLVED":
        result = gate_step(ex, ctx, "reconcile", lambda: [])
        if result != "OK":
            ex.refuse("reconcile", "gate reconcile %s; observed from the policy: %s (target %s)"
                      % (result, reconcile_state(ctx), observe_target(ctx)))
    if plan["action"] == "task-readback":
        target_row = c.read_policy(policy_path)[0].get(plan["payload"]["target_entry"], {})
    summary_path = record / "SUMMARY.json"
    summary = json.loads(summary_path.read_bytes()) if summary_path.is_file() else {}
    checks = {
        "runner_invoked": ctx["runner_invoked"],
        "status": entry.get("status") == ctx["expected"],
        "summary": summary_path.is_file() and entry.get("result_summary_sha256") == c.sha(summary_path)
        and summary.get("status") == ctx["expected"],
        "occupancy": plan["action"] != "task-launch" or entry.get("remote_occupancy") == "LAUNCHED",
        "target_retained_if_nonterminal": plan["action"] != "task-readback" or outcome not in nonterminal or (
            target_row.get("remote_occupancy") in c.ACTIVE),
        "target_released": plan["action"] != "task-readback" or outcome in nonterminal or (
            target_row.get("remote_occupancy") == "RELEASED"
            and (target_row.get("terminal_by_readback") or {}).get("readback_entry") == plan["entry"]
            and (target_row.get("terminal_by_readback") or {}).get("outcome") in c.RELEASE_OUTCOMES),
        "locked": entry.get("execution_forbidden") is True and entry.get("hold_released_by_gate") is False,
        "no_deferred_interrupt": not ctx["deferred"],
    }
    passed = stop is None and all(checks.values())
    ex.note("final_check", "OK" if passed else "REFUSED", checks=checks, earlier_stop=stop)
    return ex.finish(entry.get("status"), ctx["expected"], final_check="PASS" if passed else "FAIL", stop=stop,
                     open_committed=True, interrupted=flag(ctx, interrupted), entry=entry,
                     record=str(record), summary_status=summary.get("status"), policy_sha256_after=ctx["expected_sha"],
                     readback_outcome=(entry.get("readback_result") or {}).get("outcome"),
                     **report(ctx))


if __name__ == "__main__":
    import argparse
    cli = argparse.ArgumentParser(description="one rerun action through gate and runner v24")
    cli.add_argument("action", choices=sorted(ACTIONS))
    cli.add_argument("review")
    cli.add_argument("--bindings", required=True)
    cli.add_argument("probe")
    cli.add_argument("vpn")
    cli.add_argument("clock")
    cli.add_argument("--monitor", help="monitor record label (required for readbacks)")
    a = cli.parse_args()
    raise SystemExit(main(a.action, a.review, a.probe, a.vpn, a.clock, bindings=a.bindings, monitor_label=a.monitor))
