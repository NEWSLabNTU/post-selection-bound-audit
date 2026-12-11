# -*- coding: utf-8 -*-
"""Batch-E gates and result classes (DELEGATED_DECISIONS_V5 D3 "E-specific rules" 1-5 and 7; FORMAL_GRID_CHAIN_DESIGN_V5
section 2.3). Pure functions; the original decision text governs.

Rules implemented (D3 numbering):
1. Completion: U updates; V0 every U/20.
2. Numerical gate (every E run): all finite (the accepted evidence guarantees the trainer's fail-stops did not fire);
   zero zeroing; zero FP32-overflow fallback (no gradient-norm rescale).
3. Learning gate (every E run, reference runs included):
   - the median of the last five V0 points is strictly below the step-0 V0 ("better than step 0");
   - alarm: "from the 4th scheduled evaluation (update U/5) on", two consecutive V0 points both strictly above 3x the
     best V0 before the first of them fail the run. The first point of the pair may be the 4th evaluation itself.
     This is the E wording; section 3.4 (diagnostics) says "after update 3,840" and keeps its own rule.
4. Low-end learning check (low-end runs only): median of the last five <= 1.5 x the reference run's; the reference has
   the same q, head, seed and horizon, the grid's top learning rate, and must itself pass rules 2 and 3. Above 1.5x is
   "clearly not learning": stop and report. A reference that does not pass makes the check unevaluable: stop and
   report.
5. Result classes, only after both acceptance stages (design C7):
   - ACCEPTED_STABILITY_FAILURE: FAILED_ACCEPTED with failure_class NUMERIC, or COMPLETE_ACCEPTED failing rule 2 or 3;
   - NOT_STARTED: never trained; requeued under its original identity in a new, separately approved action;
   - UNKNOWN_CONFIRM_FIRST: confirm the terminal state and occupancy by readback before any new action for it;
   - INFRA_RETRY_ONCE: an OTHER failure with out-of-memory evidence, retried once under the registered rule
     ("1, infrastructure failures only (OOM, disconnect), never because of results"); a second such failure stops.
     Detached runs keep running through an SSH disconnect, so a disconnect shows up as a transport failure or as
     UNKNOWN, not as a run failure;
   - OTHER_STOP_REPORT: any other OTHER failure (configuration, I/O, limits, ...): not retryable, not a stability
     failure; the user decides;
   - TRANSPORT_REREAD: the readback transport failed; read back again, never rerun the run;
   - AWAITING_EVIDENCE_READBACK / EVIDENCE_INCOMPLETE: stage 2 not done, or done and incomplete (one more evidence
     readback is allowed; training is never rerun for it);
   - ACCEPTED_PASS; LOW_END_NOT_LEARNING (rule 4, stop and report).
7. Outside the first Q segment, every accepted failure stops and is reported; nothing is retuned automatically.
"""
from __future__ import annotations

import math

