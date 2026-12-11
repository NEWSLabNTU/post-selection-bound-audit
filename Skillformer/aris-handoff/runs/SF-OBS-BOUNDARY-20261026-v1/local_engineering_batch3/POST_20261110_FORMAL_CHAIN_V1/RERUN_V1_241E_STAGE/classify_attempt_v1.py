# -*- coding: utf-8 -*-
"""Classify every run of one accepted readback under the time-limit amendment v5 §2 (design RERUN_CHAIN_DESIGN_V10_1.md
§4, Codex design review round 10 PASS; addendum v5.1).

Inputs: the live policy (or a copy) and one readback entry: the original batch's `a4_diagb_readback_1109` (chain v23,
accept v14) or a rerun readback `a4_dr_<run>[_k<j>]_r<i>` (chain v24, accept v15).

1. Re-verification (§4.1): the policy entry and record are closed with READBACK_PASS; the chain's own runner re-runs
   the reviewed acceptor over the saved stdout.bin and compares every artifact with RETURNED/.
2. Outcome: COMPLETE (BATCH_TERMINAL) -> per-run classification; WATCHDOG_KILLED / FAILED / CHILD_HARD_KILLED ->
   class (四) for every run (certified terminal without run evidence); anything else -> UNRESOLVED (not a class).
3. Per run (§4.2-4.4, amendment §2): operand binding, status consistency, the clock-stop branch (reruns), the
   final-admission linkage, then D, "H reached", (一)/(二)/(三), (四), with the explicit re-parsing of progress,
   agreement (G) and step-0 evidence.
Code review round 1:
- item 7: evidence is read only from the acceptor's own artifact map; RETURNED/ must hold exactly those files; a
  terminal readback must be the target's registered `terminal_by_readback` (entry, summary SHA, outcome);
- item 8: B counts validated step, diagnostic and verified-validation rows at update >= 1; F(ii) needs an actual
  last step row; the failure record and the curve count only when the acceptor's prefix evidence verified them
  (status FAILURE_PREFIX_EVIDENCE and matching SHA); a returned but unverified one gives (四);
- item 9: every rerun admission guard and the stop sample are replayed from the authenticated deadlines and their
  own paired sample (values within float round-off, decision and failed set from the replayed values); exit 5 binds
  status, admission number, expiry, D_mono, A_mono (derived) and all four recomputed values.
Output: one JSON per readback with each run's class, reasons, N_c, tail estimate and REPORT_USER flags.
It decides nothing beyond the registered rules; U, budget and rulings stay with the user.
usage: python -I -B classify_attempt_v1.py <policy.json> <readback_entry> <output.json (new file)>
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
DIAG = B3 / "POST_20261108_DIAG_BATCH_V1"
sys.path[:0] = [str(HERE), str(DIAG)]

H = 19200
BUDGET_ERROR = "training time budget exceeded"
CHILD_TERMINATED = "extraction time budget exceeded; child terminated"
TRAINING_PHASES_BEFORE = {"setup", "flops_measurement", "step0_evaluation"}
H_PHASES = {"finalization", "worker_finalization", "parent_acceptance"}
NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_SPAWN_LATE", "CLOCK_INCONSISTENT_NOT_SPAWNED"}
ALLOWED_PAIRS = {"CHILD_EXIT0": {"COMPLETE"}, "CHILD_FAILED": {"COMPLETE", "FAILED", "UNKNOWN"},
                 "TERMINATED_AT_BATCH_DEADLINE": {"COMPLETE", "FAILED", "UNKNOWN"},
                 "NOT_STARTED_GPU": {"NOT_STARTED_GPU"}, "NOT_STARTED_DEADLINE": {"NOT_STARTED_DEADLINE"},
                 "NOT_STARTED_SPAWN_LATE": {"NOT_STARTED_SPAWN_LATE"},
                 "CLOCK_INCONSISTENT_NOT_SPAWNED": {"CLOCK_INCONSISTENT_NOT_SPAWNED"}}
CERTIFIED_NO_RUN_EVIDENCE = {"WATCHDOG_KILLED", "FAILED", "CHILD_HARD_KILLED"}
READBACK_ORIGINAL = "a4_diagb_readback_1109"
# Code review round 3, item 1: the original batch was launched on the original site (243) with its own WORK. A site
# profile (RERUN_V1_241) imports its own wire first, so its a4_action_common_v23 would carry the site WORK and refuse
# the original plans. The original readback is therefore always re-verified in its own process by these same reviewed
# classifier bytes, rooted at the original-site chain folder below, whose modules carry the original WORK.
ORIGINAL_SITE = HERE.parent / "RERUN_V1"
ORIGINAL_FLAG = "--original-process"
_IN_ORIGINAL_PROCESS = False


class Missing(ValueError):
    """Evidence missing or contradictory for the purpose at hand -> class (四) unless D also applies."""


def need(ok, message):
    if not ok:
        raise Missing(message)


def when(text):
    value = datetime.fromisoformat(text)
    need(value.tzinfo is not None, "timestamp without timezone")
    return value


def finite(x):
    return type(x) in (int, float) and math.isfinite(x)


def chain_for(entry):
    if entry == READBACK_ORIGINAL:
        import a4_action_common_v23 as c
        import a4_action_runner_v23 as runner
        return c, runner, False, 21600
    import a4_action_common_v24 as c
    import a4_action_runner_v24 as runner
    return c, runner, True, 57600


# ------------------------------------------------------------------------------------------- 1. re-verification
def reverify(policy_path, entry):
    c, runner, rerun, cap = chain_for(entry)
    policy, _ = c.read_policy(Path(policy_path))
    row = policy.get(entry, {})
    c.require(row.get("status") == "READBACK_PASS" and row.get("completed_action") == "task-readback"
              and row.get("execution_forbidden") is True, "readback entry is not closed with READBACK_PASS")
    plan = c.json_pin(row["plan"])
    record = c.record_path(plan, row["plan"], Path(policy_path).resolve())
    summary_raw = (record / "SUMMARY.json").read_bytes()
    c.require(c.digest(summary_raw) == row["result_summary_sha256"], "readback summary differs from its entry")
    summary = json.loads(summary_raw)
    target, marker = (c.readback_plan(plan), None)
    target_row = policy.get(target["entry"], {})
    marker = target_row.get("task_marker")
    launch_sha = (target_row.get("launch_result") or {}).get("launch_sha256")
    verified = runner.record_result(record, plan, row["plan"], summary, target_plan=target, marker=marker,
                                    launch_sha=launch_sha)["readback_result"]
    c.require(verified == row["readback_result"], "re-verified readback differs from the recorded result")
    raw = (record / "stdout.bin").read_bytes()
    # code review round 1, item 7: classify only from the acceptor's own artifact map, and RETURNED/ must hold exactly
    # those files (an extra local file can neither supply nor change evidence)
    _, _, artifacts, _ = runner.validate(raw, plan, row["plan"]["sha256"], target, marker, summary["ssh_exit"],
                                         launch_sha=launch_sha)
    base = record / "RETURNED"
    present = {p.relative_to(base).as_posix() for p in base.rglob("*") if not p.is_dir()} if base.is_dir() else set()
    c.require(present == set(artifacts), "RETURNED/ differs from the verified artifact set")
    c.require(all((base / name).read_bytes() == data for name, data in artifacts.items()),
              "RETURNED/ bytes differ from the verified artifacts")
    if verified.get("outcome") in c.RELEASE_OUTCOMES:  # the target was released by exactly this readback
        c.require(target_row.get("remote_occupancy") == "RELEASED" and target_row.get("terminal_by_readback") == {
            "readback_entry": entry, "summary_sha256": row["result_summary_sha256"], **verified},
            "the target's terminal registration is not this readback")
    wire = json.loads(raw)
    return {"c": c, "rerun": rerun, "cap": cap, "policy": policy, "plan": plan, "target": target, "record": record,
            "verified": verified, "wire": wire, "artifacts": dict(artifacts)}


def returned(ctx, name):
    """Bytes of one verified artifact, or None when the acceptor returned no such artifact."""
    return ctx["artifacts"].get(name)


# -------------------------------------------------------------------------------------- 3. per-run operands
def parse_jsonl(raw, label):
    """Strict parse: UTF-8, one JSON object per line, final newline; a zero-byte file is a complete empty file.
    Returns (rows, complete) where complete is False when the last line is partial."""
    if raw is None:
        return None, False
    if raw == b"":
        return [], True
    text = raw.decode("utf-8")
    complete = text.endswith("\n")
    lines = text.split("\n")
    body = lines[:-1] if complete else lines[:-1]
    rows = []
    for line in body:
        value = json.loads(line)
        need(isinstance(value, dict), label + " row is not an object")
        rows.append(value)
    return rows, complete


def run_files(ctx, run_id):
    names = {"steps": "steps.jsonl", "diag": "diagnostics.jsonl", "truncated": "TRUNCATED.json",
             "failure": "failure_record.json", "curve": "prefix_curve.json", "log": "gradient_norm_rescaled.jsonl",
             "completion": "completion.json"}
    return {k: returned(ctx, run_id + "/" + v) for k, v in names.items()}


def admission_rows(state, run_id):
    rows = state["runs"][run_id]["admissions"]
    need(isinstance(rows, list) and [a.get("admission") for a in rows] == list(range(1, len(rows) + 1)),
         "admissions are not numbered 1..n")
    return rows


def classify_run(ctx, run_id, state, result_file, terminal_runs, scheduler_runs, request, auth, launch):
    c, rerun, T = ctx["c"], ctx["rerun"], ctx["cap"]
    out = {"run_id": run_id, "class": None, "reasons": [], "report_user": [], "N_c": None, "tail": None}
    need(request["limits"]["seconds"] == T, "approved cap differs for this chain")
    sched = state["runs"][run_id]["status"]
    need(result_file["runs"][run_id]["status"] == sched == scheduler_runs[run_id], "scheduler statuses disagree")
    klass = terminal_runs[run_id]["status"]
    need(klass in ALLOWED_PAIRS.get(sched, set()), "supervisor class %s not allowed with %s" % (klass, sched))
    pins = terminal_runs[run_id]
    admissions = admission_rows(state, run_id)
    n = len(admissions)
    if rerun:  # code review round 1, item 9: every admission guard and the stop sample are replayed, not compared
        ctx["deadlines"] = deadlines(ctx, state, auth, launch)
        for admission in admissions:
            replay_admission(ctx, admission)
        replay_stop(ctx, state, sched, admissions)
    # clock-evidence stop (reruns): outside the four-way classifier
    if sched == "CLOCK_INCONSISTENT_NOT_SPAWNED":
        need(rerun, "clock stop outside the rerun chain")
        check_earlier_admissions(ctx, run_id, admissions, n + 1, pins)
        need(pins.get("training_dir_present") is False, "training/ not attested absent at a clock stop")
        out["class"] = "UNCLASSIFIED_CLOCK_STOP"
        out["report_user"].append("clock-evidence stop: extra attempt used; any further attempt is the user's decision")
        return out
    if n == 0:
        need(sched == "NOT_STARTED_DEADLINE" and not pins["files"] and not pins["gpu_evidence"]
             and not pins["child_logs"], "zero-admission evidence differs")
        need(not rerun or (pins.get("training_dir_present") is False and pins.get("gpu_checks_dir_present") == {}),
             "zero-admission run without the positive absence attestation")  # round 2 item 8
        out["class"] = "三"
        out["reasons"].append("never admitted (NOT_STARTED_DEADLINE)")
        return out
    final = admissions[-1]
    need(final.get("finished_at_utc") is not None and final.get("exit_code") == state["runs"][run_id]["exit_code"],
         "final admission row differs")
    logs = sorted(pins["child_logs"])
    need(logs == sorted("child_a%d_%s.bin" % (m, s) for m in range(1, n + 1) for s in ("stderr", "stdout")),
         "child logs do not match admissions 1..n")
    need(all(int(re.match(r"gpu_checks_a(\d+)/", k).group(1)) <= n for k in pins["gpu_evidence"]),
         "GPU evidence beyond the final admission")
    check_earlier_admissions(ctx, run_id, admissions, n, pins)
    files = run_files(ctx, run_id)
    # not-started statuses
    if sched in {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_SPAWN_LATE"}:
        need(not any(files[k] for k in files), "training files present for a not-started run")
        need(not rerun or pins.get("training_dir_present") is False,
             "not-started run without the positive training/ absence attestation")  # round 2 item 8
        kind = refusal_kind(ctx, run_id, final, n, pins)
        if sched == "NOT_STARTED_GPU":
            need(kind == "gpu" and n == 5, "NOT_STARTED_GPU evidence differs")
            out["class"] = "三"
        elif sched == "NOT_STARTED_SPAWN_LATE":
            need(kind == "late" and n == 5, "NOT_STARTED_SPAWN_LATE evidence differs")
            out["class"] = "四"
            out["reasons"].append("NOT_STARTED_SPAWN_LATE: neither a verified GPU refusal nor the deadline")
        else:
            need(kind in {"gpu", "late"}, "NOT_STARTED_DEADLINE evidence differs")
            out["class"] = "三"
        return out
    return classify_started(ctx, out, run_id, files, final, admissions, pins, klass, request, auth, launch, state)


EPS = 1e-6  # float round-off only: the stage computes the same expressions on the same JSON-exact operands
STOP_STATUSES = {"NOT_STARTED_DEADLINE": "DEADLINE", "CLOCK_INCONSISTENT_NOT_SPAWNED": "CLOCK_STOP"}


def close(saved, value):
    return finite(saved) and abs(saved - value) <= EPS


def deadlines(ctx, state, auth, launch):
    """Operand binding (design §4.0): D_mono = origin + timeouts.inner, D_utc from the receipt's paired sample, the
    expiry from the policy, T from the chain; the scheduler's state must carry exactly these."""
    import a4_detached_supervisor_v15 as sup
    d_mono = launch["origin"] + launch["timeouts"]["inner"]
    d_utc = sup.supervised_deadline_utc(launch, d_mono)
    expiry = when(auth["expires_at"])
    need(state["supervised_deadline_monotonic"] == d_mono, "D_mono differs from origin + timeouts.inner")
    need(when(state["supervised_deadline_utc"]) == d_utc, "D_utc differs from the receipt's paired sample")
    need(when(state["auth_expires_at"]) == expiry, "expiry differs from the policy")
    need(state["T"] == ctx["cap"], "T differs from the chain's cap")
    return d_mono, d_utc, expiry


