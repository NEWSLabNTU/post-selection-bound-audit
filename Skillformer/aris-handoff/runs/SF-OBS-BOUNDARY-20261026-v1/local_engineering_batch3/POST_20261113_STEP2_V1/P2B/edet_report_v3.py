# -*- coding: utf-8 -*-
"""E-det determinism report, version 3 (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 5 and 7,
design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen edet_report_v2 (3f4d4582...) by
P2B_BUILD_PARTS/derive_edet_report_v3.py. Changes: imports e_roster_v2 (plan schema skillformer_e_plan_v3); reads stage
v20's batch spec and result schemas (skillformer_stage2_batch_v3, skillformer_stage2_batch_result_v3); report schema
skillformer_edet_determinism_report_v3. The release rule is unchanged. The release decides only the lane count:
whether Q2 may proceed at all is edet_triple_state_v1's COMPLETE_VALID (design section 5), never this report alone.
Code review round 1 B1 (relocation): the solo and pair batches have their own task roots and bundles, so the generated
q_lock.path and model_sources paths differ although their bytes are identical. Stage 3 therefore compares those two
fields by content ({file name, SHA-256}) after checking that each path is exactly where its own batch places it (model
sources directly in the batch spec's module_root; the lock at <the batch's task root>/q_lock.json, the task root being
the folder of the run's request file); a provenance's model_sources must equal its own request's. A changed model
source, lock or training configuration still differs; every other request field is compared exactly.

v2 text follows.

E-det determinism report, version 2 (package 1 round 2, 2026-11-14; local tool, pure, no I/O).

Closes Codex P1 round 1 blocking finding 2 (P1_FIX_DESIGN_WORKFLOW_V1 result 6, part A): two-way parallelism is
released (release 2) only by this fail-closed function. Every fact it uses is derived here from SHA-bound accepted
evidence, never from a caller's assertion or label. Any missing, unpinned, non-canonical, aliased or inconsistent input
gives release 1 with the reasons; the function never raises on content.

Inputs
- plan_raw / plan_sha256: the approved whole-branch E plan (skillformer_e_plan_v2), canonical bytes. The E-det segment
  (Edet, Edet_Qa or Edet_Qb) is the one whose three rows the runs name; its roster is re-checked with e_roster_v1.
- batches: exactly two {spec_raw, spec_sha256, result_raw, result_sha256}: the approved stage v19 batch specs
  (skillformer_stage2_batch_v2) and their batch_result.json (skillformer_stage2_batch_result_v2) from the accepted
  terminal readbacks. Roles are derived from batch membership: the single is the only run of a one-run,
  max_parallel-1 batch; the pair is the two-run, max_parallel-2 batch; the roster roles must agree (edet_solo,
  edet_pair_a/b).
- runs: {e_run_id: {request_raw, completion_raw, returned}}: the canonical request, the parent's completion receipt and
  the returned evidence map of artifacts v8 (RETURNED_PATHS -> bytes: provenance, prefix curve, rescale log when any,
  steps.jsonl, diagnostics.jsonl).
- preregistration_sha256: the registered preregistration SHA (a registered constant, not a run fact); every run's
  provenance must name it.

Stages (each failure adds a reason)
1. Binding, per run: the completion receipt (ACCEPTED_BY_PARENT_SUPERVISOR, child exit 0) names this request's SHA and
   attempt, the provenance SHA and its checkpoint SHA; artifacts v8 complete_run_evidence ACCEPTS the returned
   evidence with that checkpoint (provenance, curve, prefix product, rescale log, recorder rows bit-identical to the
   accepted loss history); the provenance names this request SHA, attempt and the registered preregistration; 960
   updates; the request names this plan and this e_run_id.
2. Plan rows and batch roles: one E-det segment, three rows covered exactly once by the two batches; each stage run_id
   equals its e_run_id and each spec pins this request's SHA; batch results ALL_RUNS_ENDED with no pause, every run
   CHILD_EXIT0 with exit code 0 on its last admission; each result names this plan and segment.
3. Distinct runs, one configuration: e_run_id, attempt_id, output_dir and provenance SHA each take three values; the
   requests are equal after removing exactly {attempt_id, e_run_id, output_dir}; the provenances agree on
   training_request, code_sha256, R03_code_sha256, model_sources, freeze_sha256, data_sha256, codec_asset, record_ids,
   gpu_memory_cap_mib and input_control_sha256 without its per-run request and policy entries.
If stage 1, 2 or 3 fails, the evidence is invalid: reproducibility "not_established", release 1.
4. (a) Bitwise: the sequences (update, bits(loss), bits(learning_rate_used)) over updates 1..960 from the steps rows
   (already proven bit-identical to each run's accepted history) are equal for the three runs, bits(v) =
   struct.pack('>d', v) defined only for finite Python floats (-0.0 != +0.0, an int never equals a float); and the
   product checkpoint SHAs are equal (decision 16: the registered condition, DD5:116). The update-960 snapshot SHA
   (snapshot_rolling.pt) is disclosed, not a release condition.
5. Timing, exact integer microseconds from canonical UTC training timestamps (trainer v8):
   - each run: admission start <= training start < training finish <= admission finish (its batch result's last
     admission), and |wall_us - training_us| <= 2 s + 0.1 % (decision 16 tolerance);
   - solo: the single batch window [started, finished) is disjoint from the pair batch window (touching allowed);
   - (b) 5 * S_us >= 3 * W_us (pair throughput >= 1.2 x single), S = the single's training wall time, W = max(pair
     finish) - min(pair start);
   - (c) 10 * shared_us >= 9 * own_us for both pair runs, shared = max(0, min(finish) - max(start)).
6. release 2 only if stages 1-3 pass and (a), solo, (b) and (c) all hold; otherwise release 1 with every failed
   condition. Valid evidence with a differing sequence or checkpoint: reproducibility "seed-level reproducible".
Report schema skillformer_edet_determinism_report_v2. GPU observations are disclosure only.
"""
from __future__ import annotations

