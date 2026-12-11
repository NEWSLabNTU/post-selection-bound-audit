# -*- coding: utf-8 -*-
"""Certified completion of the original batch's readback (amendment v5.4, 2026-11-12; local only, no SSH, no writes
except `create`'s one record file).

Why: the original batch a4_diagb_task_1109 ended normally (supervisor terminal COMPLETE, BATCH_TERMINAL with its
batch_result), and its readback a4_diagb_readback_1109 returned every file, but the readback's outcome is UNRESOLVED:
the batch's v14 watchdog never wrote watchdog.json (its final receipt fell after its own write limit at the term
deadline), and the readback's own census counted 2 unknown processes. The remote rule needs watchdog.json for COMPLETE,
so no later readback can ever return COMPLETE.

Certification (all must hold, checked by `full_check` on the authenticated readback context of classify_attempt_v1):
1. the readback entry is closed READBACK_PASS with readback_result outcome UNRESOLVED, and its summary/stdout are the
   pinned ones (classify's reverify already re-runs the runner's acceptor on them);
2. in the returned envelope: state.status == COMPLETE; terminal present and terminal_sha256 == state.result_sha256;
   terminal.task.status == BATCH_TERMINAL; the returned batch/batch_result.json SHA equals the terminal's
   batch_result_sha256; run evidence for every run of the spec; watchdog is None (the known defect); the census found
   no process of the task (matches empty);
3. a read-only probe taken AFTER the readback finished (PROBE.json outcome COMPLETED, the 243 probe command) shows no
   process whose command line names the task root or its bundle, and neither the watchdog's nor the supervisor's PID;
4. the certification record names exactly this readback (entry, summary SHA, stdout SHA) and this probe.
Not run on this path (by design): the classifier's terminal_by_readback / RELEASED registration check, since the
policy entries stay as recorded (UNRESOLVED readback, task occupancy unchanged); the certification record replaces it.
`light_check(policy)` is the quick form for amended_state and the launch prerequisite: the record exists and names
the closed readback entry with outcome UNRESOLVED and the same summary SHA; classify's full check runs later on the
same policy before any decision is used.
usage: python -I -B original_certification_v1.py create <probe label>     (run from RERUN_V1; writes the record once)
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
DIAG = B3 / "POST_20261108_DIAG_BATCH_V1"
PROBES = B3 / "POST_20261108_STABILIZED_DEPLOY_V1" / "SERVER_PROBES"
RECORD = DIAG / "ORIGINAL_READBACK_CERTIFICATION_V1.json"
SCHEMA = "skillformer_original_readback_certification_v1"
ENTRY, TASK, BUNDLE = "a4_diagb_readback_1109", "a4_diagb_task_1109", "a4_diagb_bundle_1109"


class CertificationRefused(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise CertificationRefused("original readback certification: " + reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load_record():
    if not RECORD.is_file():
        return None
    return json.loads(RECORD.read_bytes())


def light_check(policy):
    """The record exists and names the closed original readback (UNRESOLVED) with the policy's summary SHA."""
    record = load_record()
    if record is None:
        return False
    row = policy.get(ENTRY) or {}
    return (record.get("schema") == SCHEMA and record.get("readback_entry") == ENTRY
            and row.get("status") == "READBACK_PASS" and row.get("execution_forbidden") is True
            and (row.get("readback_result") or {}).get("outcome") == "UNRESOLVED"
            and record.get("readback_summary_sha256") == row.get("result_summary_sha256"))


def probe_ok(record, wire, finished_after):
    folder = PROBES / record["probe_label"]
    probe_raw = (folder / "PROBE.json").read_bytes()
    stdout = (folder / "stdout.txt").read_bytes()
    probe = json.loads(probe_raw)
    require(sha(probe_raw) == record["probe_sha256"] and sha(stdout) == probe.get("stdout_sha256")
            and probe.get("outcome") == "COMPLETED" and probe.get("exit_code") == 0,
            "the probe record differs or did not complete")
    started, finished = (datetime.fromisoformat(probe.get("started_at_utc", "")), datetime.fromisoformat(finished_after))
    require(started.tzinfo is not None and finished.tzinfo is not None and started > finished,
            "the probe was not taken after the readback")  # fable-5.2 review note 2: aware datetimes
    text = stdout.decode("utf-8", "strict")
    table, sep, _ = text.partition("===GPU")  # fable-5.2 review note 1: the probe's own shape (ps -u <user> table)
    lines = [line for line in table.splitlines() if line.strip()]
    require(sep and len(lines) > 1 and lines[0].split()[0] == "PID"
            and probe.get("argv") and "ps -u thsxw" in str(probe["argv"][-1]),
            "the probe is not the account process table with a leading PID column")
    require(TASK not in text and BUNDLE not in text, "the probe still shows a process of the original task")
    state = wire["state"]
    pids = {str(state[k]["pid"]) for k in ("watchdog", "supervisor") if isinstance(state.get(k), dict)}
    rows = [line.split(None, 1)[0] for line in text.split("===GPU")[0].splitlines()[1:] if line.strip()]
    require(not pids & set(rows), "the probe still shows the original watchdog or supervisor PID")