def replay_guard(ctx, guard):
    """Recompute one guard sample from the authenticated deadlines and its own paired sample, then derive the decision
    and the failed-check set from the recomputed values only (code review round 1, item 9)."""
    import a4_remote_stage_v17r as stage
    d_mono, d_utc, expiry = ctx["deadlines"]
    required = ctx["cap"] + stage.GUARD_MARGIN
    need(guard["supervised_deadline_monotonic"] == d_mono and when(guard["supervised_deadline_utc"]) == d_utc
         and when(guard["auth_expires_at"]) == expiry and guard["required_s"] == required,
         "guard operands differ from the authenticated deadlines")
    mono, utc = guard["sampled_monotonic"], when(guard["sampled_at_utc"])
    need(finite(mono), "guard sample is not finite")
    rm, ru, ra = d_mono - mono, (d_utc - utc).total_seconds(), (expiry - utc).total_seconds()
    need(close(guard["remaining_supervised_s"], rm) and close(guard["remaining_supervised_utc_s"], ru)
         and close(guard["remaining_auth_s"], ra), "guard remainders differ from their recomputation")
    checks = {"clock": abs(ru - rm) <= stage.CLOCK_TOLERANCE, "supervised_mono": rm >= required,
              "supervised_utc": ru >= required, "auth": ra >= required}
    outcome = "CLOCK_STOP" if not checks["clock"] else ("PASS" if all(checks.values()) else "DEADLINE")
    failed = sorted(k for k, ok in checks.items() if not ok)
    need(guard.get("outcome") == outcome and guard.get("failed") == failed,
         "saved guard decision differs from its replay")
    return {"outcome": outcome, "failed": failed, "mono": mono, "utc": utc, "auth_mono": mono + ra}