import copy
import hashlib
import math
import posixpath
import struct
from datetime import timedelta

import e_roster_v2 as roster
import stabilization_artifacts_v8 as art

SCHEMA = "skillformer_edet_determinism_report_v3"
SPEC_SCHEMA = "skillformer_stage2_batch_v3"
RESULT_SCHEMA = "skillformer_stage2_batch_result_v3"
COMPLETION_SCHEMA = "skillformer_training_completion_v3"
UPDATES = roster.EDET_UPDATES  # 960
PER_RUN_REQUEST_KEYS = frozenset({"attempt_id", "e_run_id", "output_dir"})
PROVENANCE_SAME = ("training_request", "code_sha256", "R03_code_sha256", "model_sources", "freeze_sha256",
                   "data_sha256", "codec_asset", "record_ids", "gpu_memory_cap_mib")
PER_RUN_CONTROLS = frozenset({"request", "policy"})
TOLERANCE_FIXED_US, TOLERANCE_PER_MILLE = 2_000_000, 1  # decision 16: 2 s + 0.1 %
DISCLOSURE = ("E-det measures determinism and two-way throughput on the shared laboratory GPU; it is engineering "
              "evidence for the parallelism release only and never enters LR selection, U or B scoring.")
REFUSALS = art.REFUSALS


class Refused(ValueError):
    pass


def _require(ok, message):
    if not ok:
        raise Refused(message)


def _sha(raw):
    return hashlib.sha256(bytes(raw)).hexdigest()


def _hex64(value):
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)


def _pinned(raw, sha, label):
    _require(isinstance(raw, (bytes, bytearray)) and _hex64(sha) and _sha(raw) == sha, label + " differs from its pin")
    return bytes(raw)


def bits(value):
    """IEEE-754 binary64 bit pattern; defined only for a finite Python float."""
    _require(type(value) is float and math.isfinite(value), "a compared value is not a finite float")
    return struct.pack(">d", value)


def _instant(value, label):
    moment = art._utc(value)
    _require(moment is not None, label + " is not a canonical UTC time")
    return moment


def _us(start, finish):
    return (finish - start) // timedelta(microseconds=1)


# ---------------------------------------------------------------------------------------------------------------
# Stage 1: one run's binding

