# -*- coding: utf-8 -*-
"""E-det: parallel determinism and throughput release rule (DELEGATED_DECISIONS_V5 D3 "E-det", identical to
FORMAL_GRID_CHAIN_DESIGN_V5 section 2, item 4). Pure function; produces the DETERMINISM_REPORT.json content.

Three runs of one configuration, 960 updates each, recorder on: two admitted together (the pair), one alone (the
single). Only runs that passed both acceptance stages count. Two-way parallelism is released for the formal batches only
if all three hold:
(a) the three runs' loss and actual learning-rate sequences are bitwise identical, and so are their final checkpoint
    SHA-256 values;
(b) the pair's throughput, 1,920 / (later finish - earlier start) on one shared wall-clock window, is at least 1.2 x the
    single's 960 / (finish - start); per-run rates are never added;
(c) the two training intervals' intersection is at least 90% of each pair run's own training duration.
Anything else, including a missing or unparseable timestamp or a run that is not doubly accepted, keeps the formal
batches at one run. Without bitwise identity the configuration is registered as "seed-level reproducible".
Timestamps are trainer v7's training_started_at_utc / training_finished_at_utc. The single measurement is affected by
the shared GPU and is disclosed as such.
"""
from __future__ import annotations

from datetime import datetime

UPDATES, SPEEDUP, OVERLAP = 960, 1.2, 0.90


def _utc(value):
    try:
        moment = datetime.fromisoformat(value) if isinstance(value, str) else None
    except ValueError:
        return None
    if moment is None or moment.utcoffset() is None or moment.utcoffset().total_seconds() != 0:
        return None
    return moment


def determinism_report(single, pair, gpu_snapshot=None):
    """`single`: one run dict; `pair`: two run dicts. Each run: {run_id, accepted (both stages), losses (list of
    {update, loss, learning_rate_used}), checkpoint_sha256, training_started_at_utc, training_finished_at_utc}."""
    runs = [single] + list(pair)
    if len(runs) != 3:
        raise ValueError("E-det needs one single and a pair")
    report = {"schema": "skillformer_edet_determinism_report_v1", "runs": [r["run_id"] for r in runs],
              "gpu_snapshot": gpu_snapshot, "disclosure": "one measurement on a shared GPU",
              "release": 1, "reasons": []}
    if not all(r.get("accepted") is True for r in runs):
        report["reasons"].append("not every run passed both acceptance stages")
        return report
    sequences = [[(row["update"], row["loss"], row["learning_rate_used"]) for row in r["losses"]] for r in runs]
    bitwise = (all(len(s) == UPDATES for s in sequences) and sequences[0] == sequences[1] == sequences[2]
               and len({r["checkpoint_sha256"] for r in runs}) == 1)
    report["bitwise_identical"] = bitwise
    report["reproducibility"] = "bitwise" if bitwise else "seed-level reproducible"
    times = [(_utc(r.get("training_started_at_utc")), _utc(r.get("training_finished_at_utc"))) for r in runs]
    if any(a is None or b is None or b <= a for a, b in times):
        report["reasons"].append("a training timestamp is missing, not UTC, or not increasing")
        return report
    (s0, s1), (p0, p1), (q0, q1) = times
    single_rate = UPDATES / (s1 - s0).total_seconds()
    window = (max(p1, q1) - min(p0, q0)).total_seconds()
    pair_rate = 2 * UPDATES / window
    shared = (min(p1, q1) - max(p0, q0)).total_seconds()
    overlap = [max(0.0, shared) / (p1 - p0).total_seconds(), max(0.0, shared) / (q1 - q0).total_seconds()]
    report.update(single_steps_per_second=single_rate, pair_steps_per_second=pair_rate,
                  pair_over_single=pair_rate / single_rate, overlap_fraction=overlap)
    if not bitwise:
        report["reasons"].append("(a) loss/lr sequences or checkpoint SHA differ")
    if pair_rate < SPEEDUP * single_rate:
        report["reasons"].append("(b) pair throughput below 1.2x the single run")
    if min(overlap) < OVERLAP:
        report["reasons"].append("(c) overlap below 90% of a pair run's own duration")
    if not report["reasons"]:
        report["release"] = 2
    return report