def replay_admission(ctx, admission):
    """An admission is its own guard sample, replayed as PASS, with A_mono derived from that sample."""
    g = replay_guard(ctx, admission["guard"])
    need(g["outcome"] == "PASS", "admission %s was made on a failing guard" % admission.get("admission"))
    need(admission["started_monotonic"] == g["mono"] and when(admission["started_at_utc"]) == g["utc"],
         "admission start is not its guard sample")
    need(close(admission["guard"]["auth_deadline_monotonic"], g["auth_mono"]), "A_mono differs from its derivation")
    return g


def replay_stop(ctx, state, sched, admissions):
    """A stop status needs a stop sample whose replayed decision is that stop, taken after the last admission ended;
    any other status needs none."""
    stop = state.get("stop_sample")
    if sched not in STOP_STATUSES:
        need(stop is None, "stop sample present for status " + str(sched))
        return None
    need(isinstance(stop, dict), "stop status without its stop sample")
    g = replay_guard(ctx, stop)
    need(g["outcome"] == STOP_STATUSES[sched], "replayed stop decision %s differs from %s" % (g["outcome"], sched))
    if admissions:
        need(type(admissions[-1].get("finished_monotonic")) is float and g["mono"] >= admissions[-1]["finished_monotonic"],
             "stop sample precedes the end of the last admission")
    return g