def _run_evidence(e_run_id, item, plan_sha256, prereg):
    _require(isinstance(item, dict) and set(item) == {"request_raw", "completion_raw", "returned"},
             e_run_id + ": run inputs differ from {request_raw, completion_raw, returned}")
    request_raw = item["request_raw"]
    request = art.strict_json(request_raw)
    _require(isinstance(request, dict) and request.get("e_run_id") == e_run_id
             and isinstance(request.get("attempt_id"), str) and request["attempt_id"]
             and isinstance(request.get("e_plan"), dict) and request["e_plan"].get("sha256") == plan_sha256,
             e_run_id + ": the request names another run or plan")
    spec = request.get("training")
    _require(isinstance(spec, dict) and spec.get("updates") == UPDATES and type(spec["updates"]) is int,
             e_run_id + ": an E-det run has 960 updates")
    request_sha = _sha(request_raw)
    completion = art.strict_json(item["completion_raw"])
    _require(isinstance(completion, dict) and completion.get("schema") == COMPLETION_SCHEMA
             and completion.get("status") == "ACCEPTED_BY_PARENT_SUPERVISOR"
             and completion.get("parent_supervision") == "SUCCESS" and completion.get("child_exit_code") == 0
             and completion.get("attempt_id") == request["attempt_id"]
             and completion.get("request_sha256") == request_sha
             and _hex64(completion.get("checkpoint_sha256")) and _hex64(completion.get("provenance_sha256")),
             e_run_id + ": the completion receipt is not an accepted receipt of this request")
    returned = item["returned"]
    _require(isinstance(returned, dict) and art.PROVENANCE_PATH in returned, e_run_id + ": provenance not returned")
    provenance_raw = bytes(returned[art.PROVENANCE_PATH])
    _require(_sha(provenance_raw) == completion["provenance_sha256"],
             e_run_id + ": the returned provenance is not the one the receipt accepted")
    checked = art.complete_run_evidence(returned, spec, prereg, request["attempt_id"], request.get("codec"),
                                        checkpoint_sha256=completion["checkpoint_sha256"])
    _require(checked["status"] == "ACCEPTED", e_run_id + ": evidence not accepted: %s" % checked["reason"])
    provenance = art.strict_json(provenance_raw)
    result = provenance["result"]
    _require(provenance.get("request_sha256") == request_sha and provenance.get("attempt_id") == request["attempt_id"]
             and isinstance(provenance.get("input_control_sha256"), dict)
             and provenance["input_control_sha256"].get("preregistration") == prereg
             and provenance["input_control_sha256"].get("request") == request_sha
             and result["actual_updates"] == result["scheduler_horizon"] == UPDATES,
             e_run_id + ": the provenance names another request, attempt or preregistration")
    steps = art._rows(returned[art.STEPS_PATH], "steps")
    _require(len(steps) == UPDATES and [row["update"] for row in steps] == list(range(1, UPDATES + 1)),
             e_run_id + ": the steps rows do not cover updates 1..960")
    sequence = [(row["update"], bits(row["loss"]), bits(row["learning_rate_used"])) for row in steps]
    snapshot = (result.get("diagnostic_files") or {}).get("snapshot_rolling.pt")
    return {"request": request, "request_sha256": request_sha, "provenance": provenance,
            "provenance_sha256": completion["provenance_sha256"], "checkpoint_sha256": completion["checkpoint_sha256"],
            "sequence": sequence, "snapshot_sha256": snapshot.get("sha256") if isinstance(snapshot, dict) else None,
            "training_started": _instant(result["training_started_at_utc"], e_run_id + " training start"),
            "training_finished": _instant(result["training_finished_at_utc"], e_run_id + " training finish"),
            "training_seconds": result["training_seconds"]}


# ---------------------------------------------------------------------------------------------------------------
# Stage 2: plan rows and batch roles

def _plan_rows(plan_raw, plan_sha256, run_ids):
    plan_raw = _pinned(plan_raw, plan_sha256, "the E plan")
    plan = art.strict_json(plan_raw)
    _require(isinstance(plan, dict) and plan.get("schema") == roster.PLAN_SCHEMA_E, "not an E plan v3")
    index = roster.check_plan_roster(plan, {"selected_candidate": plan.get("branch"), "U": plan.get("U")})
    segments = {index[run_id][0] for run_id in run_ids if run_id in index}
    _require(set(run_ids) <= set(index) and len(segments) == 1, "the runs are not rows of one plan segment")
    segment = segments.pop()
    _require(segment in roster.EDET_SEGMENTS, "the runs are not E-det rows")
    rows = {run_id: row for run_id, (seg, row) in index.items() if seg == segment}
    _require(set(rows) == set(run_ids) and len(rows) == 3, "the three runs are not exactly the segment's three rows")
    return segment, rows