def full_check(ctx, record=None):
    """The certification on classify's authenticated readback context (reverify of the original readback)."""
    record = record if record is not None else load_record()
    require(record is not None and record.get("schema") == SCHEMA, "no certification record")
    policy, wire = ctx["policy"], ctx["wire"]
    row = policy.get(ENTRY) or {}
    require(record.get("readback_entry") == ENTRY and row.get("status") == "READBACK_PASS"
            and row.get("execution_forbidden") is True
            and (row.get("readback_result") or {}).get("outcome") == "UNRESOLVED"
            and record.get("readback_summary_sha256") == row.get("result_summary_sha256"),
            "the record does not match the closed original readback in the policy")
    summary_raw = Path(ctx["record"]).joinpath("SUMMARY.json").read_bytes()
    stdout_raw = Path(ctx["record"]).joinpath("stdout.bin").read_bytes()
    require(sha(summary_raw) == record["readback_summary_sha256"] and sha(stdout_raw) == record["stdout_sha256"],
            "the record names another readback")
    require(ctx["verified"].get("outcome") == "UNRESOLVED", "the readback outcome is not UNRESOLVED")
    state, terminal = wire.get("state") or {}, wire.get("terminal")
    require(state.get("status") == "COMPLETE" and terminal is not None
            and wire.get("terminal_sha256") == state.get("result_sha256"), "the supervisor terminal is not COMPLETE")
    details = terminal["task"]["details"]
    require(terminal["task"]["status"] == "BATCH_TERMINAL"
            and (wire["evidence"].get("batch/batch_result.json") or {}).get("sha256") == details["batch_result_sha256"],
            "the batch terminal or its result differs")
    spec, _, _ = ctx["c"].task_config(ctx["target"])
    require(set(wire.get("run_evidence") or {}) == {row["run_id"] for row in spec["runs"]},
            "run evidence is not complete")
    require(wire.get("watchdog") is None, "watchdog.json exists: use the normal readback rule")
    require((wire.get("census") or {}).get("matches") == [], "the readback census found a process of the task")
    summary = json.loads(summary_raw)
    probe_ok(record, wire, summary["local_finished_at"])
    return True