def refusal_kind(ctx, run_id, admission, m, pins):
    """'gpu' for a verified exit-3 GPU refusal, 'late' for a verified exit-5 late-spawn refusal, else raise."""
    stdout = returned(ctx, "%s/child_a%d_stdout.bin" % (run_id, m)) or b""
    lines = [line for line in stdout.decode("utf-8", "replace").splitlines() if line.strip()]
    need(lines, "refusal without its stdout record")
    record = json.loads(lines[-1])
    if admission.get("exit_code") == 3:
        need(record.get("status") == "INSUFFICIENT_GPU_MEMORY_DO_NOT_START", "exit 3 without the GPU refusal line")
        phases = [k for k in pins["gpu_evidence"] if k.startswith("gpu_checks_a%d/" % m)]
        need(phases, "exit 3 without a GPU observation")
        decision_name = "gpu_checks_a%d/post_load.json" % m if any(p.endswith("post_load.json") for p in phases) \
            else "gpu_checks_a%d/startup.json" % m
        obs = json.loads(returned(ctx, run_id + "/" + decision_name.replace("/", "_")))
        need(obs.get("decision") in {"INSUFFICIENT", "UNKNOWN"}, "GPU observation does not refuse")
        return "gpu"
    if admission.get("exit_code") == 5:
        import a4_remote_stage_v17r as stage
        need(ctx["rerun"], "exit 5 outside the rerun chain")
        need(pins.get("gpu_checks_dir_present", {}).get(str(m)) is False, "exit 5 with a GPU-check directory")
        need(record.get("status") == stage.SPAWN_LATE and record.get("admission") == m == admission.get("admission"),
             "exit 5 without its refusal status for this admission")
        d_mono, _, expiry = ctx["deadlines"]
        a_mono = admission["guard"]["auth_deadline_monotonic"]  # replayed against its derivation (replay_admission)
        need(when(record["auth_expires_at"]) == expiry, "exit-5 expiry differs from the policy")
        need(record["admitted_monotonic"] == admission["started_monotonic"]
             and record["supervised_deadline_monotonic"] == d_mono and record["auth_deadline_monotonic"] == a_mono,
             "exit-5 inputs differ from the authenticated admission")
        now_mono, now_utc = record["now_monotonic"], when(record["now_utc"])
        need(finite(now_mono) and type(admission.get("finished_monotonic")) is float
             and admission["started_monotonic"] <= now_mono <= admission["finished_monotonic"],
             "exit-5 sample outside its admission")
        values = {"elapsed_s": now_mono - admission["started_monotonic"], "remaining_supervised_s": d_mono - now_mono,
                  "remaining_auth_monotonic_s": a_mono - now_mono,
                  "remaining_auth_wall_s": (expiry - now_utc).total_seconds()}
        need(all(close(record.get(k), v) for k, v in values.items()), "exit-5 values differ from recomputation")
        limit = ctx["cap"] + stage.ENTRY_MARGIN
        failing = [k for k, ok in (("elapsed", 0 <= values["elapsed_s"] <= stage.SPAWN_LIMIT),
                                   ("supervised", values["remaining_supervised_s"] >= limit),
                                   ("auth_monotonic", values["remaining_auth_monotonic_s"] >= limit),
                                   ("auth_wall", values["remaining_auth_wall_s"] >= limit)) if not ok]
        need(failing and record.get("failed_checks") == failing, "exit-5 failed_checks differ from the replay")
        return "late"
    raise Missing("admission %d is not a pre-training refusal" % m)


