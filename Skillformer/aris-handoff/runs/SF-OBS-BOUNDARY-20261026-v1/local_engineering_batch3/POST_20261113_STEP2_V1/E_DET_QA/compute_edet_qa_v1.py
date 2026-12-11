# -*- coding: utf-8 -*-
"""Compute the Edet_Qa determinism report and triple state locally (no server action) from the accepted b4 (pair) and
b5 (solo) evidence, through the frozen code only: prepare_step2_v2d's _approval, _lock, _segment_histories and
_edet_report (edet_report_v3.determinism_report) and edet_triple_state_v1.triple_state, exactly the calls of
prepare_step2_v2d.compute_gates for a Q2a batch, run without generating any batch. Inputs, all pinned by SHA-256:
- batches: each batch's task_spec.json and batch/batch_result.json from its r1 readback RETURNED;
- runs: request_<rid>.json and <rid>/completion.json from the r1 RETURNED; the artifacts v8 RETURNED_PATHS files from
  the C7 e1 RETURNED;
- preregistration_sha256: formal_a4_calibration_plan_gate_v6.PREREG_SHA (the registered constant).
Writes (new files only): E_DET_QA/edet_inputs.json, edet_report.json, triple_state.json (canonical), RESULT.json.
usage: python -I -B compute_edet_qa_v1.py
"""
import hashlib, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
sys.path[:0] = [str(STEP2 / "CHAIN_S2EJ"), str(STEP2 / "P2J"), str(STEP2 / "P2B"), str(STEP2),
                str(STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1")]
import s2_paths_v1
s2_paths_v1.setup()
import a4_action_common_v26j as c  # noqa: F401  (the chain's path setup)
import prepare_step2_v2d as prep
from formal_data_boundary_v3 import canonical
from stabilization_artifacts_v8 import RETURNED_PATHS
from formal_a4_calibration_plan_gate_v6 import PREREG_SHA
A = STEP2 / "CHAIN_S2EI" / "A4_ACTIONS"
BATCHES = {"b4": ["edqa_pa", "edqa_pb"], "b5": ["edqa_so"]}
pin = lambda p: {"path": str(Path(p).resolve()), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()}


def main():
    outs = [HERE / n for n in ("edet_inputs.json", "edet_report.json", "triple_state.json", "RESULT.json")]
    assert not any(p.exists() for p in outs), "an output exists already"
    batches, runs = [], {}
    for b, rids in BATCHES.items():
        r1 = A / ("a4_s2e_b99548f5_%s_r1" % b) / "ATTEMPT1" / "RETURNED"
        e1 = A / ("a4_s2e_b99548f5_%s_e1" % b) / "ATTEMPT1" / "RETURNED"
        batches.append({"spec": pin(r1 / "task_spec.json"), "result": pin(r1 / "batch" / "batch_result.json")})
        for rid in rids:
            returned = {p: pin(e1 / rid / p) for p in RETURNED_PATHS if (e1 / rid / p).is_file()}
            runs[rid] = {"request": pin(r1 / ("request_%s.json" % rid)), "completion": pin(r1 / rid / "completion.json"),
                         "returned": returned}
    inputs = {"batches": batches, "runs": runs, "preregistration_sha256": PREREG_SHA}
    config = json.loads((STEP2 / "E_B5" / "config.json").read_bytes())
    m = prep.modules()
    plan_raw = prep._read_pinned(config["plan"], "E plan")
    plan = json.loads(plan_raw)
    plan_sha = hashlib.sha256(plan_raw).hexdigest()
    approval, _ = prep._approval(config, plan, m)
    root = config["ledger_root"]
    lock_raw, lock_sha, lock = prep._lock(m, plan_raw, plan_sha, approval, root, plan, {}, "Q2a")
    edet_segment = m["triple"].EDET_FOR_LOCK[lock["decision"]]
    histories, pending = prep._segment_histories(m, root, plan, plan_sha, edet_segment, {})
    report = prep._edet_report(m, plan_raw, plan_sha, inputs)
    state_raw, state = m["triple"].triple_state(plan_raw, plan_sha, approval, lock_raw, histories, None, report)
    admits = {}
    for lanes in (1, 2):
        try:
            m["triple"].admits_q2(state, plan_sha, lock_sha, lanes)
            admits[lanes] = "ADMITS"
        except ValueError as exc:
            admits[lanes] = "REFUSED: " + str(exc)
    files = {"edet_inputs.json": canonical(inputs), "edet_report.json": canonical(report), "triple_state.json": state_raw}
    for name, raw in files.items():
        with open(HERE / name, "xb") as h:
            h.write(raw)
    result = {"lock_decision": lock["decision"], "lock_sha256": lock_sha, "edet_segment": edet_segment,
              "pending_launches": sorted(pending) if pending else [], "report": {k: report.get(k) for k in
              ("reproducibility", "release", "reasons")}, "triple_state": state.get("state"),
              "triple_release": state.get("release"), "admits_q2": admits,
              "files_sha256": {n: hashlib.sha256(r).hexdigest() for n, r in files.items()},
              "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    with open(HERE / "RESULT.json", "xb") as h:
        h.write(canonical(result))
    print(json.dumps(result, indent=1, ensure_ascii=False))
    print(json.dumps({k: v for k, v in report.items() if k not in ("reasons",)}, indent=1, default=str)[:3000])


if __name__ == "__main__":
    main()
