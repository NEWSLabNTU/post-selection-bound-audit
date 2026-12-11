# -*- coding: utf-8 -*-
"""Lock the Q branch's grid after batch E's first segment, version 2 (package 1 round 2, 2026-11-13).

Registered rule (DELEGATED_DECISIONS_V5 D3 rule 6; FORMAL_GRID_CHAIN_DESIGN_V5 section 2.2), unchanged from v1:
- Q-b ([3e-5, 1e-4, 3e-4]; fallback step 2 [1e-4, 3e-4]): at least one accepted stability failure among the six Q1
  runs (an accepted NUMERIC failure, or an accepted completion failing gate 2 or 3). The other runs need not be waited
  for.
- Q-a ([1e-4, 3e-4, 1e-3]; fallback step 2 [3e-4, 1e-3]): all six Q1 runs accepted and passing gates 2 and 3.
- Otherwise UNRESOLVED (close out first, by the registered means only) or STOP_REPORT (what those means cannot close).
Non-stability outcomes never switch the grid.

What changed against lock_q_grid_v1 (4f5e1c85...; kept as the reviewed BLOCK record) and what it closes
- Codex P1 round 1 finding 1(c): v1 decided from six caller-supplied class labels. v2 never accepts a label: the six
  classes are recomputed here with eng_gates_v2.classify_segment (the only path to ACCEPTED_PASS, conflict C1) from
  the approved whole-branch plan, the U approval and the six Q1 attempt histories (e_attempt_schema_v1, conflict C3),
  so the Q1 roster, its run ids, identities, attempts and evidence are bound by construction.
- Finding 1(d): v1's stage-2 gate accepted a bare {decision, grid}. A v2 lock is a canonical record (schema
  skillformer_q_grid_lock_v2) that binds the plan SHA, the U approval sources, the Q1 roster SHA, each Q1 history's
  SHA and recomputed class, the decision, the grid, and the SHA of every preapproved stage-2 segment roster.
  `verify_lock` recomputes the whole decision from the same inputs and requires byte equality before any stage-2 row
  is admitted (the consumer recomputes; general rule I-BIND).
- Finding 7 / rule 5: evidence rereads and registered retries are explicit and derived from the histories inside
  eng_gates_v2; no count is accepted from a caller.
- Decision 7 (one lock per plan): the lock names its plan SHA; the package-2 policy ledger registers the first lock
  SHA per plan and refuses a byte-different later lock (verify_lock exposes `lock_sha256` for that registry).
- Two-tier OOM decision (2026-11-13): the user's tier-B rulings are inputs of the recomputation and are bound by SHA.
- Pending user matter "Q-b protection" (fable 5.2 consultation, matter 4): HEAD_DISCORDANT_STOP is a separate hook,
  DISABLED by default. Only a user-decided amendment may enable it (then: Q-b only when accepted stability failures
  exist on both main heads; a failure on one head while the other head's three runs all pass gives STOP_REPORT
  "head-discordant"; the lock waits until all six runs are resolved). The registered rule above applies until then.
Pure: no I/O except reading this file's and eng_gates_v2's own bytes for the tool SHAs.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import e_attempt_schema_v1 as sch
import e_roster_v1 as roster
import eng_gates_v2 as gates
from formal_data_boundary_v3 import BoundaryError, canonical, digest

SCHEMA_LOCK = "skillformer_q_grid_lock_v2"
SCHEMA_PENDING = "skillformer_q_grid_lock_pending_v2"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
Q1 = "Q1"
HEAD_DISCORDANT_STOP = False  # pending user matter; never enabled without a user-decided amendment
LOCK_KEYS = frozenset({"schema", "contract_id", "branch", "e_plan_sha256", "U", "u_approval", "q1_roster_sha256",
                       "q1_results", "decision", "grid", "fallback_step2", "stability_failures", "stage2_segments",
                       "stage2_roster_sha256", "head_discordant_stop", "lock_tool_sha256", "eng_gates_sha256"})


class LockError(BoundaryError):
    """A lock that cannot be built or does not verify."""


def _require(ok, message):
    if not ok:
        raise LockError(message)


def _file_sha(module_file):
    return hashlib.sha256(Path(module_file).resolve().read_bytes()).hexdigest()


def tool_shas():
    return {"lock_tool_sha256": _file_sha(__file__), "eng_gates_sha256": _file_sha(gates.__file__)}


def _approval_binding(approval):
    """The approval fields the lock binds (u_approval_check_v2 result)."""
    _require(isinstance(approval, dict), "the U approval is not an object")
    keys = ("selected_candidate", "U", "compute_u_sha256", "confirmation_sha256")
    _require(all(key in approval for key in keys), "the U approval lacks %s" % (keys,))
    return {key: approval[key] for key in keys}


def _history_sha(history):
    return digest(canonical(history))


def decide(classes, heads, enable_head_discordant=HEAD_DISCORDANT_STOP):
    """The registered rule over the six recomputed Q1 classes. `classes` = {run_id: class}, `heads` = {run_id: head}.
    Returns {decision, stability_failures, close_out, stop_report}. Unknown class labels are refused."""
    _require(isinstance(classes, dict) and len(classes) == 6 and set(heads) == set(classes),
             "the first Q segment has exactly six runs")
    _require(all(klass in gates.CLASSES for klass in classes.values()), "an unknown class label")
    _require(type(enable_head_discordant) is bool, "enable_head_discordant is not a bool")
    failures = sorted(run for run, klass in classes.items() if klass == "ACCEPTED_STABILITY_FAILURE")
    passed = {run for run, klass in classes.items() if klass == "ACCEPTED_PASS"}
    unresolved = {run: klass for run, klass in classes.items()
                  if klass not in ("ACCEPTED_PASS", "ACCEPTED_STABILITY_FAILURE")}
    if failures and enable_head_discordant:
        failing_heads = {heads[run] for run in failures}
        if len(failing_heads) == 1:
            other = [run for run in classes if heads[run] not in failing_heads]
            if unresolved:
                return {"decision": "UNRESOLVED", "stability_failures": failures,
                        "close_out": unresolved, "stop_report": {}}
            if all(run in passed for run in other):
                return {"decision": "STOP_REPORT", "stability_failures": failures, "close_out": {},
                        "stop_report": {"head_discordant": sorted(failing_heads)}}
        return {"decision": "Q-b", "stability_failures": failures, "close_out": {}, "stop_report": {}}
    if failures:
        return {"decision": "Q-b", "stability_failures": failures, "close_out": {}, "stop_report": {}}
    if len(passed) == 6:
        return {"decision": "Q-a", "stability_failures": [], "close_out": {}, "stop_report": {}}
    # which unresolved runs are hard stops needs their real evidence-reread counts; build_lock moves them into
    # stop_report from classify_segment's own `stops` (decide never guesses a count)
    return {"decision": "UNRESOLVED", "stability_failures": [], "close_out": dict(sorted(unresolved.items())),
            "stop_report": {}}


def _q1_classes(plan_raw, plan_sha256, approval, histories, rulings):
    result = gates.classify_segment(plan_raw, plan_sha256, approval, Q1, histories, rulings)
    _require(result["branch"] == "Q", "the plan is not a Q-branch plan")
    classes = {run: out["class"] for run, out in result["runs"].items()}
    plan = sch.strict_loads(bytes(plan_raw))
    heads = {row["run_id"]: row["head"] for row in plan["segments"][Q1]["rows"]}
    stops = result["stops"]
    return result, plan, classes, heads, stops


def build_lock(plan_raw, plan_sha256, approval, histories, rulings=None):
    """Recompute the Q1 classes and return (canonical lock bytes, record). Q-a or Q-b gives schema SCHEMA_LOCK;
    UNRESOLVED or STOP_REPORT gives SCHEMA_PENDING, which no gate accepts."""
    result, plan, classes, heads, stops = _q1_classes(plan_raw, plan_sha256, approval, histories, rulings)
    decided = decide(classes, heads)
    # stops that are not stability failures (OTHER_STOP_REPORT, evidence incomplete after its reread) stop the lock
    # unless a stability failure already locks Q-b (registered rule: the other runs need not be waited for)
    if decided["decision"] == "UNRESOLVED":
        hard = {run: klass for run, klass in stops.items() if klass != "ACCEPTED_STABILITY_FAILURE"}
        if hard:
            decided = dict(decided, decision="STOP_REPORT", stop_report=hard,
                           close_out={run: k for run, k in decided["close_out"].items() if run not in hard})
    rulings = rulings or {}
    q1_results = {run: {"class": classes[run], "history_sha256": _history_sha(histories[run]),
                        "rulings_sha256": (None if run not in rulings else digest(canonical(rulings[run])))}
                  for run in sorted(classes)}
    common = {"contract_id": CONTRACT, "branch": "Q", "e_plan_sha256": plan_sha256, "U": plan["U"],
              "u_approval": _approval_binding(approval), "q1_roster_sha256": roster.roster_sha256(plan, Q1),
              "q1_results": q1_results, "head_discordant_stop": HEAD_DISCORDANT_STOP, **tool_shas()}
    if decided["decision"] in roster.LOCK_DECISIONS:
        entry = roster.LOCK_DECISIONS[decided["decision"]]
        record = dict(common, schema=SCHEMA_LOCK, decision=decided["decision"], grid=list(entry["grid"]),
                      fallback_step2=list(entry["fallback_step2"]),
                      stability_failures=decided["stability_failures"],
                      stage2_segments=list(entry["stage2_segments"]),
                      stage2_roster_sha256={seg: roster.roster_sha256(plan, seg) for seg in entry["stage2_segments"]})
        _require(set(record) == LOCK_KEYS, "lock keys drifted")
    else:
        record = dict(common, schema=SCHEMA_PENDING, decision=decided["decision"],
                      close_out=decided["close_out"], stop_report=decided["stop_report"])
    return canonical(record), record


def verify_lock(plan_raw, plan_sha256, approval, lock_raw, histories, rulings=None):
    """Gate-side check: the lock bytes must equal a lock rebuilt now from the same plan, approval, histories and
    rulings with this tool, and must be a decided (Q-a/Q-b) lock. Returns the lock record plus lock_sha256."""
    _require(isinstance(lock_raw, (bytes, bytearray)), "the lock is not bytes")
    record = sch.strict_loads(bytes(lock_raw))
    _require(isinstance(record, dict) and record.get("schema") == SCHEMA_LOCK,
             "not a decided Q grid lock (pending locks are never admitted)")
    _require(canonical(record) == bytes(lock_raw), "the lock is not canonical bytes")
    rebuilt, _ = build_lock(plan_raw, plan_sha256, approval, histories, rulings)
    _require(rebuilt == bytes(lock_raw), "the lock does not equal the decision recomputed from its inputs")
    return dict(record, lock_sha256=digest(bytes(lock_raw)))


def check_lock_binding(plan, plan_sha256, lock_raw, approval, segment):
    """Server-side gate check (no ledger histories on the server): the pinned lock is a decided, canonical lock of
    this tool version for exactly this plan and U approval, and it unlocks `segment` with the preapproved roster.
    The full recomputation (verify_lock, with the Q1 histories) is done locally before the stage-2 batch is approved;
    the authorization pins the lock SHA that passed it. Returns the record with lock_sha256."""
    _require(isinstance(lock_raw, (bytes, bytearray)), "the lock is not bytes")
    record = sch.strict_loads(bytes(lock_raw))
    _require(isinstance(record, dict) and record.get("schema") == SCHEMA_LOCK and set(record) == LOCK_KEYS,
             "not a decided Q grid lock (pending locks are never admitted)")
    _require(record["contract_id"] == CONTRACT and record["branch"] == "Q" and record["e_plan_sha256"] == plan_sha256
             and record["U"] == plan.get("U") and record["u_approval"] == _approval_binding(approval),
             "the lock belongs to another plan, U or approval")
    _require(record["q1_roster_sha256"] == roster.roster_sha256(plan, Q1), "the lock's Q1 roster differs")
    entry = roster.LOCK_DECISIONS.get(record["decision"])
    _require(entry is not None and record["grid"] == list(entry["grid"])
             and record["fallback_step2"] == list(entry["fallback_step2"])
             and record["stage2_segments"] == list(entry["stage2_segments"]), "the lock's decision fields differ")
    _require(record["head_discordant_stop"] == HEAD_DISCORDANT_STOP and record["lock_tool_sha256"] ==
             tool_shas()["lock_tool_sha256"] and record["eng_gates_sha256"] == tool_shas()["eng_gates_sha256"],
             "the lock was built by another tool version or setting")
    admits(record, plan, segment)
    return dict(record, lock_sha256=digest(bytes(lock_raw)))


def admits(lock_record, plan, segment):
    """Whether a verified lock admits rows of `segment`: the segment is one of the lock's stage-2 segments and its
    roster is the preapproved one."""
    _require(isinstance(segment, str) and roster.SEGMENT_LOCK.get(segment) == lock_record.get("decision"),
             "the segment is not unlocked by this decision")
    _require(segment in lock_record["stage2_segments"]
             and lock_record["stage2_roster_sha256"].get(segment) == roster.roster_sha256(plan, segment),
             "the stage-2 roster differs from the one the lock preapproved")
    return True