def check_earlier_admissions(ctx, run_id, admissions, n, pins):
    for m in range(1, n):
        refusal_kind(ctx, run_id, admissions[m - 1], m, pins)


def classify_started(ctx, out, run_id, files, final, admissions, pins, klass, request, auth, launch, state):
    c, rerun, T = ctx["c"], ctx["rerun"], ctx["cap"]
    steps, steps_complete = parse_jsonl(files["steps"], "steps")
    diags, diag_complete = parse_jsonl(files["diag"], "diagnostics")
    progress_rows, failure_rows = recorder_rows(steps, diags)  # round 2 item 2: typed recorder rows only
    if klass == "COMPLETE":
        # round 2 item 1: the success contract. The acceptor's complete_run verified completion, provenance, GPU
        # evidence, the log and the committed curve (validate_prefix_success) before the readback was accepted;
        # a failure record beside a completed run is contradictory
        need(files["failure"] is None, "failure record beside a COMPLETE run")
        failure, unverified = None, []
        curve = json.loads(files["curve"]) if files["curve"] is not None else None
    else:  # round 2 item 2: the prefix is verified here for every non-complete class, UNKNOWN included
        failure, curve, unverified = prefix_pieces(ctx, run_id, files, request)
    validations = (curve or {}).get("validations", [])
    need(all(type(v.get("update")) is int and 1 <= v["update"] <= H for v in validations),
         "committed validations without a valid update index")
    # N_c
    updates = [r["update"] for r in (steps or [])] + [r["update"] for r in progress_rows]
    updates += [v["update"] for v in validations]
    out["N_c"] = max(updates) if updates else None
    if failure is not None and out["N_c"] is not None and type(failure.get("last_completed_update")) is int:
        out["tail"] = {"completed_unwritten_updates": failure["last_completed_update"] - out["N_c"]}
    else:
        out["tail"] = {"bound_updates": 51, "note": "no failure record: at most 49 buffered + 1 completed + 1 in flight"}
    # D
    d = []
    errors = [r.get("error") for r in failure_rows] + ([failure.get("error")] if failure else [])
    if any(e != BUDGET_ERROR for e in errors):
        d.append("D1 non-budget error: %s" % sorted({str(e)[:80] for e in errors if e != BUDGET_ERROR}))
    vals = [v.get("V0_ADE") for v in validations]
    if any(not finite(v) for v in vals) or any(not finite(r["V0_ADE"]) for r in progress_rows
                                               if r["kind"] in {"validation", "step0_V0"}):
        d.append("D2 non-finite V0")
    elif len(vals) >= 3:
        ups = [v["update"] for v in validations]
        for i in range(2, len(vals)):
            if ups[i - 1] > 3840 and vals[i - 1] > 3 * min(vals[:i - 1]) and vals[i] > 3 * min(vals[:i - 1]):
                d.append("D2 degradation alarm at %d" % ups[i])
                break
    if files["log"] is not None and len(files["log"]) > 0:
        d.append("D3 rescale log has bytes")
    if steps and any(not finite(r.get("loss")) for r in steps):
        d.append("D4 non-finite step loss")
    if d:
        out["class"], out["reasons"] = "DEFINITE_FAIL", d
        return out
    if unverified:  # contradictory, wrong-attempt or invalid prefix records cannot support any exception
        out["class"] = "四"
        out["reasons"] = ["returned but not verified: " + "; ".join(unverified)]
        return out
    # H reached
    reached = (klass == "COMPLETE" or out["N_c"] == H
               or (failure is not None and (failure.get("last_completed_update") == H or failure.get("phase") in H_PHASES)))
    if reached:
        verified_row = ctx["verified"]["runs"][run_id]
        gate = verified_row.get("gate") or {}
        passed = klass == "COMPLETE" and "evidence_failure" not in verified_row and gate.get("pass") is True
        out["class"] = "PASS" if passed else "DEFINITE_FAIL"
        out["reasons"].append("H reached; completion and §3.4 gates %s" % ("pass" if passed else "do not pass"))
        return out
    # G agreement
    try:
        g_agreement(failure, failure_rows, steps, diags, validations)
    except Missing as exc:
        out["class"], out["reasons"] = "四", ["G: " + str(exc)]
        return out
    # C: cutoff by this attempt's own cap
    try:
        cutoff = c_cutoff(ctx, run_id, final, admissions, failure, launch, auth, state)
    except Missing as exc:
        out["class"], out["reasons"] = "四", ["C: " + str(exc)]
        if "MARGIN" in str(exc) or "gap" in str(exc):
            out["report_user"].append("original-batch margin unproved or admission gap: " + str(exc))
        return out
    # (二) or (一)
    no_training = (not steps and not progress_rows and not validations)
    if no_training:
        dir_absent = rerun and pins.get("training_dir_present") is False
        diag_route = (diags is not None and diag_complete and files["truncated"] is None
                      and all(r.get("kind") == "failure" for r in diags)
                      and (failure is None or failure.get("phase") in TRAINING_PHASES_BEFORE))
        if (dir_absent or diag_route) and cutoff["evidence"] != "failure_record_training":
            out["class"] = "二"
            out["reasons"].append("cutoff before training (%s)" % ("directory absent" if dir_absent else "diagnostics"))
            return out
        out["class"], out["reasons"] = "四", ["no positive evidence that training never started"]
        return out
    # B: any validated row at update >= 1 (step, diagnostic or verified committed validation)
    b_ok = any(r["update"] >= 1 for r in (steps or []) + progress_rows) or bool(validations)
    if not b_ok:
        out["class"], out["reasons"] = "四", ["B: no evidence of a parameter update"]
        return out
    f_ok = False
    if failure is not None and failure.get("error") == BUDGET_ERROR and failure.get("phase") == "training" \
            and type(failure.get("last_completed_update")) is int and failure["last_completed_update"] < H:
        f_ok = True
    elif steps and steps_complete and files["truncated"] is None and len(steps) + 50 < H:
        # F(ii): an actual last step row (complete, untruncated, 1..n), and no verified progress source beyond the
        # bound it claims (round 2 item 2)
        bound = len(steps) + 50
        beyond = [u for u in [r["update"] for r in progress_rows] + [v["update"] for v in validations] if u > bound]
        if beyond:
            out["class"], out["reasons"] = "四", ["F: progress %d beyond the step file's bound %d" % (max(beyond), bound)]
            return out
        f_ok = True
    if not f_ok:
        out["class"], out["reasons"] = "四", ["F: H not provably unfinished"]
        return out
    out["class"] = "一"
    out["reasons"].append("cutoff by the attempt's own cap (%s)" % cutoff["evidence"])
    return out


