# -*- coding: utf-8 -*-
"""A real completed run through each chain's real acceptor and the real classifier (code review round 2, item 1;
server, read-only). Suite `cpass`.

Input: sanity round 3's lraw1001 (L, raw, 200 updates; trainer v6, recorder v1, run v15, through parent
acceptance), already on the server and only read here.
For each chain the steps `accept_runs` takes for a COMPLETE run are applied to the real files, in its order, and
the per-run row it builds is handed to `classify_attempt_v1.classify_run` with the acceptor's artifact map:
- original chain: supervisor v14 `classify_run` -> remote v15 `batch_evidence` -> accept v14 `decode_gz`,
  `check_returned`, `complete_run`, `diagnostics_check(complete=True)`, `diagnostic_gates`; classifier with
  `rerun=False` on the run's real v17 scheduler state;
- rerun chain: supervisor v15 `classify_run` (directory attestations) -> remote v16 `batch_evidence` -> accept v15
  the same steps; classifier with `rerun=True` on that state extended with v17r admission fields (each admission's
  guard produced by stage v17r's own `evaluate_guard`, then replayed by the classifier).
Disclosed: the horizon is the run's own 200 updates and the cap its own approved seconds (the classifier's cap check
uses the request); the rerun-chain admission guard fields are synthesized because no v17r run has completed yet.
Both must classify PASS with no failure-prefix field; then the same row with a failing gate must classify
DEFINITE_FAIL.
usage: python -I -B test_complete_pass_v1.py
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
import unittest
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
DIAG = B3 / "POST_20261108_DIAG_BATCH_V1"
sys.path[:0] = [str(HERE), str(DIAG)]
import classify_attempt_v1 as cl  # noqa: E402

TASK = Path("/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests/diagb_sanity_s1109t0049/task")
RUN = "lraw1001"
RESULTS = {}


def accept_row(acc, sup, remote, rerun):
    spec = json.loads((TASK / "task_spec.json").read_bytes())
    row = next(r for r in spec["runs"] if r["run_id"] == RUN)
    request = json.loads(Path(row["request"]["path"]).read_bytes())
    policy = json.loads(Path(row["policy"]["path"]).read_bytes())
    state = json.loads((TASK / "batch" / "batch_state.json").read_bytes())
    n = len(state["runs"][RUN]["admissions"])
    head = spec["run_heads"][RUN]
    pins = sup.classify_run(TASK / "runs" / RUN, "CHILD_EXIT0", head, n) if rerun else \
        sup.classify_run(TASK / "runs" / RUN, "CHILD_EXIT0", head)
    assert pins["status"] == "COMPLETE", pins["status"]
    files = acc.decode_gz(remote.batch_evidence(TASK, spec, None, time.monotonic() + 600)[RUN])
    acc.check_returned(RUN, files, pins)
    result, _ = acc.complete_run(RUN, files, pins, request, spec, row)
    ids = json.loads(files[remote.PROVENANCE_SUMMARY])["record_ids"]
    step0, validations, _ = acc.diagnostics_check(RUN, files, result, ids, complete=True, request=request)
    gate = acc.diagnostic_gates(step0["V0_ADE"], validations, result["actual_updates"], request["training"]["updates"],
                                result["gradient_norm_rescaled_count"], 0, True)
    verified = {"class": "COMPLETE", "evidence_sha256": {k: hashlib.sha256(v).hexdigest() for k, v in files.items()},
                "gate": gate, "validations": validations}  # the row accept_runs builds for a COMPLETE run
    saved = {RUN + "/" + acc.SHORT.get(name, name.replace("/", "_")): raw for name, raw in files.items()}
    auth = policy["authorizations"]["calibration_pilot"] if "authorizations" in policy else policy["calibration_pilot"]
    return spec, request, auth, state, pins, verified, saved


def classify(chain_c, rerun, request, auth, state, pins, verified, saved, launch):
    cap = request["limits"]["seconds"]
    ctx = {"c": chain_c, "rerun": rerun, "cap": cap, "record": None, "verified": {"runs": {RUN: verified}},
           "artifacts": saved}
    result_file = {"runs": {RUN: {"status": state["runs"][RUN]["status"]}}}
    return cl.classify_run(ctx, RUN, state, result_file, {RUN: pins}, {RUN: state["runs"][RUN]["status"]}, request,
                           auth, launch)


class CompletePass(unittest.TestCase):
    def test_original_chain(self):
        import a4_action_common_v23 as c23
        import a4_detached_accept_v14 as acc
        import a4_detached_remote_v15 as remote
        import a4_detached_supervisor_v14 as sup
        spec, request, auth, state, pins, verified, saved = accept_row(acc, sup, remote, False)
        self.assertIs(verified["gate"]["pass"], True, verified["gate"])
        self.assertNotIn("prefix_evidence", verified)
        out = classify(c23, False, request, auth, state, pins, verified, saved, {})
        self.assertEqual(out["class"], "PASS", out)
        failing = dict(verified, gate=dict(verified["gate"], **{"pass": False}))
        self.assertEqual(classify(c23, False, request, auth, state, pins, failing, saved, {})["class"], "DEFINITE_FAIL")
        RESULTS["original_chain"] = {"class": out["class"], "reasons": out["reasons"], "files": sorted(saved)}

    def test_rerun_chain(self):
        import a4_action_common_v24 as c24
        import a4_detached_accept_v15 as acc
        import a4_detached_remote_v16 as remote
        import a4_detached_supervisor_v15 as sup
        import a4_remote_stage_v17r as stage
        spec, request, auth, state, pins, verified, saved = accept_row(acc, sup, remote, True)
        self.assertEqual((pins["training_dir_present"], set(pins["gpu_checks_dir_present"].values()) <= {True}),
                         (True, True))
        cap = request["limits"]["seconds"]
        expiry = datetime.fromisoformat(auth["expires_at"])
        adm = state["runs"][RUN]["admissions"]
        start0 = datetime.fromisoformat(adm[0]["started_at_utc"])
        launch = {"origin": 1000.0, "timeouts": {"inner": 10 ** 6},
                  "launch_clock_pair": {"monotonic": 1001.0, "utc": (start0 - timedelta(hours=1)).isoformat()}}
        d_mono = launch["origin"] + launch["timeouts"]["inner"]
        d_utc = sup.supervised_deadline_utc(launch, d_mono)
        expiry = max(expiry, start0 + timedelta(days=5))  # the sanity run's own expiry may be earlier than T + 660
        auth = dict(auth, expires_at=expiry.isoformat())
        for row in adm:
            utc = datetime.fromisoformat(row["started_at_utc"])
            mono = 1001.0 + (utc - datetime.fromisoformat(launch["launch_clock_pair"]["utc"])).total_seconds()
            end = datetime.fromisoformat(row["finished_at_utc"])
            guard = stage.evaluate_guard((mono, utc), d_mono, d_utc, expiry, cap)
            row.update(started_monotonic=mono, finished_monotonic=mono + (end - utc).total_seconds(),
                       guard=dict(guard, auth_deadline_monotonic=mono + (expiry - utc).total_seconds()))
        state.update(supervised_deadline_monotonic=d_mono, supervised_deadline_utc=d_utc.isoformat(),
                     auth_expires_at=expiry.isoformat(), T=cap, stop_sample=None)
        out = classify(c24, True, request, auth, state, pins, verified, saved, launch)
        self.assertEqual(out["class"], "PASS", out)
        RESULTS["rerun_chain"] = {"class": out["class"], "reasons": out["reasons"], "admissions": len(adm)}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True,
                     ensure_ascii=False))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
