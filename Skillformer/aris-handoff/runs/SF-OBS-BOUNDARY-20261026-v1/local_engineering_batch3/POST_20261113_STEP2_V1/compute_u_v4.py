# -*- coding: utf-8 -*-
"""U by the complete-schedule doubling test of amendment v6.1 (v4; step 2, 2026-11-14; local only: no SSH, no policy
write; writes exactly the new output files it is given).

Governing text: amendment v6.1 (AMENDMENT_REQUEST.md, user-decided 2026-11-13T13:51:50Z "Adopt, U_max 38,400"; Codex
method review PASS, CODEX_REVIEW_ATTEMPT7), bound here by its verbatim excerpt AMENDMENT_V6_ENTRY_EXCERPT_V2.md
(sha256 96ddd879...). The registered updates_U text in preregistration.json is not this rule (v6.1: it is rewritten
only by the step-2 preregistration write); this tool therefore binds the excerpt, not the preregistration text.

Rule (v6.1 items 1-7), implemented exactly:
- U_max = 38,400; U is 19,200 or 38,400.
- H arm (item 2): the six accepted Q attempts at 19,200 updates (qraw1001-1003, qout1001-1003), read ONLY through the
  reviewed paths of compute_u_v3 (imported and pinned, CODEX_REVIEW_ATTEMPT5 PASS): the handoff regenerated from the
  live policy with amended_state_v1 and byte-compared to the given snapshot; per run the accepted attempt's verified
  readback (classify_attempt_v1.reverify for a rerun; for qraw1001 the original-site helper in its own process with the
  v5.4 certified acceptance). compute_u_v3's load_curve conditions apply, generalized from seed 1001 to the run's seed
  (row COMPLETE, no evidence failure, gate pass; curve SHA = the row's pin; schema; identity head/seed/19,200/960;
  complete 960-step grid; finite non-negative ADE; curve = row), plus the request binding: diagnostic_variant Q, head,
  seed, learning rate 3e-4 (= the calibration rate; v6.1 item 3).
- 2H arm (items 3, 6, 7): the separately approved pre-U calibration batch. Its six rows must be the registered
  calibration roster (e_roster_v1.check_calibration_rows; plan schema skillformer_ucal_plan_v1 binding the same
  excerpt). The class of every row is eng_gates_v2.classify_calibration on the frozen attempt histories
  (e_attempt_schema_v1) with the user's tier-B rulings: item 6 gates (diagnostic_gates, horizon 38,400, alarm strictly
  after 7,680) and item 7 failure handling. Any stop (CAL_STOP_STABILITY, STOP_REPORT, STOP_REPORT_USER_RULING) gives
  STOPPED_REPORT (no U). A row still pending (retry, requeue, awaiting evidence, not run) is refused: no output.
  For EVERY row whose last attempt was accepted (completed or failed), its evidence is re-verified here before any
  outcome is decided, never taken from the history alone (Codex ATTEMPT10 blocking 1): the request bytes hash to the
  attempt's request_sha256 and name this plan, row and attempt; a completed attempt needs the parent's completion
  receipt for exactly this request, the matching observed checkpoint, stabilization_artifacts_v8.complete_run_evidence
  (provenance, curve, prefix product, rescale log, recorder rows bit-identical to the accepted history, the current
  preregistration) and recomputed gate inputs bit-equal to the attempt's; a failed attempt has no receipt and needs
  stabilization_artifacts_v8.failed_run_evidence (failure record, curve, log, provenance when returned, recorder files,
  observed checkpoint) with the verified failure projection bit-equal to the attempt's. Missing, inconsistent or
  unverifiable evidence refuses, so no stability stop or pass is ever emitted from unverified bytes. Rows in an
  operational state (not started, transport, unknown, awaiting or incomplete evidence) carry no evidence.
- Metric (item 4): m = the lowest V0 ADE over the run's 20 scheduled evaluations (step 0 excluded); earliest on ties.
- Decision (item 5): per head h and seed s, g_hs = (m_hs(19,200) - m_hs(38,400)) / m_hs(19,200); G_h = median of the
  three seeds; U = 19,200 iff G_raw < 0.01 and G_out < 0.01 (strict), else U = 38,400 ("U_max; plateau not
  demonstrated"); negative g counts as is; any m(19,200) = 0 -> STOPPED_REPORT.
Output: exactly the v4 contract frozen in u_approval_check_v2 (aedd54ac..., Codex P1 PASS): {schema, status,
selected_candidate, U, U_max, rule, per_seed, per_head_G, h_arm, calibration_arm, amendment_excerpt, tool}, canonical
JSON, no clock values (reproducible). Items 8-10 (report-only quantities and disclosures) go to a separate report file
that binds the output's SHA-256; they never enter the decision.
usage: python -I -B compute_u_v4.py h-arm <handoff snapshot> <report json (new)>
       python -I -B compute_u_v4.py compute <handoff snapshot> <calibration inputs json> <output json (new)>
                                            <report json (new)>
"""
from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compute_u_v3 as v3  # noqa: E402  (reviewed H-arm paths; pinned below)

