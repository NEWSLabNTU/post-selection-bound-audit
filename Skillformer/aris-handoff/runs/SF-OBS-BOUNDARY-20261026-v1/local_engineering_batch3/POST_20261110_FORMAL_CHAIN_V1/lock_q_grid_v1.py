# -*- coding: utf-8 -*-
"""Lock the Q branch's grid after batch E's first segment (DELEGATED_DECISIONS_V5 D3 rule 6; FORMAL_GRID_CHAIN_DESIGN_V5
section 2.2). Pure function over the six first-segment run classes from eng_gates_v1.classify, using only runs whose
two acceptance stages are both complete.

- Q-b ([3e-5, 1e-4, 3e-4]; fallback step 2 [1e-4, 3e-4]): at least one accepted stability failure, i.e.
  FAILED_ACCEPTED with class NUMERIC, or COMPLETE_ACCEPTED failing rule 2 or 3. The other runs need not be waited for.
- Q-a ([1e-4, 3e-4, 1e-3]): all six COMPLETE_ACCEPTED and all passing rules 2 and 3.
- Otherwise UNRESOLVED: close out first, by the registered means only (requeue NOT_STARTED, confirm UNKNOWN, retry an
  evidenced OOM once, read back again), then lock again. What these means cannot close (an OTHER failure without
  OOM evidence, evidence still incomplete after its second readback) is STOP_REPORT for the user.
Non-stability outcomes never switch the grid.
"""
from __future__ import annotations

Q_A = [1e-4, 3e-4, 1e-3]
Q_B = [3e-5, 1e-4, 3e-4]
CLOSABLE = {"NOT_STARTED": "requeue under the original identity (new approved action)",
            "UNKNOWN_CONFIRM_FIRST": "confirm the terminal state and occupancy by readback",
            "INFRA_RETRY_ONCE": "retry once (evidenced OOM)",
            "TRANSPORT_REREAD": "read back again",
            "AWAITING_EVIDENCE_READBACK": "run the evidence readback"}


def lock_q_grid(classes, evidence_rereads_used=None):
    """`classes`: {run_id: class} for exactly the six first-segment runs (q full, lr 1e-3, both heads, 3 seeds).
    `evidence_rereads_used`: {run_id: int} evidence readbacks already repeated for EVIDENCE_INCOMPLETE runs."""
    if len(classes) != 6:
        raise ValueError("the first Q segment has exactly six runs")
    rereads = evidence_rereads_used or {}
    failures = sorted(run for run, klass in classes.items() if klass == "ACCEPTED_STABILITY_FAILURE")
    if failures:
        return {"decision": "Q-b", "grid": Q_B, "fallback_step2": [1e-4, 3e-4], "stability_failures": failures}
    if all(klass == "ACCEPTED_PASS" for klass in classes.values()):
        return {"decision": "Q-a", "grid": Q_A, "fallback_step2": [3e-4, 1e-3], "stability_failures": []}
    closable, stop = {}, {}
    for run, klass in sorted(classes.items()):
        if klass == "ACCEPTED_PASS":
            continue
        if klass in CLOSABLE:
            closable[run] = CLOSABLE[klass]
        elif klass == "EVIDENCE_INCOMPLETE" and rereads.get(run, 0) == 0:
            closable[run] = "repeat the evidence readback once"
        else:
            stop[run] = klass
    return {"decision": "STOP_REPORT" if stop else "UNRESOLVED", "grid": None, "close_out": closable,
            "stop_report": stop}