def _batch(item, label):
    _require(isinstance(item, dict) and set(item) == {"spec_raw", "spec_sha256", "result_raw", "result_sha256"},
             label + ": batch inputs differ")
    spec = art.strict_json(_pinned(item["spec_raw"], item["spec_sha256"], label + " spec"), canonical_bytes=False)
    result = art.strict_json(_pinned(item["result_raw"], item["result_sha256"], label + " result"),
                             canonical_bytes=False)
    _require(isinstance(spec, dict) and spec.get("schema") == SPEC_SCHEMA
             and spec.get("purpose") == "engineering_coverage_E" and isinstance(spec.get("runs"), list)
             and type(spec.get("max_parallel")) is int, label + ": not a stage v19 E batch spec")
    _require(isinstance(result, dict) and result.get("schema") == RESULT_SCHEMA
             and result.get("batch_status") == "ALL_RUNS_ENDED" and result.get("pause") is None,
             label + ": the batch did not end without a pause")
    return spec, result


def _batch_roles(batches, rows, evidence, plan_sha256, segment):
    _require(isinstance(batches, list) and len(batches) == 2, "exactly two E-det batches (single, pair)")
    parsed = [_batch(item, "batch %d" % i) for i, item in enumerate(batches)]
    single = [p for p in parsed if len(p[0]["runs"]) == 1 and p[0]["max_parallel"] == 1]
    pair = [p for p in parsed if len(p[0]["runs"]) == 2 and p[0]["max_parallel"] == 2]
    _require(len(single) == 1 and len(pair) == 1, "the batches are not one single (1 run, max_parallel 1) and one "
                                                  "pair (2 runs, max_parallel 2)")
    roles, windows, admissions, places = {}, {}, {}, {}
    for name, (spec, result) in (("single", single[0]), ("pair", pair[0])):
        batch = result.get("batch") or {}
        _require(batch.get("plan_sha256") == plan_sha256 and batch.get("segment") == segment,
                 name + ": the batch result names another plan or segment")
        windows[name] = (_instant(result.get("started_at_utc"), name + " batch start"),
                         _instant(result.get("finished_at_utc"), name + " batch finish"))
        _require(windows[name][0] < windows[name][1], name + ": batch window out of order")
        for run in spec["runs"]:
            run_id = run.get("run_id") if isinstance(run, dict) else None
            _require(run_id in rows and run_id not in roles, "a batch run is not a plan row, or is covered twice")
            _require(run.get("request", {}).get("sha256") == evidence[run_id]["request_sha256"]
                     and run.get("output_dir") == evidence[run_id]["request"].get("output_dir"),
                     run_id + ": the batch spec pins another request or output directory")
            row = result.get("runs", {}).get(run_id)
            _require(isinstance(row, dict) and row.get("status") == "CHILD_EXIT0" and row.get("exit_code") == 0
                     and row.get("admissions") and row["admissions"][-1].get("exit_code") == 0,
                     run_id + ": the batch result does not record a clean exit")
            last = row["admissions"][-1]
            admissions[run_id] = (_instant(last.get("started_at_utc"), run_id + " admission start"),
                                  _instant(last.get("finished_at_utc"), run_id + " admission finish"))
            roles[run_id] = name
            request_path = run.get("request", {}).get("path")
            _require(isinstance(request_path, str) and request_path.startswith("/"),
                     run_id + ": the batch spec pins no absolute request path")
            module_root = spec.get("module_root")
            places[run_id] = {"task_root": posixpath.dirname(request_path),
                              "module_root": module_root if isinstance(module_root, str) else None}
    _require(set(roles) == set(rows), "the two batches do not cover the three rows exactly once")
    solo = [r for r, n in roles.items() if n == "single"]
    pair_ids = sorted(r for r, n in roles.items() if n == "pair")
    _require(rows[solo[0]]["role"] == "edet_solo"
             and sorted(rows[r]["role"] for r in pair_ids) == sorted(roster.EDET_PAIR),
             "the batch roles disagree with the roster roles")
    return {"single": solo[0], "pair": pair_ids}, windows, admissions, places