CHAIN = v3.CHAIN
TOOLS = HERE.parents[3] / "tools"
V3_SHA256 = "d7024fc677fc64fca431c754c5056822d7ce4906f180a8e013fa23b02a97fd12"
EXCERPT = HERE / "AMENDMENT_V6_ENTRY_EXCERPT_V2.md"
EXCERPT_SHA256 = "96ddd87924c0d8ce2ceb7e3267e3dee7d71c4f6d65cd5ac8effd1fd7f01beaf6"
PINNED_P1 = {  # package-1 modules as approved (CODEX_REVIEW_ATTEMPT9 PASS)
    "failure_kind_v1.py": "16a63b0fcb1a068b511104c153104ca4e68d817f1466c125b3ee3bba8a53511c",
    "e_roster_v1.py": "dc6f6b585f2b35765ef2b96a6a248f8b38dedf7933fa999b24fde771901782a3",
    "e_attempt_schema_v1.py": "e4515a419048df6065f6743ec714325a2b8ed953f42f8939612d80a295f42e01",
    "eng_gates_v2.py": "ec5d9944a9d061d098704bdf9c4a07e7b947ec8f61fd0a639857353da14f7e55",
    "stabilization_artifacts_v8.py": "bbc85e7e988ef51e20d47f883b87f2f36ca4c81b1954ef97df85c9640c1e62ac",
}
SCHEMA = "skillformer_u_rule_application_v4"
REPORT_SCHEMA = "skillformer_u_doubling_report_v1"
INPUTS_SCHEMA = "skillformer_u_calibration_inputs_v1"
INPUT_KEYS = frozenset({"schema", "plan", "histories", "rulings", "runs"})
RUN_INPUT_KEYS = frozenset({"request", "completion", "returned", "observed_checkpoint_sha256"})
RULE = "amendment v6.1"
CANDIDATE = "Q"
H, H2, U_MAX = 19200, 38400, 38400
H_INTERVAL, H2_INTERVAL = 960, 1920
THRESHOLD = 0.01
CAL_LR = 3e-4
HEADS = ("raw_waypoint", "output_only_frozen_D")
SEEDS = (1001, 1002, 1003)
SHORT = {"raw_waypoint": "raw", "output_only_frozen_D": "out"}
STATUSES = ("U_SELECTED_H", "U_SELECTED_UMAX", "STOPPED_REPORT")
COMPLETION_SCHEMA = "skillformer_training_completion_v3"

URuleError = v3.URuleError
require = v3.require
sha = v3.sha
canonical = v3.canonical


def h_run_id(head, seed):
    return "q%s%d" % (SHORT[head], seed)


def check_pins():
    require(sha(Path(v3.__file__).resolve().read_bytes()) == V3_SHA256, "compute_u_v3 differs from its pin")
    v3.check_pins()
    for name, expected in PINNED_P1.items():
        require(sha((CHAIN / name).read_bytes()) == expected, "package-1 module differs from its pin: " + name)
    raw = EXCERPT.read_bytes()
    require(sha(raw) == EXCERPT_SHA256, "the amendment v6.1 excerpt differs from its pin")
    return {"path": str(EXCERPT), "sha256": EXCERPT_SHA256}


