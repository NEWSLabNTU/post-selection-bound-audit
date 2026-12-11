# -*- coding: utf-8 -*-
"""Apply the registered U rule to the selected candidate's two A4 calibration runs, taken ONLY from the rerun
handoff (v3; step 2, 2026-11-13; local only: no SSH, no policy write; writes exactly one new output file).

Why v3 (amendment v5 section 5, user-approved 2026-11-10, AMENDMENT_REQUEST.md:1237-1244):
- 5.2/5.3: after the time-limit amendment the selection comes from the reviewed handoff (amended_state_v1), and
  "U 只由这一交接产生": a NEW, separately reviewed U tool, rule verbatim (U_RULE_VERBATIM), accepts only the handoff
  and computes only on a selection. compute_u_v2's result on the original readback is a reference record only.
- 5.2 asks the handoff to give, for the two seed-1001 runs, the accepted attempt and its prefix-curve pins. The
  handoff of amended_state_v1 names the accepted attempt (readback entry) but carries no file pins, so this tool
  resolves them itself through the same reviewed verification paths amended_state's classification uses:
  * a rerun attempt: classify_attempt_v1.reverify(live policy, its readback entry), which re-runs the runner's
    acceptor on the saved stdout.bin and requires RETURNED/ to equal the verified artifact set;
  * the original attempt (entry "original"): u_original_curve_v1.py in the original-site folder, in its own
    process (as classify does for the original readback), which runs reverify and, for the UNRESOLVED original,
    original_certification_v1.certified_acceptance (amendment v5.4).
Steps:
1. The reviewed modules used here are pinned by SHA-256 (PINNED); the original-site helper too (HELPER_SHA256).
2. The handoff is REGENERATED from the live policy with amended_state_v1.decide and must equal the given snapshot
   byte for byte (same serialization as amended_state_v1.main), so a stale or edited snapshot is refused.
   Outcome must be SELECT_L or SELECT_Q; u_runs must be the registered pair <c>raw1001 / <c>out1001 (A4 reuse,
   AMENDMENT_REQUEST.md:958-960); both accepted attempts must have class PASS.
3. Per run (rule unchanged from compute_u_v2's load_curve, plus request binding): verified row COMPLETE, no
   evidence failure, gate pass; returned prefix_curve.json SHA equals the row's pin; calibration-prefix schema and
   identity (head, seed 1001, 19,200 updates, interval 960); the complete 960-step grid; finite non-negative ADE;
   curve validations equal the row's; the authenticated training request names this candidate
   (diagnostic_variant), this head, seed 1001 and the curve identity's learning rate; a rerun readback's target is
   the handoff's accepted entry.
4. U_RULE_VERBATIM must equal the registration's updates_U text in the current preregistration file, read at run
   time. The rule is applied exactly as in compute_u_v2 (strict < 0.01 from 0.75 t_k to t_k, both runs, no
   interpolation, zero denominator -> undefined pending the user's ruling, negative improvement disclosed, U
   undetermined when nothing qualifies, final U left to the user's stage-2 budget decision).
5. The output is deterministic canonical JSON (no clock values), so a later tool can regenerate it and byte-compare.
Disclosed in the output: the U pair spans two sites and regimes (qraw1001: original 6 h batch on 243, certified;
qout1001: 16 h rerun on 241); the acceptors' eligible_for_u=false is the diagnostic default, and the U source is
the registered A4 reuse through this handoff (section 5.3); the original 6 h screening's selection is recorded as
a reference only (section 5.1).
usage: python -I -B compute_u_v3.py <handoff snapshot json> <output json (new file)>
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parent
CHAIN = B3 / "POST_20261110_FORMAL_CHAIN_V1"
RERUN = CHAIN / "RERUN_V1_241"
ORIGINAL_SITE = CHAIN / "RERUN_V1"
HELPER = ORIGINAL_SITE / "u_original_curve_v1.py"
HELPER_SHA256 = "3816ff9402b6a2cab0c81a930c72a0bca64e2a83b2139d1a55f945eed3064bc2"
PREREGISTRATION = B3.parents[2] / "config" / "preregistration.json"
U_RULE_KEY = ("unresolved", "training_updates_optimizer_scheduler_precision", "decision", "updates_U")
PINNED = {  # the reviewed modules this tool imports or relies on (rerun chain, both sites)
    RERUN / "amended_state_v1.py": "c70132bef593fd8056a9cf4d8182c96f04e6b54719971d0dbbe5dea5e82eaca3",
    RERUN / "classify_attempt_v1.py": "d7f2b56ff161f9a597d906833df889bcec5d8c2a46e356a970832eca1947129d",
    ORIGINAL_SITE / "classify_attempt_v1.py": "d7f2b56ff161f9a597d906833df889bcec5d8c2a46e356a970832eca1947129d",
    RERUN / "original_certification_v1.py": "5567b90d305aab6d01510aeb92b677479c4abeb5d2b3748573b545d890261f10",
    ORIGINAL_SITE / "original_certification_v1.py": "5567b90d305aab6d01510aeb92b677479c4abeb5d2b3748573b545d890261f10",
    RERUN / "a4_action_common_v24.py": "166932ddca429812e8bab14e100928aa685c94896114f15ce43e9a57209b532c",
}
U_RULE_VERBATIM = (
    "identical for all arms; H = 19,200 calibration updates with V0 every 960; candidates t_k = 960k for k in "
    "{4, 8, 12, 16, 20}; t_k qualifies only if both A4 calibration runs have a certified complete V0 prefix through "
    "t_k and each improves V0 ADE by less than 1% from update 0.75 t_k to t_k, i.e. (ADE(0.75 t_k) - ADE(t_k)) / "
    "ADE(0.75 t_k) < 0.01; U is the smallest qualifying t_k within the stage-2 budget; no interpolation, "
    "extrapolation, or failure step as U; a negative improvement satisfies the rule but is disclosed and is not "
    "evidence of convergence; any later failure is disclosed; if no t_k qualifies, U is undetermined")
H, INTERVAL, THRESHOLD = 19200, 960, 0.01
CANDIDATES = tuple(INTERVAL * k for k in (4, 8, 12, 16, 20))
HEADS = ("raw_waypoint", "output_only_frozen_D")
RUN_SUFFIX = {"raw_waypoint": "raw1001", "output_only_frozen_D": "out1001"}
CURVE_PIN = "training/prefix/prefix_curve.json"
SELECTIONS = {"SELECT_L": "L", "SELECT_Q": "Q"}
SCHEMA = "skillformer_u_rule_application_v3"
EXPORT_SCHEMA = "skillformer_u_original_curve_export_v1"


class URuleError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise URuleError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
            + "\n").encode("utf-8")


def strict_json(raw, label):
    """UTF-8 JSON with no duplicate keys and no NaN/Infinity."""
    def pairs(items):
        keys = [k for k, _ in items]
        require(len(keys) == len(set(keys)), label + ": duplicate JSON key")
        return dict(items)

    def constant(name):
        raise URuleError(label + ": non-finite JSON constant " + name)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_constant=constant)


def finite_nonneg(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def check_pins():
    for path, expected in PINNED.items():
        require(sha(path.read_bytes()) == expected, "reviewed module differs from its pin: " + str(path))
    require(sha(HELPER.read_bytes()) == HELPER_SHA256, "original-site helper differs from its pin")


def registered_rule():
    raw = PREREGISTRATION.read_bytes()
    value = strict_json(raw, "preregistration")
    for key in U_RULE_KEY:
        require(isinstance(value, dict) and key in value, "registered U rule not found at " + "/".join(U_RULE_KEY))
        value = value[key]
    require(value == U_RULE_VERBATIM, "U_RULE_VERBATIM differs from the registered updates_U text")
    return {"path": str(PREREGISTRATION), "sha256": sha(raw), "key": "/".join(U_RULE_KEY)}


def regenerate_handoff(snapshot_path):
    """amended_state_v1.decide on the live policy, serialized exactly as amended_state_v1.main writes it."""
    if str(RERUN) not in sys.path:
        sys.path.insert(0, str(RERUN))
    import amended_state_v1 as amended
    import a4_action_common_v24 as c
    require(Path(amended.__file__).resolve().parent == RERUN and Path(c.__file__).resolve().parent == RERUN,
            "amended_state or common imported from another folder")
    result = amended.decide(c.LIVE_POLICY)
    regenerated = (json.dumps(result, sort_keys=True, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    given = Path(snapshot_path).read_bytes()
    require(regenerated == given, "the handoff snapshot differs from amended_state regenerated on the live policy")
    strict_json(given, "handoff")
    return result, {"path": str(Path(snapshot_path).resolve()), "sha256": sha(given),
                    "regenerated_equal": True, "view_sha256": result.get("view_sha256"),
                    "policy": str(c.LIVE_POLICY)}, c


def check_handoff(result):
    candidate = SELECTIONS.get(result.get("outcome"))
    require(candidate is not None, "no candidate selected (outcome %s): U is not computed" % result.get("outcome"))
    handoff = result.get("handoff") or {}
    require(handoff.get("candidate") == candidate, "handoff candidate differs from the outcome")
    expected = {head: candidate.lower() + RUN_SUFFIX[head] for head in HEADS}
    require(handoff.get("u_runs") == expected, "handoff u_runs are not the registered seed-1001 pair")
    attempts = handoff.get("accepted_attempts") or {}
    for head in HEADS:
        attempt = attempts.get(expected[head])
        require(isinstance(attempt, dict) and attempt.get("class") == "PASS",
                "the accepted attempt of %s is not PASS" % expected[head])
    return candidate, expected, attempts


def original_export(run_id, policy_path):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "export.json"
        done = subprocess.run([sys.executable, "-I", "-B", str(HELPER), str(policy_path), run_id, str(out)],
                              capture_output=True, timeout=1800, cwd=str(ORIGINAL_SITE))
        require(done.returncode == 0, "original-site export failed: "
                + done.stderr.decode("utf-8", "replace")[-1500:])
        export = strict_json(out.read_bytes(), "original export")
    require(export.get("schema") == EXPORT_SCHEMA and export.get("run_id") == run_id
            and export.get("helper_sha256") == HELPER_SHA256, "original export identity differs")
    require(export.get("outcome") == "COMPLETE", "original readback is not an accepted or certified COMPLETE")
    curve = base64.b64decode(export["curve_b64"].encode("ascii"), validate=True)
    require(sha(curve) == export.get("curve_sha256"), "original export curve bytes differ from their SHA")
    row = dict(export["row"])
    if export.get("row_has_evidence_failure"):
        row["evidence_failure"] = True
    source = {"site": "243 original diagnostic batch (6 h cap), certified completion (amendment v5.4)"
                      if export.get("certified") else "243 original diagnostic batch (6 h cap)",
              "readback_entry": export["readback_entry"], "readback_plan_sha256": export["readback_plan_sha256"],
              "readback_summary_sha256": export["readback_summary_sha256"], "raw_outcome": export["raw_outcome"],
              "certified": export["certified"], "certification_record_sha256": export["certification_record_sha256"],
              "eligible_for_u_as_accepted": export["eligible_for_u_as_accepted"]}
    reference = {"original_6h_screening_selection": export.get("original_selection"),
                 "readback_entry": export["readback_entry"],
                 "note": "amendment v5 section 5.1: reference record of the original 6 h screen, not a U source"}
    return row, curve, export["request_training"], source, reference


def rerun_export(run_id, attempt, policy_path):
    if str(RERUN) not in sys.path:
        sys.path.insert(0, str(RERUN))
    import classify_attempt_v1 as classify
    require(Path(classify.__file__).resolve().parent == RERUN, "classifier imported from another folder")
    readback = attempt.get("readback")
    require(isinstance(readback, str) and readback, "accepted rerun attempt names no readback: " + run_id)
    ctx = classify.reverify(policy_path, readback)
    require(ctx["target"]["entry"] == attempt.get("entry"), "readback target is not the accepted attempt")
    verified = ctx["verified"]
    require(verified.get("outcome") == "COMPLETE", "rerun readback is not an accepted COMPLETE: " + readback)
    row = (verified.get("runs") or {}).get(run_id)
    require(isinstance(row, dict), "run not in its verified readback: " + run_id)
    curve = ctx["artifacts"].get(run_id + "/prefix_curve.json")
    require(curve is not None, "no returned prefix curve for " + run_id)
    _, requests, _ = ctx["c"].task_config(ctx["target"])
    training = (requests.get(run_id) or {}).get("training") or {}
    source = {"site": "241 rerun (16 h cap)", "accepted_entry": attempt.get("entry"), "readback_entry": readback,
              "readback_plan_sha256": ctx["policy"][readback]["plan"]["sha256"],
              "readback_summary_sha256": ctx["policy"][readback]["result_summary_sha256"],
              "eligible_for_u_as_accepted": verified.get("eligible_for_u")}
    request = {k: training.get(k) for k in ("diagnostic_variant", "head", "seed", "learning_rate")}
    return row, curve, request, source


def load_curve(run_id, head, candidate, row, raw, request):
    require(row.get("class") == "COMPLETE", "A4 run is not COMPLETE: " + run_id)
    require("evidence_failure" not in row, "A4 run has an evidence failure: " + run_id)
    require((row.get("gate") or {}).get("pass") is True, "A4 run did not pass the section 3.4 gates: " + run_id)
    require(sha(raw) == (row.get("evidence_sha256") or {}).get(CURVE_PIN),
            "returned prefix curve differs from the readback pin: " + run_id)
    curve = strict_json(raw, "prefix curve " + run_id)
    identity = curve.get("identity") or {}
    require(curve.get("schema") == "skillformer_calibration_prefix_v1"
            and curve.get("status") == "CALIBRATION_PREFIX_ONLY", "prefix curve schema differs: " + run_id)
    require(identity.get("head") == head and identity.get("seed") == 1001 and identity.get("updates") == H
            and identity.get("interval") == INTERVAL, "prefix curve identity differs: " + run_id)
    validations = curve.get("validations")
    require(isinstance(validations, list) and all(isinstance(item, dict) for item in validations)
            and [item.get("update") for item in validations] == list(range(INTERVAL, H + 1, INTERVAL)),
            "prefix curve is not a complete 960-step V0 grid through 19,200: " + run_id)
    require(all(finite_nonneg(item.get("V0_ADE")) for item in validations),
            "V0 ADE not finite and non-negative: " + run_id)
    require(validations == row.get("validations"), "prefix curve differs from the readback row: " + run_id)
    require(request.get("diagnostic_variant") == candidate and request.get("head") == head
            and request.get("seed") == 1001 and request.get("learning_rate") == identity.get("learning_rate"),
            "authenticated training request does not name this candidate, head, seed 1001 and rate: " + run_id)
    return {"run_id": run_id, "head": head, "prefix_curve_sha256": sha(raw),
            "identity": identity, "ade": {item["update"]: item["V0_ADE"] for item in validations}}


def evaluate(runs):
    """The registered rule, exactly as compute_u_v2.evaluate."""
    table = []
    for t in CANDIDATES:
        start = t * 3 // 4
        entry = {"t_k": t, "from_update": start, "runs": {}}
        for run in runs:
            before, after = run["ade"][start], run["ade"][t]
            if before == 0:
                entry["runs"][run["run_id"]] = {"ADE_from": before, "ADE_t_k": after, "relative_improvement": None,
                                                "status": "UNDEFINED_ZERO_DENOMINATOR"}
                continue
            improvement = (before - after) / before
            entry["runs"][run["run_id"]] = {"ADE_from": before, "ADE_t_k": after, "relative_improvement": improvement,
                                            "status": "BELOW_THRESHOLD" if improvement < THRESHOLD else "NOT_BELOW",
                                            "negative_improvement_disclose": improvement < 0}
        statuses = {item["status"] for item in entry["runs"].values()}
        if "NOT_BELOW" in statuses:
            entry["candidate"] = "DOES_NOT_QUALIFY"
        elif "UNDEFINED_ZERO_DENOMINATOR" in statuses:
            entry["candidate"] = "UNDEFINED_PENDING_RULING"
        else:
            entry["candidate"] = "QUALIFIES"
        table.append(entry)
    return table


def compute(snapshot_path):
    check_pins()
    rule_source = registered_rule()
    result, handoff_source, c = regenerate_handoff(snapshot_path)
    candidate, u_runs, attempts = check_handoff(result)
    policy_path = Path(c.LIVE_POLICY).resolve()
    runs, sources, reference = [], {}, None
    for head in HEADS:
        run_id = u_runs[head]
        attempt = attempts[run_id]
        if attempt.get("entry") == "original":
            row, raw, request, source, reference = original_export(run_id, policy_path)
        else:
            row, raw, request, source = rerun_export(run_id, attempt, policy_path)
        run = load_curve(run_id, head, candidate, row, raw, request)
        runs.append(run)
        sources[head] = dict(source, run_id=run_id, prefix_curve_sha256=run["prefix_curve_sha256"],
                             curve_identity=run["identity"], request_training=request)
    table = evaluate(runs)
    qualifying = [e["t_k"] for e in table if e["candidate"] == "QUALIFIES"]
    undefined = [e["t_k"] for e in table if e["candidate"] == "UNDEFINED_PENDING_RULING"]
    smallest = qualifying[0] if qualifying else None
    if undefined and (smallest is None or min(undefined) < smallest):
        status = "PENDING_RULING_ON_UNDEFINED_RATIO"
    else:
        status = "COMPUTED_PENDING_STAGE2_BUDGET" if qualifying else "U_UNDETERMINED"
    return {
        "schema": SCHEMA, "status": status, "rule_verbatim": U_RULE_VERBATIM, "rule_source": rule_source,
        "source": {"handoff": handoff_source, "outcome": result["outcome"],
                   "amendment": "AMENDMENT_REQUEST.md v5 section 5.2-5.3 (user-approved 2026-11-10)"},
        "selected_candidate": candidate,
        "a4_calibration_runs": sources,
        "candidates": table, "qualifying_t_k": qualifying, "undefined_t_k_pending_ruling": undefined,
        "smallest_qualifying_t_k_without_budget": smallest,
        "negative_improvements_to_disclose": [{"t_k": e["t_k"], "run_id": r} for e in table
                                              for r, v in e["runs"].items() if v.get("negative_improvement_disclose")],
        "final_U": None,
        "final_U_requires": "the user's stage-2 budget decision; U is the smallest qualifying t_k within it",
        "original_screening_reference": reference,
        "disclosures": [
            "the U pair spans two sites and regimes: the raw run is the original 6 h batch on 243 (certified "
            "completion), the output_only run is a 16 h rerun on 241 from the evo role copies",
            "the acceptors set eligible_for_u=false for every diagnostic run; the U source here is the registered "
            "A4 reuse (AMENDMENT_REQUEST.md:958-960) through the reviewed handoff (amendment v5 section 5.3)",
            "the handoff carries no file pins (amendment v5 section 5.2); this tool resolved them through the "
            "reviewed verification paths named in source"],
        "tool": {"compute_u_v3_sha256": sha(Path(__file__).resolve().read_bytes()), "helper_sha256": HELPER_SHA256,
                 "pinned": {str(p): s for p, s in PINNED.items()}},
    }


def main(argv):
    if len(argv) != 2:
        raise SystemExit(__doc__)
    snapshot, output = argv
    out = Path(output)
    require(not out.exists(), "output exists; choose a new file")
    result = compute(snapshot)
    with open(out, "xb") as stream:
        stream.write(canonical(result))
    print(json.dumps({k: result[k] for k in ("status", "selected_candidate", "qualifying_t_k",
                                             "undefined_t_k_pending_ruling", "smallest_qualifying_t_k_without_budget")}))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except URuleError as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
