# -*- coding: utf-8 -*-
"""The next step of the diagnostic rerun sequence (design RERUN_CHAIN_DESIGN_V10_1.md §3.1, §3.2; time-limit
amendment v5 §3-§4 with addendum v5.1).

Inputs: the policy (live or a copy). It classifies the original readback and every rerun attempt with an accepted
terminal readback (classify_attempt_v1), accounts for every rerun ledger entry by state, applies amendment §4 (run
states, candidate states, selection table) and outputs exactly one of:
  NEXT_ATTEMPT(R, k) | AWAIT_READBACK(entry, i) | SELECT_L | SELECT_Q | STOP_3_4_3 | STOPPED_EXHAUSTED | REPORT_USER
together with the per-run table and the ledger view SHA the launch manifest must pin.
Run states (amendment §4.1): pass / definite_fail / pending / exhausted. Candidate (§4.2): out > stopped > pass >
pending. Order (§3.4): lraw1001-1003, lout1001-1003, qraw1001-1003, qout1001-1003; Q is decided only after L is out.
Code review round 1, item 6: every ledger-view entry must belong to a task reservation with contiguous readbacks;
a reservation of a run whose original class allows none, a locked or open readback, a readback chain the gate's
predecessor rule would not have admitted, or a terminal release by anything but the last readback -> REPORT_USER;
AWAIT_READBACK(i >= 2) is announced only when `predecessor_eligible` (the gate's own check) accepts it.
It decides nothing beyond the registered rules.
usage: python -I -B amended_state_v1.py <policy.json> <output.json (new file)>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402
import classify_attempt_v1 as classify  # noqa: E402

ORDER = {"L": [r for r in c.LQ_RUN_IDS if r[0] == "l"], "Q": [r for r in c.LQ_RUN_IDS if r[0] == "q"]}
EXCEPTION = {"一", "二", "三"}


def run_state_from_class(klass):
    if klass == "PASS":
        return "pass"
    if klass in {"DEFINITE_FAIL", "四"}:
        return "definite_fail"
    if klass in EXCEPTION:
        return "exception"
    raise ValueError("unexpected class " + str(klass))


def account(policy):
    """Every rerun ledger entry (design §3.1 view) belongs to a task reservation, and each task's readbacks are
    exactly r1..rn (code review round 1, item 6). Returns ({task: [readback names]}, reason or None)."""
    tasks = {}
    for name in policy:
        if c.TASK_PATTERN.fullmatch(name):
            tasks[name] = []
    for name in sorted(policy):
        match = c.READBACK_PATTERN.fullmatch(name)
        if match:
            if match.group(1) not in tasks:
                return tasks, "readback %s has no task entry" % name
            tasks[match.group(1)].append(int(match.group(2)))
        elif c.VIEW_PATTERN.fullmatch(name) and name not in tasks:
            return tasks, "ledger entry %s is outside the table" % name
    out = {}
    for task, indices in tasks.items():
        if sorted(indices) != list(range(1, len(indices) + 1)):
            return tasks, "readbacks of %s are not contiguous from r1" % task
        out[task] = c.task_entry_identity(task)["readbacks"][:len(indices)]
    return out, None


def readback_chain_ok(policy, entry, names, record_root):
    """Each readback after the first was admitted under the gate's own predecessor rule; returns a reason or None."""
    identity = c.task_entry_identity(entry)
    target_plan = policy[entry].get("plan")
    for index in range(2, len(names) + 1):
        try:
            c.predecessor_eligible(policy, identity, index, target_plan, record_root)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            return "%s: %s" % (names[index - 1], exc)
    return None