def p1_modules():
    for folder in (CHAIN, TOOLS):
        if str(folder) not in sys.path:
            sys.path.insert(0, str(folder))
    import e_attempt_schema_v1 as sch
    import e_roster_v1 as roster
    import eng_gates_v2 as gates
    import stabilization_artifacts_v8 as art
    for module in (sch, roster, gates, art):
        require(Path(module.__file__).resolve().parent == CHAIN, module.__name__ + " imported from another folder")
    return sch, roster, gates, art


def minimum(points, interval, horizon, label):
    """(m, update): the lowest V0 ADE of the 20 scheduled evaluations (step 0 excluded), earliest on ties."""
    require(isinstance(points, list) and [p.get("update") for p in points] == list(range(interval, horizon + 1, interval)),
            label + ": not the complete grid of 20 scheduled evaluations")
    values = [p.get("V0_ADE") for p in points]
    require(all(type(v) is float and math.isfinite(v) and v >= 0.0 for v in values),
            label + ": a V0 ADE is not a finite non-negative float")
    best = min(range(len(values)), key=lambda i: (values[i], i))
    return values[best], points[best]["update"]


# ---------------------------------------------------------------------------------------------------------------
# H arm

def load_h_curve(run_id, head, seed, row, raw, request):
    """compute_u_v3.load_curve with the run's own seed, plus the calibration-rate binding (v6.1 items 2-3)."""
    require(row.get("class") == "COMPLETE", "H run is not COMPLETE: " + run_id)
    require("evidence_failure" not in row, "H run has an evidence failure: " + run_id)
    require((row.get("gate") or {}).get("pass") is True, "H run did not pass the section 3.4 gates: " + run_id)
    require(sha(raw) == (row.get("evidence_sha256") or {}).get(v3.CURVE_PIN),
            "returned prefix curve differs from the readback pin: " + run_id)
    curve = v3.strict_json(raw, "prefix curve " + run_id)
    identity = curve.get("identity") or {}
    require(curve.get("schema") == "skillformer_calibration_prefix_v1"
            and curve.get("status") == "CALIBRATION_PREFIX_ONLY", "prefix curve schema differs: " + run_id)
    require(identity.get("head") == head and identity.get("seed") == seed and identity.get("updates") == H
            and identity.get("interval") == H_INTERVAL, "prefix curve identity differs: " + run_id)
    validations = curve.get("validations")
    m, update = minimum(validations, H_INTERVAL, H, "H run " + run_id)
    require(validations == row.get("validations"), "prefix curve differs from the readback row: " + run_id)
    require(request.get("diagnostic_variant") == CANDIDATE and request.get("head") == head
            and request.get("seed") == seed and request.get("learning_rate") == identity.get("learning_rate") == CAL_LR,
            "authenticated request does not name candidate Q, this head, this seed and rate 3e-4: " + run_id)
    return {"run_id": run_id, "head": head, "seed": seed, "prefix_curve_sha256": sha(raw), "m": m, "m_update": update}


def h_arm(snapshot_path):
    result, handoff_source, c = v3.regenerate_handoff(snapshot_path)
    require(result.get("outcome") == "SELECT_Q", "the handoff does not select candidate Q: U is not computed")
    handoff = result.get("handoff") or {}
    require(handoff.get("candidate") == CANDIDATE, "handoff candidate differs from Q")
    attempts = handoff.get("accepted_attempts") or {}
    policy_path = Path(c.LIVE_POLICY).resolve()
    runs, reference = {}, None
    for head in HEADS:
        for seed in SEEDS:
            run_id = h_run_id(head, seed)
            attempt = attempts.get(run_id)
            require(isinstance(attempt, dict) and attempt.get("class") == "PASS",
                    "the accepted attempt of %s is missing or not PASS" % run_id)
            if attempt.get("entry") == "original":
                row, raw, request, source, ref = v3.original_export(run_id, policy_path)
                reference = reference or ref
            else:
                row, raw, request, source = v3.rerun_export(run_id, attempt, policy_path)
            run = load_h_curve(run_id, head, seed, row, raw, request)
            runs[run_id] = dict(run, source=source, request_training=request)
    return runs, handoff_source, reference