RECORDER_KINDS = {"step0_V0", "scheduled", "anomaly", "validation", "failure"}  # formal_s6_train_v6's recorder


def recorder_rows(steps, diags):
    """Typed recorder rows (round 2 item 2): step rows numbered exactly 1..n; diagnostic rows of the recorder's own
    kinds only, step-0 at update 0, the others at 1..H in order, validations carrying a value. Returns (progress rows,
    failure rows); anything else is contradictory evidence."""
    for row in steps or []:
        need(type(row.get("update")) is int, "step row without an integer update")
    need([r["update"] for r in steps or []] == list(range(1, len(steps or []) + 1)), "step rows are not 1..n")
    progress, failures = [], []
    for row in diags or []:
        kind = row.get("kind")
        need(kind in RECORDER_KINDS, "unknown recorder row kind %r" % (kind,))
        if kind == "failure":
            failures.append(row)
            continue
        update = row.get("update")
        need(type(update) is int and (update == 0 if kind == "step0_V0" else 1 <= update <= H),
             "recorder %s row update differs" % kind)
        if kind in {"validation", "step0_V0"}:
            need(type(row.get("V0_ADE")) in (int, float), "recorder %s row without a V0 value" % kind)
        progress.append(row)
    need(sum(1 for r in progress if r["kind"] == "step0_V0") <= 1, "more than one step-0 row")
    ups = [r["update"] for r in progress if r["kind"] != "step0_V0"]
    need(ups == sorted(ups), "recorder progress rows out of order")
    return progress, failures