def certified_acceptance(ctx):
    """The v14 acceptor's COMPLETE path on the authenticated envelope, with exactly two proofs replaced by full_check:
    the watchdog record (absent: watchdog gone in the later probe) and the readback census emptiness (unknown != 0:
    no task process in the later probe). Everything else is the acceptor's own code or a line-for-line copy of
    detached_terminal without its watchdog lines: launch binding, state/terminal SHAs, the supervisor's own clearance
    census, the task envelope, interval, bundle evidence, the COMPLETE envelope, the batch files, accept_runs (every
    per-run check) and the pre-registered selection. Returns (verified, per-run files) as the acceptor would."""
    full_check(ctx)
    import a4_action_runner_v23 as runner
    accept = runner.accept
    value, plan, target_plan, policy = ctx["wire"], ctx["plan"], ctx["target"], ctx["policy"]
    plan_sha = policy[ENTRY]["plan"]["sha256"]
    target = runner.target_identity(plan, target_plan, plan_sha, policy[TASK]["task_marker"])
    require(value["target"] == target and target["marker"] is not None, "readback target identity differs")
    for scan in (value.get("state") or {}).get("cleanup", []):
        accept.validate_cleanup_scan(scan)
    allowed = dict(accept.BATCH_FILES, **{name: 64 << 10 for name in target_plan["payload"]["files"]})
    data = accept.decode(value["evidence"], allowed)
    require(all(name in data and accept.digest(data[name]) == item["sha256"]
                for name, item in target_plan["payload"]["files"].items()), "readback batch controls differ")
    # detached_terminal without its watchdog lines
    launch = value["launch"]
    accept.remote.bind(launch, target)
    require(launch["schema"] == accept.remote.LAUNCH_SCHEMA and launch["remote_root"] == target["remote_root"]
            and value["launch_sha256"] == accept.digest(accept.canonical(launch)) and launch["stage"] == accept.c.STAGE
            and launch["limits"] == target_plan["limits"] and launch["timeouts"] == accept.timeouts(target_plan["limits"])
            and launch["files"] == accept.c.file_shas(target_plan["payload"]["files"])
            and launch["verified_files"] == accept.c.file_shas(target_plan["payload"]["bundle"]["files"]),
            "detached launch receipt does not bind the batch")
    state, body = value["state"], value["terminal"]
    accept.validate_state(state, target)
    require(state["status"] == "COMPLETE" and accept.digest(accept.canonical(state)) == value["state_sha256"]
            and accept.digest(accept.canonical(body)) == value["terminal_sha256"] == state["result_sha256"]
            and body["schema"] == accept.sup.RESULT_SCHEMA, "detached terminal SHA or identity differs")
    require(body["cleanup"] == state["cleanup"] and body["cleanup"]
            and accept.proc.clear(body["cleanup"][-1]["census"], (state["supervisor"], state["watchdog"])),
            "supervisor did not prove clearance")
    task = body["task"]
    require(task["schema"] == accept.sync_remote.RESULT_SCHEMA and task["entry"] == target["entry"]
            and task["plan_sha256"] == target["plan_sha256"] and task["remote_root"] == target["remote_root"]
            and task["action"] == "task", "original task envelope identity differs")
    accept.sync_runner.validate_interval(task, target_plan)
    require(task["verified_files"] == accept.c.file_shas(target_plan["payload"]["bundle"]["files"]),
            "task bundle evidence differs")
    details = task["details"]
    require(task["status"] == "BATCH_TERMINAL" and task["child_exit"] == 0 and task["error"] is None
            and task["artifacts"] == {} and task["task_stderr"] is None
            and set(details) == {"scheduler", "batch_result_sha256", "batch_state_sha256", "runs"}
            and details["scheduler"]["status"] == "BATCH_SCHEDULER_COMPLETE"
            and set(details["runs"]) == set(accept.c.RUN_IDS)
            and all(row["status"] in accept.RUN_CLASSES for row in details["runs"].values()),
            "batch terminal envelope differs")
    require(accept.digest(data["batch/batch_result.json"]) == details["batch_result_sha256"]
            and accept.digest(data["batch/batch_state.json"]) == details["batch_state_sha256"],
            "batch scheduler files differ from the terminal")
    rows, saved, chosen = accept.accept_runs(value, target_plan, body)
    data.update(saved)
    return ({"outcome": "COMPLETE", "diagnostic_observation": True, "eligible_for_u": False, "runs": rows,
             "selection": chosen, "certified": True}, data)


def create(probe_label):
    sys.path.insert(0, str(HERE))
    import classify_attempt_v1 as classify
    import a4_action_common_v24 as c
    ctx = classify.reverify(c.LIVE_POLICY, ENTRY)
    folder = PROBES / probe_label
    record = {"schema": SCHEMA, "readback_entry": ENTRY,
              "readback_summary_sha256": ctx["policy"][ENTRY]["result_summary_sha256"],
              "stdout_sha256": sha(Path(ctx["record"]).joinpath("stdout.bin").read_bytes()),
              "probe_label": probe_label, "probe_sha256": sha((folder / "PROBE.json").read_bytes()),
              "amendment": "v5.4 (AMENDMENT_V54_ORIGINAL_CERTIFICATION_V1.md)",
              "certified_by": "Claude Opus 5.5, by full_check on the live policy",
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    full_check(ctx, record)
    raw = (json.dumps(record, sort_keys=True, indent=1) + "\n").encode("utf-8")
    with RECORD.open("xb") as stream:
        stream.write(raw)
    print(json.dumps({"record": str(RECORD), "sha256": sha(raw)}))
    return 0


if __name__ == "__main__":
    if sys.argv[1:2] != ["create"] or len(sys.argv) != 3:
        raise SystemExit(__doc__)
    raise SystemExit(create(sys.argv[2]))