# ---------------------------------------------------------------------------------------------------------------
# 2H arm (the pre-U calibration batch)

def _pinned(item, label, cap=64 << 20):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"}, label + ": pin fields differ")
    path = Path(item["path"])
    require(path.is_absolute() and path.is_file(), label + ": pinned file missing")
    raw = path.read_bytes()
    require(len(raw) <= cap and sha(raw) == item["sha256"], label + ": file differs from its pin")
    return raw


def _request(item, last, run_id, row, plan_sha, sch):
    request_raw = _pinned(item["request"], run_id + " request")
    require(sha(request_raw) == last["request_sha256"], run_id + ": the request is not the last attempt's")
    request = sch.strict_loads(request_raw)
    spec = request.get("training") or {}
    require(request.get("e_run_id") == run_id and (request.get("e_plan") or {}).get("sha256") == plan_sha
            and request.get("attempt_id") == last["attempt_id"]
            and spec.get("q") == row["q"] and spec.get("head") == row["head"]
            and spec.get("learning_rate") == row["learning_rate"] and spec.get("seed") == row["seed"]
            and spec.get("updates") == row["updates"] == H2 and spec.get("attention") == row["attention"],
            run_id + ": the request names another plan, row, attempt or training block")
    return request, spec


def _returned(item, run_id, art):
    pins = item["returned"]
    require(isinstance(pins, dict) and set(pins) <= set(art.RETURNED_PATHS), run_id + ": returned evidence paths differ")
    return {path: _pinned(pin, run_id + " " + path) for path, pin in pins.items()}


def verify_row(run_id, row, last, item, plan_sha, prereg_sha256, sch, art):
    """Re-verify the evidence behind an accepted attempt (Codex ATTEMPT10 blocking 1): the class emitted for a row is
    never taken from its history alone.
    - COMPLETE_ACCEPTED: request, completion receipt, provenance, observed checkpoint, artifacts v8
      complete_run_evidence, and recomputed gate inputs bit-equal to the history's (the gates are then the ones the
      classifier evaluated: a PASS or a gate failure rests on verified evidence).
    - FAILED_ACCEPTED: request, no completion receipt, artifacts v8 failed_run_evidence (failure record, curve, rescale
      log, provenance when returned, recorder files, observed checkpoint.pt), and the verified failure projection
      bit-equal to the history's (a NUMERIC stop or an OTHER failure rests on its verified record).
    Any missing, inconsistent or unverifiable evidence refuses: no class, and no instability, is emitted from unverified
    bytes."""
    require(isinstance(item, dict) and set(item) == RUN_INPUT_KEYS, run_id + ": evidence fields differ")
    request, spec = _request(item, last, run_id, row, plan_sha, sch)
    returned = _returned(item, run_id, art)
    status2 = last["stage2"]["status"]
    observed = item["observed_checkpoint_sha256"]
    require(observed is None or (isinstance(observed, str) and len(observed) == 64),
            run_id + ": observed checkpoint SHA malformed")
    if status2 == "COMPLETE_ACCEPTED":
        require(item["completion"] is not None, run_id + ": a completed attempt needs its completion receipt")
        completion_raw = _pinned(item["completion"], run_id + " completion receipt")
        completion = sch.strict_loads(completion_raw)
        require(isinstance(completion, dict) and completion.get("schema") == COMPLETION_SCHEMA
                and completion.get("status") == "ACCEPTED_BY_PARENT_SUPERVISOR"
                and completion.get("parent_supervision") == "SUCCESS" and completion.get("child_exit_code") == 0
                and completion.get("attempt_id") == request["attempt_id"]
                and completion.get("request_sha256") == last["request_sha256"],
                run_id + ": the completion receipt does not accept this request")
        require(art.PROVENANCE_PATH in returned
                and sha(returned[art.PROVENANCE_PATH]) == completion.get("provenance_sha256"),
                run_id + ": the provenance is not the one the receipt accepted")
        require(observed == completion.get("checkpoint_sha256"),
                run_id + ": the observed checkpoint.pt is not the one the receipt accepted")
        evidence = art.complete_run_evidence(returned, spec, prereg_sha256, request["attempt_id"], request.get("codec"),
                                             checkpoint_sha256=completion.get("checkpoint_sha256"))
        require(evidence["status"] == "ACCEPTED", run_id + ": evidence not accepted: %s" % evidence["reason"])
        require(art.bitwise_equal(evidence["gate_inputs"], last["gate_inputs"]),
                run_id + ": the recomputed gate inputs differ from the attempt's")
        m, update = minimum(evidence["gate_inputs"]["validations"], H2_INTERVAL, H2, "calibration run " + run_id)
        return {"verified": "COMPLETE", "request_sha256": last["request_sha256"],
                "completion_sha256": sha(completion_raw), "provenance_sha256": evidence["provenance_sha256"],
                "checkpoint_sha256": evidence["checkpoint_sha256"], "m": m, "m_update": update}
    require(status2 == "FAILED_ACCEPTED", run_id + ": no evidence path for stage-2 status " + str(status2))
    require(item["completion"] is None, run_id + ": a failed attempt cannot carry a completion receipt")
    evidence = art.failed_run_evidence(returned, spec, prereg_sha256, request["attempt_id"], request.get("codec"),
                                       with_recorder=True, checkpoint=observed)
    require(evidence["status"] == "ACCEPTED", run_id + ": failure evidence not accepted: %s" % evidence["reason"])
    require(art.bitwise_equal(evidence["failure"], last["failure"]),
            run_id + ": the verified failure differs from the attempt's failure projection")
    return {"verified": "FAILED", "request_sha256": last["request_sha256"],
            "failure_record_sha256": evidence["failure"]["record_sha256"],
            "failure_class": evidence["failure"]["failure_class"], "failure_kind": evidence["failure"]["failure_kind"]}


