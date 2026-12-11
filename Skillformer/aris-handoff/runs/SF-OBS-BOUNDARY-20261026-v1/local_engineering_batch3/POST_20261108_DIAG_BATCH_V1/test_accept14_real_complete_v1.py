# -*- coding: utf-8 -*-
"""Acceptance of a REAL complete run (review round 2, non-blocking item 1; run on the server, read-only; v1).

Sanity round 3's lraw1001 (L, raw, 200 updates; trainer v6, recorder v1, run v15 through parent acceptance) goes
through exactly the functions the batch readback uses, in their order:
1. supervisor v14 `classify_run` on the run directory -> the per-run pins (must be COMPLETE);
2. remote v15 `batch_evidence` on the sanity task root (no terminal: the evidence itself, gzip) and acceptance's
   `decode_gz`;
3. acceptance `check_returned`, `complete_run`, `diagnostics_check(complete=True)` and `diagnostic_gates` with the
   arguments `accept_runs` passes (horizon = the request's 200 updates instead of 19,200);
4. the result must be a passing gate and no evidence failure.
Nothing is written on the server; the sanity directory is only read.
usage: python -I -B test_accept14_real_complete_v1.py
"""
from __future__ import annotations

import json
import sys
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_detached_accept_v14 as acc  # noqa: E402  (also puts the chain folders on sys.path)
import a4_detached_remote_v15 as remote  # noqa: E402
import a4_detached_supervisor_v14 as sup  # noqa: E402
from formal_s6_diag_record_v1 import diagnostic_gates  # noqa: E402

TASK = Path("/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests/diagb_sanity_s1109t0049/task")
RUN = "lraw1001"


class RealComplete(unittest.TestCase):
    def test_real_complete_run_is_accepted_and_passes(self):
        spec = json.loads((TASK / "task_spec.json").read_bytes())
        row = next(r for r in spec["runs"] if r["run_id"] == RUN)
        request = json.loads(Path(row["request"]["path"]).read_bytes())
        pins = sup.classify_run(TASK / "runs" / RUN, "CHILD_EXIT0", spec["run_heads"][RUN])
        self.assertEqual(pins["status"], "COMPLETE")
        evidence = remote.batch_evidence(TASK, spec, None, time.monotonic() + 600)[RUN]
        files = acc.decode_gz(evidence)
        acc.check_returned(RUN, files, pins)
        result, admissions = acc.complete_run(RUN, files, pins, request, spec, row)
        ids = json.loads(files[remote.PROVENANCE_SUMMARY])["record_ids"]
        step0, validations, steps = acc.diagnostics_check(RUN, files, result, ids, complete=True, request=request)
        gate = diagnostic_gates(step0["V0_ADE"], validations, result["actual_updates"],
                                request["training"]["updates"], result["gradient_norm_rescaled_count"], 0, True)
        self.assertIs(gate["pass"], True, gate)
        RESULTS.update(classify=pins["status"], returned_files=sorted(files), admissions=sorted(admissions),
                       actual_updates=result["actual_updates"], step_rows=len(steps), validations=len(validations),
                       step0_V0=step0["V0_ADE"], gate=gate,
                       evidence_gzip_bytes=sum(len(item["gzip_b64"]) * 3 // 4 for item in evidence.values()))


RESULTS = {}

if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
