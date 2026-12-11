# -*- coding: utf-8 -*-
"""Package 2e cap rule (server, CPU). Suite `p2ecap`. PACKAGE2E_RUNCAP_DESIGN_V2.md section 4 tests 1 and 2.

On a real make_e_plan_v1 plan with consistent U = 38,400 sources (p2e_fixture_v1), with the REAL prepare_step2_v2c and
the REAL common v26c v63_cap_rule on the generated spec and requests:
1  prepare: a Q1 batch at exactly 36,000 s with the v63 pin is generated (every request carries 36,000); refused, with
   nothing returned: 21,600, 35,999, 36,001, no pin, a pin to other bytes. E-det (after the real Q-b lock): a pair
   batch at 16,200 s without the pin is generated; refused at 36,000, with the pin, and at 36,000 with the pin. The rule
   function itself: mixed update counts refused; a non-U-length (19,200) batch keeps <= 21,600 and no pin;
2  common v26c: the generated Q1 and E-det batches pass; refused from the generated files altered in memory: seconds
   21,600 / 36,001, config without the pin, a pin to other bytes, E-det at 36,000, E-det with the pin, a config whose
   segment differs from the requests' rows (e_row cross-check), spec and requests naming different runs.
"""
from __future__ import annotations

import copy
import json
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
import a4_action_common_v26c as c  # noqa: E402  (first: the 241 wire wins)
import e_roster_v2 as er  # noqa: E402
import p2e_fixture_v1 as fx  # noqa: E402
import prepare_step2_v2c as prep  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}


def jl(raw):
    return json.loads(raw)


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.work = self.tmp / "work"
        self.work.mkdir()
        self.w = fx.World(self.tmp, self.work)
        self.other = self.tmp / "other_v63.md"
        self.other.write_bytes(fx.V63_FILE.read_bytes() + b"\n")
        self.n = 0

    def cfg_file(self, config):
        self.n += 1
        path = self.tmp / ("cfg_%d.json" % self.n)
        path.write_bytes(canonical(config))
        return fx.pin(path)

    def generated(self, config):
        files = prep.build(config)
        spec = jl(files["task/task_spec.json"])
        requests = {run["run_id"]: jl(files["task/request_%s.json" % run["run_id"]]) for run in spec["runs"]}
        return files, spec, requests

    def edet_config(self, **kw):
        self.w.register_qb()
        roles = {r["role"]: r["run_id"] for r in self.w.plan["segments"]["Edet_Qb"]["rows"]}
        pair = [roles["edet_pair_a"], roles["edet_pair_b"]]
        args = dict(seconds=16200, v63=None, max_parallel=2)
        args.update(kw)
        return self.w.config(90, "Edet_Qb", pair, **args)