def calibration_arm(inputs_path, prereg_sha256):
    """The 2H arm. Every row whose last attempt was accepted (completed or failed) is re-verified BEFORE any outcome is
    decided (verify_row); rows in an operational state (not started, transport, unknown, awaiting or incomplete
    evidence) carry no evidence and stay report or pending states. Then: any stop -> STOP; any pending row -> refuse;
    otherwise every row must be CAL_PASS on verified completed evidence."""
    sch, roster, gates, art = p1_modules()
    bundle = v3.strict_json(Path(inputs_path).read_bytes(), "calibration inputs")
    require(isinstance(bundle, dict) and set(bundle) == INPUT_KEYS and bundle["schema"] == INPUTS_SCHEMA,
            "calibration inputs keys or schema differ")
    plan_raw = _pinned(bundle["plan"], "calibration plan")
    plan = sch.strict_loads(plan_raw)
    plan_sha = sha(plan_raw)
    require(isinstance(plan, dict) and plan.get("schema") == roster.PLAN_SCHEMA_UCAL
            and plan.get("candidate") == CANDIDATE
            and (plan.get("amendment_excerpt") or {}).get("sha256") == EXCERPT_SHA256,
            "not a calibration plan of candidate Q binding the amendment v6.1 excerpt")
    index = roster.check_calibration_rows(plan["rows"])
    histories = sch.strict_loads(_pinned(bundle["histories"], "attempt histories"))
    rulings = None if bundle["rulings"] is None else sch.strict_loads(_pinned(bundle["rulings"], "tier-B rulings"))
    classes = gates.classify_calibration(plan_sha, plan["rows"], histories, rulings)
    runs = bundle["runs"]
    require(isinstance(runs, dict) and set(runs) <= set(index), "evidence names a run outside the calibration rows")
    arm = {}
    for run_id, row in sorted(index.items()):
        out = classes["runs"][run_id]
        require(out.get("cause") != "EVIDENCE_PROBLEM",
                run_id + ": the history itself is an evidence problem: %s" % out.get("detail"))
        arm[run_id] = {"class": out["class"], "cause": out.get("cause"), "instability": out.get("instability"),
                       "retries_used": out.get("retries_used"), "last_attempt_id": out.get("last_attempt_id"),
                       "head": row["head"], "seed": row["seed"]}
        identity = sch.history_identity(roster.PLAN_SCHEMA_UCAL, plan_sha, roster.CALIBRATION_SEGMENT, row,
                                        roster.CALIBRATION_ATTENTION)
        checked = gates.validate_history(histories[run_id], identity, (rulings or {}).get(run_id))
        last = checked["attempts"][-1] if checked["attempts"] else None
        accepted = (last is not None and not last["transport_failed"] and last["stage2"] is not None
                    and last["stage2"]["status"] in ("COMPLETE_ACCEPTED", "FAILED_ACCEPTED"))
        if accepted:  # the class rests on this attempt's evidence: verify it before anything is emitted
            require(run_id in runs, run_id + ": the evidence of the accepted last attempt is missing")
            arm[run_id].update(verify_row(run_id, row, last, runs[run_id], plan_sha, prereg_sha256, sch, art))
        else:
            require(run_id not in runs, run_id + ": evidence given for an attempt that was not accepted")
    if classes["stops"]:
        return "STOP", arm, classes, plan_sha
    require(not classes["pending"], "the calibration batch is not finished (pending: %s); no U output"
            % sorted(classes["pending"]))
    require(classes["all_pass"] is True and all(item.get("verified") == "COMPLETE" for item in arm.values()),
            "the calibration batch did not pass every row on verified completed evidence")
    return "PASS", arm, classes, plan_sha


