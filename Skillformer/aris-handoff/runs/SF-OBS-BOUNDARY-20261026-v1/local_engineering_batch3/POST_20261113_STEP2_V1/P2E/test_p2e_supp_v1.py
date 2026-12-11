# -*- coding: utf-8 -*-
"""Package 2e supplementary checks after the code review PASS (server, CPU). Suite `p2esupp`. Closes non-blocking items
of API_REVIEW_ATTEMPT14 (claude-fable-5-2) without touching any frozen 2e file (P2E_FROZEN_SHAS_20261116.txt):
- NB1: generated Q1 and Q1c batches at 36,000 s and an E-det pair at 16,200 s (prepare_step2_v2c, consistent
  U = 38,400 sources) are assembled with the real stage v20 closure (test_p2b_prepare_v1.assemble, real bytes) and
  checked by the REAL stage v20 check_batch in a separate process (the server-side batch gate, whose run_scope runs
  the entry and boundary checks); every run's identity carries the generated seconds;
- NB3: the plan's Q2b rows carry reference_run_id (at least one set); split_check refuses a forward reference (on a
  copied plan) and the joint split [main + joint[:1], joint[1:]], which passes coverage and pairing and reaches the
  dedicated joint-last check;
- NB5: the Q1c batch at 36,000 s is generated and accepted by the stage gate (above);
- NB6: the fresh-process SOURCES comparison has exactly two entries in both chains (no vacuous pass);
- NB7: the prepare_step2_v2c command line starts from a fresh process and prints its usage.
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = STEP2.parent
sys.path[:0] = [str(STEP2 / "CHAIN_S2EC"), str(HERE), str(STEP2 / "P2B"), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v26c as c  # noqa: E402,F401  (first: the 241 wire wins)
import p2e_fixture_v1 as fx  # noqa: E402
import prepare_step2_v2c as prep  # noqa: E402
import test_p2b_prepare_v1 as tp  # noqa: E402  (helpers: assemble with the real stage v20 closure)
import test_p2e_isolation_v1 as iso  # noqa: E402  (helpers: fresh)

RESULTS = {}
CHECK = r"""
import json, sys
bundle = sys.argv[1]
sys.path[:0] = [bundle]
import a4_remote_stage_v20 as stage
spec = json.loads(open(sys.argv[2] + "/task_spec.json", "rb").read())
info = stage.check_batch(spec)
print(json.dumps({"segment": info["segment"], "edet": info["edet"],
                  "seconds": sorted({v["seconds"] for v in info["identities"].values()}),
                  "runs": len(info["identities"])}))
"""


def stage_check(files, work, entry):
    bundle = tp.assemble(files, work, entry)
    proc = subprocess.run([sys.executable, "-I", "-B", "-c", CHECK, str(bundle), str(bundle)[:-len("_bundle")]],
                          capture_output=True, text=True, timeout=900)
    if proc.returncode != 0:
        raise AssertionError("stage v20 check_batch refused:\n" + proc.stderr[-4000:])
    return json.loads(proc.stdout.strip().splitlines()[-1])


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.work = self.tmp / "work"
        self.work.mkdir()
        self.w = fx.World(self.tmp, self.work)


class StageGate(Base):
    def test_nb1_nb5_stage_v20_accepts(self):
        out = {}
        for b, segment in ((1, "Q1"), (2, "Q1c")):
            cfg = self.w.config(b, segment, self.w.ids(segment))
            got = stage_check(prep.build(cfg), self.work, cfg["entry"])
            self.assertEqual((got["segment"], got["seconds"], got["runs"]), (segment, [36000], 6))
            out[segment] = got
        self.w.register_qb()
        roles = {r["role"]: r["run_id"] for r in self.w.plan["segments"]["Edet_Qb"]["rows"]}
        cfg = self.w.config(3, "Edet_Qb", [roles["edet_pair_a"], roles["edet_pair_b"]], seconds=16200, v63=None,
                            max_parallel=2)
        got = stage_check(prep.build(cfg), self.work, cfg["entry"])
        self.assertEqual((got["segment"], got["seconds"], got["edet"]), ("Edet_Qb", [16200], "pair"))
        out["Edet_Qb"] = got
        RESULTS["nb1_nb5_stage_v20"] = out


class SplitMore(Base):
    def test_nb3_reference_and_joint(self):
        out = {}
        plan = self.w.plan
        rows = plan["segments"]["Q2b"]["rows"]
        with_ref = [r for r in rows if r.get("reference_run_id")]
        self.assertTrue(with_ref)  # the field exists and is set: the reference check is not vacuous
        out["rows_with_reference"] = len(with_ref)
        order = self.w.ids("Q2b")
        kind = {r["run_id"]: r["role"] for r in rows}
        main = [rid for rid in order if kind[rid] != "joint"]
        joint = [rid for rid in order if kind[rid] == "joint"]
        fx.split_check(plan, "Q2b", [main[:10], main[10:] + joint])
        with self.assertRaisesRegex(ValueError, "joint rows are not last") as caught:
            fx.split_check(plan, "Q2b", [main + joint[:1], joint[1:]])
        out["joint_split"] = str(caught.exception)
        bad = copy.deepcopy(plan)
        brows = bad["segments"]["Q2b"]["rows"]
        early = next(r for r in brows if r["run_id"] in main[:10] and r["role"] != "joint")
        late = main[-1]
        early["reference_run_id"] = late
        with self.assertRaisesRegex(ValueError, "references a row of a later batch") as caught:
            fx.split_check(bad, "Q2b", [main[:10], main[10:] + joint])
        out["forward_reference"] = str(caught.exception)
        RESULTS["nb3_split_check"] = out


class Isolation(unittest.TestCase):
    def test_nb6_nb7(self):
        s2ec = iso.fresh(STEP2 / "CHAIN_S2EC", "c")
        s2e = iso.fresh(STEP2 / "CHAIN_S2E", "")
        self.assertEqual((len(s2ec["sources"]), len(s2e["sources"])), (2, 2))
        self.assertEqual(s2ec["sources"], s2e["sources"])
        out = subprocess.run([sys.executable, "-I", "-B", str(HERE / "prepare_step2_v2c.py")], capture_output=True,
                             timeout=600)
        text = (out.stdout + out.stderr).decode("utf-8", "replace")
        self.assertIn("usage", text.lower())
        self.assertNotIn("Traceback", text)
        RESULTS["nb6_nb7"] = {"sources_entries": 2, "prepare_cli": "usage printed (exit %d)" % out.returncode}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str,
                     ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