def verify_prefix(curve_raw, failure_raw, log_raw, request):
    """The acceptors' own prefix validator (stabilization_artifacts_v6), applied by the classifier itself."""
    from stabilization_artifacts_v6 import validate_prefix_failure
    return validate_prefix_failure(curve_raw, failure_raw, log_raw, request["training"],
                                   request["preregistration_sha256"], request["attempt_id"], request.get("codec"),
                                   trainer6=True)


def prefix_pieces(ctx, run_id, files, request):
    """Round 2 item 2: the committed curve and the failure record of a non-complete run are verified here with the
    acceptors' validator, whatever the acceptor attached (it attaches nothing for UNKNOWN); where it did attach
    prefix evidence, both verdicts and SHAs must agree. Returns (failure, curve, unverified reasons)."""
    names = [name for name, key in (("failure record", "failure"), ("prefix curve", "curve")) if files[key] is not None]
    if not names:
        return None, None, []
    try:
        summary = verify_prefix(files["curve"], files["failure"], files["log"], request)
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, StopIteration) as exc:
        return None, None, ["%s (%s)" % (", ".join(names), (str(exc) or type(exc).__name__)[:120])]
    attached = ctx["verified"]["runs"][run_id].get("prefix_evidence")
    if attached is not None and not (attached.get("status") == "FAILURE_PREFIX_EVIDENCE" and all(
            (attached.get(key) or {}).get("sha256") == (summary.get(key) or {}).get("sha256")
            for key in ("failure_record", "prefix_curve"))):
        return None, None, ["%s (the acceptor's verdict differs: %s)" % (", ".join(names), attached.get("status"))]
    return (json.loads(files["failure"]) if files["failure"] is not None else None,
            json.loads(files["curve"]) if files["curve"] is not None else None, [])


def g_agreement(failure, failure_rows, steps, diags, validations):
    if failure is not None:
        for row in failure_rows:
            need(all(row.get(k) == failure.get(k) for k in ("error", "phase", "last_completed_update")),
                 "failure record and recorder failure row disagree")
        last = failure.get("last_completed_update")
        later = [r["update"] for r in (steps or [])] + [r["update"] for r in (diags or []) if r.get("kind") != "failure"]
        later += [v["update"] for v in validations]
        need(type(last) is int and all(u <= last for u in later), "progress beyond the failure record")
    elif failure_rows:
        raise Missing("recorder failure row without a failure record")


def c_cutoff(ctx, run_id, final, admissions, failure, launch, auth, state):
    T = ctx["cap"]
    start = when(final["started_at_utc"])
    t_cap = start + timedelta(seconds=T)
    expiry = when(auth["expires_at"])
    need(t_cap + timedelta(seconds=600) <= expiry, "T_cap + 600 s after the authorization expiry")
    if ctx["rerun"]:
        need(when(state["supervised_deadline_utc"]) >= t_cap + timedelta(seconds=600), "T_cap + 600 s after D")
        duration = final["finished_monotonic"] - final["started_monotonic"]
        need(T <= duration <= T + 600, "end window (monotonic) outside [T, T + 600]")
        overdue = final.get("overdue_terminated") is True
    else:
        s, inner = when(launch["server_started_at"]), launch["timeouts"]["inner"]
        lower, upper = s + timedelta(seconds=inner - 300), s + timedelta(seconds=inner)
        if t_cap + timedelta(seconds=600) > upper:
            raise Missing("MARGIN proved too short (admission gap)")
        if t_cap + timedelta(seconds=600) > lower:
            raise Missing("MARGIN_UNPROVED: T_cap + 600 s inside the receipt interval")
        end = when(final["finished_at_utc"])
        need(t_cap <= end <= t_cap + timedelta(seconds=600), "end outside [T_cap, T_cap + 600 s]")
        flag = state["runs"][run_id].get("overdue_terminated") is True
        earlier_short = all((when(a["finished_at_utc"]) - when(a["started_at_utc"])).total_seconds() < T + 60
                            for a in admissions[:-1])
        overdue = flag and earlier_short
    stderr = returned(ctx, "%s/child_a%d_stderr.bin" % (run_id, final["admission"])) or b""
    lines = [line for line in stderr.decode("utf-8", "replace").splitlines() if line.strip()]
    if lines and lines[-1].strip() == CHILD_TERMINATED:
        return {"evidence": "stderr_child_terminated"}
    if overdue:
        return {"evidence": "overdue_terminated"}
    if failure is not None and failure.get("error") == BUDGET_ERROR:
        if failure.get("phase") == "training":
            return {"evidence": "failure_record_training"}
        if failure.get("phase") in TRAINING_PHASES_BEFORE:
            return {"evidence": "failure_record_before_training"}
    raise Missing("no termination evidence for the cap")