# ---------------------------------------------------------------------------------------------------------------
# Decision (item 5)

def decide(minima):
    """minima = {head: {seed: (m_H, m_2H)}}. Returns (status, U, per_seed, per_head_G); STOPPED_REPORT on m_H = 0."""
    require(set(minima) == set(HEADS) and all(set(minima[h]) == set(SEEDS) for h in HEADS),
            "minima must cover both heads and the three seeds exactly")
    if any(minima[h][s][0] == 0.0 for h in HEADS for s in SEEDS):
        return "STOPPED_REPORT", None, {}, {}
    per_seed, G = {}, {}
    for head in HEADS:
        per_seed[head] = {}
        for seed in SEEDS:
            m_h, m_2h = minima[head][seed]
            per_seed[head][str(seed)] = {"m_H": m_h, "m_2H": m_2h, "g": (m_h - m_2h) / m_h}
        G[head] = sorted(item["g"] for item in per_seed[head].values())[1]
    selected = all(G[head] < THRESHOLD for head in HEADS)
    return ("U_SELECTED_H", H, per_seed, G) if selected else ("U_SELECTED_UMAX", U_MAX, per_seed, G)


def tool_record():
    return {"compute_u_v4_sha256": sha(Path(__file__).resolve().read_bytes())}


def preregistration_source():
    """The current preregistration file; every calibration provenance must name its SHA-256."""
    return {"path": str(v3.PREREGISTRATION), "sha256": sha(v3.PREREGISTRATION.read_bytes())}


def compute(snapshot_path, inputs_path):
    excerpt = check_pins()
    prereg = preregistration_source()
    prereg_sha = prereg["sha256"]
    h_runs, handoff_source, reference = h_arm(snapshot_path)
    cal_state, cal_arm, classes, plan_sha = calibration_arm(inputs_path, prereg_sha)
    h_pins = {run_id: {k: run[k] for k in ("head", "seed", "prefix_curve_sha256", "m", "m_update")}
              | {"source": run["source"]} for run_id, run in sorted(h_runs.items())}
    if cal_state == "STOP":
        status, U, per_seed, G = "STOPPED_REPORT", None, {}, {}
        stop = {"cause": "calibration stop (v6.1 item 7)", "stops": classes["stops"]}
    else:
        by_key = {(run["head"], run["seed"]): run for run in cal_arm.values()}
        minima = {head: {seed: (h_runs[h_run_id(head, seed)]["m"], by_key[(head, seed)]["m"]) for seed in SEEDS}
                  for head in HEADS}
        status, U, per_seed, G = decide(minima)
        stop = {"cause": "m(19,200) = 0 (v6.1 item 5)"} if status == "STOPPED_REPORT" else None
    output = {"schema": SCHEMA, "status": status, "selected_candidate": CANDIDATE, "U": U, "U_max": U_MAX,
              "rule": RULE, "per_seed": per_seed, "per_head_G": G, "h_arm": h_pins, "calibration_arm": cal_arm,
              "amendment_excerpt": excerpt, "tool": tool_record()}
    raw = canonical(output)
    report = {"schema": REPORT_SCHEMA, "output_sha256": sha(raw), "status": status, "stop": stop,
              "handoff": handoff_source, "calibration_plan_sha256": plan_sha,
              "preregistration": dict(prereg, note="named by every calibration provenance; its updates_U text "
                                                   "is the old rule"),
              "report_only": report_only(h_runs, cal_arm) if cal_state == "PASS" else None,
              "original_screening_reference": reference, "disclosures": DISCLOSURES,
              "tool": dict(tool_record(), compute_u_v3_sha256=V3_SHA256, pinned_p1=PINNED_P1)}
    return output, raw, report