# ---------------------------------------------------------------------------------------------------------------
# Stage 3: distinct runs of one configuration

def _located(run_id, request, place):
    """The request without its per-run keys, with model_sources and q_lock reduced to their content after their paths
    are checked against the run's own batch layout (review round 1 B1)."""
    out = {k: copy.deepcopy(v) for k, v in request.items() if k not in PER_RUN_REQUEST_KEYS}
    sources = out.get("model_sources")
    if sources is not None:
        _require(isinstance(sources, dict) and all(isinstance(v, dict) and set(v) == {"path", "sha256"}
                                                   and isinstance(v["path"], str) and _hex64(v["sha256"])
                                                   for v in sources.values()),
                 run_id + ": model_sources malformed")
        root = place["module_root"]
        for name, value in sources.items():
            base = posixpath.basename(value["path"])
            _require(root is not None and base and value["path"] == root + "/" + base,
                     run_id + ": model source %s is not in its batch's module_root" % name)
        out["model_sources"] = {name: {"file": posixpath.basename(v["path"]), "sha256": v["sha256"]}
                                for name, v in sources.items()}
    lock = out.get("q_lock")
    if lock is not None:
        _require(isinstance(lock, dict) and set(lock) == {"path", "sha256"} and _hex64(lock["sha256"])
                 and lock["path"] == place["task_root"] + "/q_lock.json",
                 run_id + ": the Q lock is not <its batch's task root>/q_lock.json")
        out["q_lock"] = {"file": "q_lock.json", "sha256": lock["sha256"]}
    return out


def _same_configuration(evidence, places):
    ids = sorted(evidence)
    for label, values in (("attempt_id", [evidence[r]["request"]["attempt_id"] for r in ids]),
                          ("output_dir", [evidence[r]["request"].get("output_dir") for r in ids]),
                          ("provenance", [evidence[r]["provenance_sha256"] for r in ids])):
        _require(len(set(values)) == 3, "the three runs share a " + label)
    stripped = [_located(r, evidence[r]["request"], places[r]) for r in ids]
    _require(all(item == stripped[0] for item in stripped), "the requests differ outside the per-run keys")
    relocated = "model_sources" in evidence[ids[0]]["request"]
    for run_id in ids:
        if relocated:  # the producer copies the request's model sources into the provenance
            _require(evidence[run_id]["provenance"].get("model_sources") == evidence[run_id]["request"]["model_sources"],
                     run_id + ": the provenance's model_sources differ from its request's")
    first = evidence[ids[0]]["provenance"]
    for run_id in ids[1:]:
        other = evidence[run_id]["provenance"]
        for key in PROVENANCE_SAME:
            if key == "model_sources" and relocated:  # equal content already proven through the requests
                continue
            _require(key in first and other.get(key) == first[key], "the provenances differ on " + key)
        controls = [{k: v for k, v in p["input_control_sha256"].items() if k not in PER_RUN_CONTROLS}
                    for p in (first, other)]
        _require(controls[0] == controls[1], "the provenances differ on their input controls")


# ---------------------------------------------------------------------------------------------------------------
# Decision

def _timing(evidence, roles, windows, admissions, failed):
    numbers = {}
    for run_id, item in sorted(evidence.items()):
        start, finish = item["training_started"], item["training_finished"]
        adm_start, adm_finish = admissions[run_id]
        wall = _us(start, finish)
        seconds = item["training_seconds"]
        _require(type(seconds) is float and math.isfinite(seconds) and seconds >= 0.0,
                 run_id + ": training_seconds malformed")
        training = round(seconds * 1e6)
        tolerance = TOLERANCE_FIXED_US + training * TOLERANCE_PER_MILLE // 1000
        if not (adm_start <= start < finish <= adm_finish):
            failed.append(run_id + ": training lies outside its admission window or is out of order")
        if abs(wall - training) > tolerance:
            failed.append(run_id + ": wall-clock and monotonic training durations disagree beyond 2 s + 0.1 %")
        numbers[run_id] = {"wall_us": wall, "training_us": training, "tolerance_us": tolerance}
    (s_start, s_finish), (p_start, p_finish) = windows["single"], windows["pair"]
    solo_ok = s_finish <= p_start or p_finish <= s_start
    if not solo_ok:
        failed.append("solo: the single batch window overlaps the pair batch window")
    single = evidence[roles["single"]]
    pair = [evidence[r] for r in roles["pair"]]
    S = _us(single["training_started"], single["training_finished"])
    W = _us(min(p["training_started"] for p in pair), max(p["training_finished"] for p in pair))
    shared = max(0, _us(max(p["training_started"] for p in pair), min(p["training_finished"] for p in pair)))
    throughput_ok = 5 * S >= 3 * W
    if not throughput_ok:
        failed.append("(b) pair throughput is below 1.2 x the single run's")
    own = [_us(p["training_started"], p["training_finished"]) for p in pair]
    overlap_ok = all(10 * shared >= 9 * value for value in own)
    if not overlap_ok:
        failed.append("(c) the pair runs overlap less than 90 % of their own training time")
    numbers.update(S_us=S, W_us=W, shared_us=shared, own_us=own,
                   display={"pair_over_single_rate": (2.0 / W) / (1.0 / S) if W > 0 and S > 0 else None})
    return {"solo": solo_ok, "throughput": throughput_ok, "overlap": overlap_ok, "numbers": numbers}