class Prepare(Base):
    def test_q1(self):
        table = {}
        q1 = self.w.ids("Q1")
        files, spec, requests = self.generated(self.w.config(1, "Q1", q1))
        self.assertEqual({q["limits"]["seconds"] for q in requests.values()}, {36000})
        self.assertEqual({q["training"]["updates"] for q in requests.values()}, {38400})
        self.assertEqual(jl(files["PREPARE_MANIFEST.json"])["segment"], "Q1")
        table["Q1_36000_with_pin"] = "generated (6 requests at 36,000 s)"
        for name, kw in (("seconds_21600", dict(seconds=21600)), ("seconds_35999", dict(seconds=35999)),
                         ("seconds_36001", dict(seconds=36001)), ("no_pin", dict(v63=None)),
                         ("pin_other_bytes", dict(v63=fx.pin(self.other)))):
            with self.assertRaises(prep.PrepareError, msg=name) as caught:
                prep.build(self.w.config(1, "Q1", q1, **kw))
            table[name] = str(caught.exception)[:90]
        RESULTS["1_prepare_q1"] = table

    def test_edet(self):
        table = {}
        files, spec, requests = self.generated(self.edet_config())
        self.assertEqual({q["training"]["updates"] for q in requests.values()}, {er.EDET_UPDATES})
        table["Edet_16200_no_pin"] = "generated"
        for name, kw in (("edet_36000", dict(seconds=36000)), ("edet_with_pin", dict(v63=fx.pin(fx.V63_FILE))),
                         ("edet_36000_with_pin", dict(seconds=36000, v63=fx.pin(fx.V63_FILE)))):
            self.setUp()
            with self.assertRaises(prep.PrepareError, msg=name) as caught:
                prep.build(self.edet_config(**kw))
            table[name] = str(caught.exception)[:90]
        RESULTS["1_prepare_edet"] = table

    def test_rule_function(self):
        table = {}
        cfg = {"limits": {"seconds": 16200}, "v63": None}
        with self.assertRaises(prep.PrepareError):
            prep.cap_rule(dict(cfg), "Q1", [{"updates": 38400}, {"updates": 960}], er)
        table["mixed_updates"] = "refused"
        self.assertEqual(prep.cap_rule(dict(cfg), "Q1", [{"updates": 19200}], er), "GENERAL")
        with self.assertRaises(prep.PrepareError):
            prep.cap_rule({"limits": {"seconds": 36000}, "v63": None}, "Q1", [{"updates": 19200}], er)
        with self.assertRaises(prep.PrepareError):
            prep.cap_rule({"limits": {"seconds": 16200}, "v63": fx.pin(fx.V63_FILE)}, "Q1", [{"updates": 19200}], er)
        table["non_U_length_19200"] = "GENERAL: <= 21,600 and no pin; 36,000 or a pin refused"
        RESULTS["1_rule_function"] = table


class Common(Base):
    def check(self, config_pin, spec, requests):
        return c.v63_cap_rule(config_pin, spec, requests)

    def test_q1(self):
        table = {}
        config = self.w.config(1, "Q1", self.w.ids("Q1"))
        files, spec, requests = self.generated(config)
        cpin = self.cfg_file(config)
        self.check(cpin, spec, requests)
        table["generated_Q1"] = "accepted"

        def secs(value):
            return {rid: dict(q, limits=dict(q["limits"], seconds=value)) for rid, q in requests.items()}
        first = spec["runs"][0]["run_id"]
        q1c_row = self.w.ids("Q1c")[0]
        renamed_spec = copy.deepcopy(spec)
        renamed_spec["runs"][0]["run_id"] = q1c_row
        renamed_requests = dict(requests)
        renamed_requests[q1c_row] = renamed_requests.pop(first)
        cases = {"seconds_21600": (cpin, spec, secs(21600)),
                 "seconds_36001": (cpin, spec, secs(36001)),
                 "config_without_pin": (self.cfg_file(dict(config, v63=None)), spec, requests),
                 "pin_other_bytes": (self.cfg_file(dict(config, v63=fx.pin(self.other))), spec, requests),
                 "config_segment_differs": (self.cfg_file(dict(config, segment="Q1c")), spec, requests),
                 "row_of_another_segment": (cpin, renamed_spec, renamed_requests),
                 "spec_requests_differ": (cpin, spec, {k: v for k, v in list(requests.items())[1:]})}
        for name, args in cases.items():
            with self.assertRaises(ValueError, msg=name) as caught:
                self.check(*args)
            table[name] = str(caught.exception)[:90]
        RESULTS["2_common_q1"] = table

    def test_edet(self):
        table = {}
        config = self.edet_config()
        files, spec, requests = self.generated(config)
        cpin = self.cfg_file(config)
        self.check(cpin, spec, requests)
        table["generated_Edet"] = "accepted"
        at36 = {rid: dict(q, limits=dict(q["limits"], seconds=36000)) for rid, q in requests.items()}
        for name, args in (("edet_36000", (cpin, spec, at36)),
                           ("edet_with_pin", (self.cfg_file(dict(config, v63=fx.pin(fx.V63_FILE))), spec, requests))):
            with self.assertRaises(ValueError, msg=name) as caught:
                self.check(*args)
            table[name] = str(caught.exception)[:90]
        RESULTS["2_common_edet"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str,
                     ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