def report_only(h_runs, cal_arm):
    """Item 8: argmin updates and the two arms' V0 differences, never used by the decision."""
    by_key = {(run["head"], run["seed"]): run for run in cal_arm.values()}
    rows = {}
    for seed in SEEDS:
        h = {head: h_runs[h_run_id(head, seed)] for head in HEADS}
        c = {head: by_key[(head, seed)] for head in HEADS}
        rows[str(seed)] = {"argmin_update_H": {head: h[head]["m_update"] for head in HEADS},
                           "argmin_update_2H": {head: c[head]["m_update"] for head in HEADS},
                           "out_minus_raw_H": h["output_only_frozen_D"]["m"] - h["raw_waypoint"]["m"],
                           "out_minus_raw_2H": c["output_only_frozen_D"]["m"] - c["raw_waypoint"]["m"]}
    return rows


DISCLOSURES = [
    "the registered U rule (preregistration updates_U) gave U_UNDETERMINED (compute_u_v3, b580466d...); amendment "
    "v6.1 replaced the method before any 38,400-update run (the reasons are in the excerpt)",
    "seen before the decision: the 18 V0 curves of the diagnostic candidates B/L/Q at 19,200, including that "
    "output_only was below raw on all three seeds (diagnostic candidate B is not the confirmatory set B)",
    "A4 reuse extended from seed 1001 to seeds 1002 and 1003 for this rule only",
    "the H arm spans sites: qraw1001 is the original 6 h batch on 243 (certified completion, amendment v5.4); the other "
    "five H runs are 16 h reruns on 241",
    "calibrated only at q=full and learning rate 3e-4",
    "U = 19,200 means only that the stated criterion holds (median gain below 1 %), not that every grid run is fully "
    "trained; U = 38,400 is the budget ceiling U_max, plateau not demonstrated",
    "the 2H runs are pre-U calibration evidence only: not batch E, not a training product, not in LR selection or B",
]


def write_new(path, raw):
    out = Path(path)
    require(not out.exists(), "output exists; choose a new file: " + str(out))
    with open(out, "xb") as stream:
        stream.write(raw)


def main(argv):
    if argv[:1] == ["h-arm"] and len(argv) == 3:
        excerpt = check_pins()
        runs, handoff_source, reference = h_arm(argv[1])
        report = {"schema": "skillformer_u_doubling_h_arm_v1", "amendment_excerpt": excerpt, "handoff": handoff_source,
                  "h_arm": {run_id: {k: run[k] for k in ("head", "seed", "prefix_curve_sha256", "m", "m_update")}
                            | {"source": run["source"]} for run_id, run in sorted(runs.items())},
                  "original_screening_reference": reference, "tool": tool_record(),
                  "note": "H arm only (dry run before the calibration batch); no U is computed"}
        write_new(argv[2], canonical(report))
        print(canonical({k: (v["m"], v["m_update"]) for k, v in sorted(runs.items())}).decode().strip())
        return 0
    if argv[:1] == ["compute"] and len(argv) == 5:
        output, raw, report = compute(argv[1], argv[2])
        write_new(argv[3], raw)
        write_new(argv[4], canonical(report))
        print(canonical({"status": output["status"], "U": output["U"], "per_head_G": output["per_head_G"]}).decode().strip())
        return 0
    raise SystemExit(__doc__)


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except URuleError as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