STAGE1 = ("COMPLETE", "FAILED", "NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "UNKNOWN")
STAGE2 = ("COMPLETE_ACCEPTED", "FAILED_ACCEPTED", "EVIDENCE_INCOMPLETE")
OOM_KINDS = ("gpu_out_of_memory", "host_out_of_memory")
ALARM_FACTOR, LOW_END_FACTOR = 3.0, 1.5


def _finite(value):
    return type(value) is float and math.isfinite(value)


def run_gates(step0_v0, validations, completed_updates, horizon, rescaled_count, zeroed_count=0):
    """Rules 1-3 for one COMPLETE_ACCEPTED run. Any invalid input fails both gates (as in section 3.4's gates)."""
    reasons = []
    horizon_ok = type(horizon) is int and horizon >= 20 and horizon % 20 == 0
    expected = [horizon // 20 * k for k in range(1, 21)] if horizon_ok else None
    try:
        updates = [row["update"] for row in validations]
        values = [row["V0_ADE"] for row in validations]
    except (TypeError, KeyError):
        updates = values = None
    grid_ok = horizon_ok and updates == expected and all(_finite(v) for v in values)
    if not grid_ok:
        reasons.append("V0 curve is not the complete, ordered, finite 20-point grid of U/20")
    step0_ok = _finite(step0_v0)
    if not step0_ok:
        reasons.append("step-0 V0 missing or not finite")
    inputs_ok = grid_ok and step0_ok
    median5 = alarm = None
    if inputs_ok:
        median5 = sorted(values[-5:])[2]
        for i in range(4, 20):  # pair (i-1, i); its first point is the 4th evaluation (index 3) or later
            prior = min(values[:i - 1])
            if values[i - 1] > ALARM_FACTOR * prior and values[i] > ALARM_FACTOR * prior:
                alarm = updates[i]
                break
    numerical = (inputs_ok and completed_updates == horizon and rescaled_count == 0 and zeroed_count == 0)
    if inputs_ok and not numerical:
        reasons.append("incomplete horizon, a gradient-norm rescale, or zeroing")
    learning = inputs_ok and median5 < step0_v0 and alarm is None
    return {"numerical_gate": numerical, "learning_gate": learning, "pass": numerical and learning,
            "median_last5_V0": median5, "step0_V0": step0_v0, "alarm_update": alarm, "reasons": reasons}


def low_end_check(low_gates, reference_gates, low_identity, reference_identity, grid):
    """Rule 4. Identities are dicts with q, head, seed, horizon, learning_rate; `grid` is the branch grid."""
    same = all(low_identity[key] == reference_identity[key] for key in ("q", "head", "seed", "horizon"))
    if not same or reference_identity["learning_rate"] != max(grid) or low_identity["learning_rate"] == max(grid):
        return {"status": "INVALID_PAIRING", "pass": False}
    if not reference_gates["pass"]:
        return {"status": "REFERENCE_DID_NOT_PASS", "pass": False}
    if low_gates["median_last5_V0"] is None:
        return {"status": "LOW_END_INPUT_INVALID", "pass": False}
    ratio = low_gates["median_last5_V0"] / reference_gates["median_last5_V0"]
    ok = low_gates["median_last5_V0"] <= LOW_END_FACTOR * reference_gates["median_last5_V0"]
    return {"status": "PASS" if ok else "CLEARLY_NOT_LEARNING", "pass": ok, "ratio": ratio}


def classify(row):
    """Rule 5 for one run row:
    {stage1, stage2 (or None), transport_failed (bool), failure_class, failure_kind, gates (COMPLETE_ACCEPTED),
     infra_retries_used (int), low_end (rule-4 dict or None)}."""
    if row.get("transport_failed"):
        return "TRANSPORT_REREAD"
    stage1, stage2 = row["stage1"], row.get("stage2")
    if stage1 not in STAGE1 or (stage2 is not None and stage2 not in STAGE2):
        raise ValueError("unknown acceptance state")
    if stage1 in ("NOT_STARTED_GPU", "NOT_STARTED_DEADLINE"):
        return "NOT_STARTED"
    if stage1 == "UNKNOWN":
        return "UNKNOWN_CONFIRM_FIRST"
    if stage2 is None:
        return "AWAITING_EVIDENCE_READBACK"
    if stage2 == "EVIDENCE_INCOMPLETE":
        return "EVIDENCE_INCOMPLETE"
    if stage2 == "FAILED_ACCEPTED":
        if stage1 != "FAILED":
            raise ValueError("stage 2 FAILED_ACCEPTED needs a stage-1 FAILED")
        if row["failure_class"] == "NUMERIC":
            return "ACCEPTED_STABILITY_FAILURE"
        if row["failure_class"] == "OTHER" and row["failure_kind"] in OOM_KINDS:
            return "INFRA_RETRY_ONCE" if row.get("infra_retries_used", 0) == 0 else "OTHER_STOP_REPORT"
        if row["failure_class"] == "OTHER":
            return "OTHER_STOP_REPORT"
        raise ValueError("unknown failure class")
    if stage1 != "COMPLETE":
        raise ValueError("stage 2 COMPLETE_ACCEPTED needs a stage-1 COMPLETE")
    gates = row["gates"]
    if not (gates["numerical_gate"] and gates["learning_gate"]):
        return "ACCEPTED_STABILITY_FAILURE"
    low_end = row.get("low_end")
    if low_end is not None and not low_end["pass"]:
        return "LOW_END_NOT_LEARNING"
    return "ACCEPTED_PASS"


STOPS = ("ACCEPTED_STABILITY_FAILURE", "OTHER_STOP_REPORT", "LOW_END_NOT_LEARNING")


def outside_q_first_segment(classes):
    """Rule 7: outside the first Q segment, any accepted failure stops and is reported."""
    stops = {run: klass for run, klass in classes.items() if klass in STOPS}
    return {"stop_and_report": bool(stops), "stopping_runs": stops}