def original_in_own_process(policy_path, entry):
    """Round 3 item 1: classify the original readback in the original-site namespace (a separate process)."""
    verifier = ORIGINAL_SITE / "classify_attempt_v1.py"
    mine, theirs = Path(__file__).resolve().read_bytes(), verifier.resolve().read_bytes()
    if hashlib.sha256(mine).digest() != hashlib.sha256(theirs).digest():
        raise ValueError("the original-site classifier differs from these reviewed bytes")
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "original_report.json"
        done = subprocess.run([sys.executable, "-I", "-B", str(verifier), ORIGINAL_FLAG, str(Path(policy_path).resolve()),
                               entry, str(out)], capture_output=True, timeout=900, cwd=str(ORIGINAL_SITE))
        if done.returncode != 0:
            raise ValueError("original-site re-verification failed: "
                             + done.stderr.decode("utf-8", "replace")[-1500:])
        return json.loads(out.read_bytes())


def classify(policy_path, entry):
    if entry == READBACK_ORIGINAL and not _IN_ORIGINAL_PROCESS:
        return original_in_own_process(policy_path, entry)
    ctx = reverify(policy_path, entry)
    c, verified, wire = ctx["c"], ctx["verified"], ctx["wire"]
    report = {"schema": "skillformer_rerun_classification_v1", "readback_entry": entry,
              "readback_summary_sha256": ctx["policy"][entry]["result_summary_sha256"],
              "outcome": verified["outcome"], "runs": {}}
    if verified["outcome"] in CERTIFIED_NO_RUN_EVIDENCE:
        spec, _, _ = c.task_config(ctx["target"])
        for row in spec["runs"]:
            report["runs"][row["run_id"]] = {"run_id": row["run_id"], "class": "四",
                                             "reasons": ["certified terminal without run evidence: " + verified["outcome"]],
                                             "report_user": []}
        return report
    certified = False
    if verified["outcome"] != "COMPLETE" and entry == READBACK_ORIGINAL:  # amendment v5.4: certified completion
        import original_certification_v1 as certification
        if certification.load_record() is not None:  # raises when any condition fails
            ctx["verified"], certified_files = certification.certified_acceptance(ctx)
            ctx["artifacts"] = dict(ctx["artifacts"], **certified_files)
            verified, certified = ctx["verified"], True
    if verified["outcome"] != "COMPLETE" and not certified:
        report["outcome_note"] = "UNRESOLVED: not a classification"
        return report
    if certified:
        report["outcome"] = "COMPLETE"
        report["certified_completion"] = {"record_sha256": hashlib.sha256(certification.RECORD.read_bytes()).hexdigest(),
                                          "readback_outcome": "UNRESOLVED (amendment v5.4 certified acceptance)"}
    spec, requests, auths = c.task_config(ctx["target"])
    state = json.loads(returned(ctx, "batch/batch_state.json"))
    result_file = json.loads(returned(ctx, "batch/batch_result.json"))
    details = wire["terminal"]["task"]["details"]
    launch = wire["launch"]
    for row in spec["runs"]:
        run_id = row["run_id"]
        try:
            report["runs"][run_id] = classify_run(ctx, run_id, state, result_file, details["runs"],
                                                  details["scheduler"]["runs"], requests[run_id], auths[run_id], launch)
        except (Missing, KeyError, TypeError, ValueError) as exc:
            report["runs"][run_id] = {"run_id": run_id, "class": "四", "reasons": ["evidence: " + str(exc)[:300]],
                                      "report_user": []}
    return report


def main(argv):
    global _IN_ORIGINAL_PROCESS
    if argv and argv[0] == ORIGINAL_FLAG:  # round 3 item 1: the original-site process itself
        if HERE != ORIGINAL_SITE.resolve() or argv[2] != READBACK_ORIGINAL:
            raise SystemExit("the original-process mode runs only from the original-site folder, for the original readback")
        _IN_ORIGINAL_PROCESS = True
        argv = argv[1:]
    policy, entry, out = argv
    target = Path(out)
    report = classify(policy, entry)
    raw = (json.dumps(report, sort_keys=True, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    with target.open("xb") as stream:
        stream.write(raw)
    print(json.dumps({k: v["class"] for k, v in report["runs"].items()}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