def determinism_report(plan_raw, plan_sha256, batches, runs, *, preregistration_sha256):
    """Pure, fail-closed. Returns the report; release is 2 only when every condition holds."""
    report = {"schema": SCHEMA, "release": 1, "reproducibility": "not_established", "reasons": [],
              "plan_sha256": plan_sha256, "segment": None, "roles": None, "runs": {}, "bitwise": None,
              "checkpoint_equal": None, "snapshot_sha256": None, "timing": None, "disclosure": DISCLOSURE,
              "batch_sha256": [b.get("spec_sha256") for b in batches] if isinstance(batches, list)
              and all(isinstance(b, dict) for b in batches) else None}
    try:
        _require(_hex64(preregistration_sha256), "the registered preregistration SHA is malformed")
        _require(isinstance(runs, dict) and len(runs) == 3, "exactly three E-det runs")
        segment, rows = _plan_rows(plan_raw, plan_sha256, list(runs))
        evidence = {run_id: _run_evidence(run_id, runs[run_id], plan_sha256, preregistration_sha256)
                    for run_id in sorted(runs)}
        roles, windows, admissions, places = _batch_roles(batches, rows, evidence, plan_sha256, segment)
        _same_configuration(evidence, places)
    except REFUSALS as exc:
        report["reasons"].append("invalid evidence: " + (str(exc) or type(exc).__name__)[:400])
        return report
    report.update(segment=segment, roles=roles,
                  runs={r: {"request_sha256": e["request_sha256"], "provenance_sha256": e["provenance_sha256"],
                            "checkpoint_sha256": e["checkpoint_sha256"], "snapshot_sha256": e["snapshot_sha256"],
                            "training_started_at_utc": e["training_started"].isoformat(),
                            "training_finished_at_utc": e["training_finished"].isoformat(),
                            "admission": [moment.isoformat() for moment in admissions[r]],
                            "gpu_checks": e["provenance"].get("gpu_checks")} for r, e in evidence.items()})
    failed = []
    sequences = [evidence[r]["sequence"] for r in sorted(evidence)]
    bitwise = all(seq == sequences[0] for seq in sequences)
    checkpoints = {evidence[r]["checkpoint_sha256"] for r in evidence}
    snapshots = {evidence[r]["snapshot_sha256"] for r in evidence}
    report.update(bitwise=bitwise, checkpoint_equal=len(checkpoints) == 1,
                  snapshot_sha256={"equal": len(snapshots) == 1, "values": sorted(str(s) for s in snapshots)})
    if not bitwise:
        failed.append("(a) the loss / learning-rate bit patterns differ between the runs")
    if len(checkpoints) != 1:
        failed.append("(a) the product checkpoint SHAs differ")
    report["reproducibility"] = "bitwise" if bitwise and len(checkpoints) == 1 else "seed-level reproducible"
    try:
        report["timing"] = _timing(evidence, roles, windows, admissions, failed)
    except REFUSALS as exc:
        failed.append("timing evidence invalid: " + (str(exc) or type(exc).__name__)[:400])
    report["reasons"].extend(failed)
    report["release"] = 2 if not failed else 1
    return report