def decide(policy_path, record_root=None):
    """record_root: the rerun chain's A4_ACTIONS folder; required for a policy copy."""
    policy_path = Path(policy_path).resolve()
    policy, _ = c.read_policy(policy_path)
    if record_root is None:
        c.require(policy_path == c.LIVE_POLICY.resolve(), "a policy copy needs its record root")
        record_root = c.HERE / "A4_ACTIONS"
    record_root = Path(record_root)
    out = {"schema": "skillformer_rerun_amended_state_v1", "view_sha256": c.ledger_view_sha(policy),
           "runs": {}, "report": []}

    def finish(outcome, **extra):
        out.update(outcome=outcome, **extra)
        return out
    original = policy.get(c.ORIGINAL_READBACK, {})
    import original_certification_v1 as certification  # amendment v5.4: or a certified completion
    if not (original.get("status") == "READBACK_PASS"
            and ((original.get("readback_result") or {}).get("outcome") == "COMPLETE"
                 or certification.light_check(policy))):
        return finish("REPORT_USER", reason="the original readback has not completed with COMPLETE")
    tasks, problem = account(policy)
    if problem:
        return finish("REPORT_USER", reason=problem)
    try:  # fable-5.2 review note 5 (v5.4): a failed certification or classification reports, never crashes
        base = classify.classify(policy_path, c.ORIGINAL_READBACK)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        return finish("REPORT_USER", reason="the original readback does not classify: %s" % str(exc)[:200])
    out["original_classification"] = {"readback_summary_sha256": base["readback_summary_sha256"],
                                      "runs": {k: v["class"] for k, v in base["runs"].items()}}
    flags = [(k, f) for k, v in base["runs"].items() if k in c.LQ_RUN_IDS for f in v.get("report_user", [])]
    if flags:
        return finish("REPORT_USER", reason="original-batch evidence needs the user before use", flags=flags)
    active = []
    for run in c.LQ_RUN_IDS:
        klass = base["runs"][run]["class"]
        row = {"original_class": klass, "original_state": run_state_from_class(klass), "attempt": None}
        found = c.reservations(policy, run, record_root)
        if any(state is None for _, state in found.values()):
            return finish("REPORT_USER", reason="a reservation of %s is in a state outside the ledger table" % run)
        if found and row["original_state"] != "exception":
            return finish("REPORT_USER", reason="%s has a reservation but its original class %s allows none"
                          % (run, klass))
        for entry, state in found.values():
            if state in c.NO_CONTACT and tasks[entry]:
                return finish("REPORT_USER", reason="no-contact reservation %s has readbacks" % entry)
            if state == "IN_PROGRESS":
                return finish("REPORT_USER", reason="an action is in progress: " + entry)
        if row["original_state"] == "exception":
            contact = {k: v for k, v in found.items() if v[1] in c.CONTACT}
            if len(contact) > 1:
                return finish("REPORT_USER", reason="more than one contact reservation for " + run)
            if contact:
                k, (entry, state) = next(iter(contact.items()))
                if k != max(found):
                    return finish("REPORT_USER", reason="a reservation after the contact one exists for " + run)
                names = tasks[entry]
                broken = readback_chain_ok(policy, entry, names, record_root)
                if broken:
                    return finish("REPORT_USER", reason="readback sequence not admissible under the gate rule: "
                                  + broken)
                if state == "LAUNCH_ACTIVE":
                    active.append((run, entry, names))
                    row["state"] = "pending"
                else:
                    released = (policy[entry].get("terminal_by_readback") or {}).get("readback_entry")
                    if not names or released != names[-1]:
                        return finish("REPORT_USER", reason="%s was released by %s, not by its last readback"
                                      % (entry, released))
                    # both terminal states go through the classifier's re-verification of the releasing readback
                    # (closed READBACK_PASS, pinned summary, re-run acceptor, exact artifacts, the target's terminal
                    # registration); any failure or a different outcome stops selection (round 2 item 7)
                    try:
                        report = classify.classify(policy_path, released)
                        klass2 = report["runs"][run]["class"]
                    except (ValueError, KeyError, TypeError, OSError) as exc:
                        return finish("REPORT_USER", reason="terminal readback %s does not re-verify: %s"
                                      % (released, str(exc)[:200]))
                    expected = (policy[entry].get("terminal_by_readback") or {}).get("outcome")
                    if report.get("outcome") != expected or (
                            state == "TERMINAL_CERTIFIED_NO_RUN_EVIDENCE" and klass2 != "四"):
                        return finish("REPORT_USER", reason="terminal registration of %s differs from its readback"
                                      % entry)
                    row["attempt"] = {"entry": entry, "readback": released, "class": klass2,
                                      "report_user": report["runs"][run].get("report_user", [])}
                    if klass2 == "UNCLASSIFIED_CLOCK_STOP" or row["attempt"]["report_user"]:
                        out["runs"][run] = row
                        return finish("REPORT_USER", reason="evidence of %s needs the user" % entry,
                                      runs=out["runs"])
                    s = run_state_from_class(klass2)
                    row["state"] = "exhausted" if s == "exception" else s
            else:
                row["state"] = "pending"
                row["next_k"] = (max(found) + 1) if found else 1
        else:
            row["state"] = row["original_state"]
        out["runs"][run] = row
    if len(active) > 1:
        return finish("REPORT_USER", reason="more than one launch is active: " + ", ".join(e for _, e, _ in active))
    if active:
        run, entry, names = active[0]
        if names:
            last = policy[names[-1]]
            if not (last.get("execution_forbidden") is True and last.get("active_action") is None
                    and last.get("completed_action") == "task-readback"):
                return finish("REPORT_USER", reason="readback %s is locked or open but not closed" % names[-1])
        nxt = len(names) + 1
        if nxt > 3:
            return finish("REPORT_USER", reason="three readbacks without terminal acceptance: " + entry)
        if nxt >= 2:
            try:  # the gate's own rule: the next readback must be admissible before it is announced
                c.predecessor_eligible(policy, c.task_entry_identity(entry), nxt, policy[entry].get("plan"),
                                       record_root)
            except (ValueError, KeyError, TypeError, OSError) as exc:
                return finish("REPORT_USER", reason="%s would be refused by the gate: %s" % (names[-1], exc))
        return finish("AWAIT_READBACK", entry=entry, readback_index=nxt)

    def candidate(name):
        states = [out["runs"][r]["state"] for r in ORDER[name]]
        if "definite_fail" in states:
            return "out"
        if "exhausted" in states:
            return "stopped"
        if all(s == "pass" for s in states):
            return "pass"
        return "pending"
    cand = {"L": candidate("L"), "Q": candidate("Q")}
    out["candidates"] = cand

    def next_attempt(name):
        run = next(r for r in ORDER[name] if out["runs"][r]["state"] == "pending")
        k = out["runs"][run]["next_k"]
        if k > 3:
            return finish("REPORT_USER", reason="a fourth reservation would be needed for " + run)
        return finish("NEXT_ATTEMPT", run_id=run, k=k)
    if cand["L"] == "pass":
        return finish("SELECT_L", handoff=handoff(out, "L"))
    if cand["L"] == "stopped":
        return finish("STOPPED_EXHAUSTED", reason="L stopped (an extra attempt exhausted)")
    if cand["L"] == "pending":
        return next_attempt("L")
    if cand["Q"] == "pass":
        return finish("SELECT_Q", handoff=handoff(out, "Q"))
    if cand["Q"] == "out":
        return finish("STOP_3_4_3", reason="both candidates out")
    if cand["Q"] == "stopped":
        return finish("STOPPED_EXHAUSTED", reason="L out and Q stopped")
    return next_attempt("Q")


def handoff(out, name):
    """Amendment §5.2: the accepted attempt of each run; the seed-1001 raw and output_only runs for U."""
    rows = {r: out["runs"][r] for r in ORDER[name]}
    return {"candidate": name,
            "accepted_attempts": {r: (row["attempt"] or {"entry": "original", "class": row["original_class"]})
                                  for r, row in rows.items()},
            "u_runs": {"raw_waypoint": name.lower() + "raw1001", "output_only_frozen_D": name.lower() + "out1001"}}


def main(argv):
    policy, target = argv
    result = decide(policy)
    raw = (json.dumps(result, sort_keys=True, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    with Path(target).open("xb") as stream:
        stream.write(raw)
    print(result["outcome"], {k: result[k] for k in ("run_id", "k", "entry", "readback_index", "reason") if k in result})
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
