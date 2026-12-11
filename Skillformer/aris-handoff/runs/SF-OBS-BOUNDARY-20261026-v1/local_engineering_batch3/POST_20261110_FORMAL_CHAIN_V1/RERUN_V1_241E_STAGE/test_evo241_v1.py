# -*- coding: utf-8 -*-
"""Remote v16 with the evo role copies on 241 (test only, suite `evo241`; 2026-11-12, derive_site241_v2).

Runs the Dispatch tests of test_supervisor15_remote16_v1 (suite sup15_241) with the role roots set to the evo copies
/mnt/evo/thsxw/skillformer_obs_boundary_v1_data/a4_roles_{d0,v0}_20261106_v1/{D0,V0}: test (a) is remote v16's real
detached launch with a stub stage (watchdog, supervisor, stage processes, terminal envelope), (b)/(c) bundle refusals.
Added refusals, each before any task-root write or spawn:
- (d) an evo root whose store name is not one of the two role stores;
- (e) the two evo roots swapped (D0 under the V0 store and V0 under the D0 store): not one of the two real pairs;
- (f) an evo root one level too deep (EVO/a4_roles_d0_20261106_v1/D0/inputs as a role root).
Reads the evo copies only (is_dir / resolve); writes only a4_tdr* roots in the work root, removed after.
usage: python -I -B test_evo241_v1.py
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_supervisor15_remote16_v1 as base  # noqa: E402

EVO = "/mnt/evo/thsxw/skillformer_obs_boundary_v1_data"
base.ROLES = [EVO + "/a4_roles_d0_20261106_v1/D0", EVO + "/a4_roles_v0_20261106_v1/V0"]
assert all(Path(p).is_dir() and Path(p).resolve() == Path(p) for p in base.ROLES), "evo role copies differ"


class EvoDispatch(base.Dispatch):
    def bad_roles(self, roles, label):
        good = self.make_bundle("e" + label)
        files = {p.name: base.digest(p.read_bytes()) for p in good.iterdir()}
        saved = base.ROLES
        base.ROLES = roles
        try:
            self.refused(good, files, "z" + label)
        finally:
            base.ROLES = saved
        base.RESULTS["evo_" + label] = "refused"

    def test_d_wrong_store_name_refused(self):
        self.bad_roles([EVO + "/a4_roles_x0_20261106_v1/D0", EVO + "/a4_roles_v0_20261106_v1/V0"], "d")

    def test_e_swapped_roots_refused(self):
        self.bad_roles([EVO + "/a4_roles_d0_20261106_v1/V0", EVO + "/a4_roles_v0_20261106_v1/D0"], "e")

    def test_f_too_deep_refused(self):
        self.bad_roles([EVO + "/a4_roles_d0_20261106_v1/D0/inputs", EVO + "/a4_roles_v0_20261106_v1/V0"], "f")


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(EvoDispatch)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({"results": base.RESULTS, "roles": base.ROLES, "failures": len(result.failures),
                      "errors": len(result.errors), "tests": result.testsRun}, sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() else 1)
