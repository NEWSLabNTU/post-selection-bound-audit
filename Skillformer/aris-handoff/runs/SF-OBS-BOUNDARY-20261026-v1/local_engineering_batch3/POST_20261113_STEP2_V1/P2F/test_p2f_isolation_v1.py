# -*- coding: utf-8 -*-
"""Package 2f fresh-process isolation (server, CPU). Suite `p2fiso`. PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 4
test T6 (as p2eiso for 2e).

Each check runs in a NEW python -I -B process whose sys.path holds only the chain folder:
- s2ef: gate, runner, executor, bindings, both acceptors, common and remote v18f import; every chain module resolves
  inside CHAIN_S2EF or P2E (prepare v2c), none inside CHAIN_S2EC or CHAIN_S2E; supervisor v17 is the byte-identical
  copy; attempt_ledger_v2f resolves inside P2F;
- the server bundle {name: sha256} map (common.bundle_files) equals chain s2ec's (the bundle is unchanged by 2f);
- the runner payload SOURCES equal chain s2ec's except a4_detached_remote_v18 -> a4_detached_remote_v18f (same position);
- chain_pins of s2ef name remote v18f, attempt_ledger_v2f and finish_proven_withdraw_v1 and not remote v18;
- the bindings and executor command lines start and print their usage from the chain folder;
- chain s2ec still imports from its own folder (unchanged).
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
RESULTS = {}

PROBE = r'''
import hashlib, json, sys
from pathlib import Path
chain = Path(sys.argv[1]).resolve()
suffix, remote = sys.argv[2], sys.argv[3]
sys.path.insert(0, str(chain))
names = {"c": "a4_action_common_v26" + suffix, "gate": "a4_action_gate_v26" + suffix,
         "runner": "a4_action_runner_v26" + suffix, "bindings": "bindings_s2_v2" + suffix,
         "acc": "a4_detached_accept_v17" + suffix, "acc_ev": "accept_evidence_v2" + suffix,
         "ex": "execute_delegated_action_v16" + suffix}
mods = {k: __import__(v) for k, v in names.items()}
__import__("prepare_step2_v2c")
sup = __import__("a4_detached_supervisor_v17")
rem = __import__(remote)
ledger_f = None
if suffix == "f":
    ledger_f = str(Path(__import__("attempt_ledger_v2f").__file__).resolve().parent.name)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
own = set(names.values()) | {"a4_detached_supervisor_v17", remote, "prepare_step2_v2c"}
where, shared = {}, {}
for name, m in sorted(sys.modules.items()):
    f = getattr(m, "__file__", None)
    if not f:
        continue
    if name in own:
        where[name] = str(Path(f).resolve().parent.name)
    elif name.startswith(("a4_action_", "a4_detached_", "accept_evidence_", "bindings_s2_", "execute_delegated_action_",
                          "prepare_step2_")):
        shared[name] = [str(Path(f).resolve()), sha(f)]
c = mods["c"]
fix = chain.parent / "FIXTURES_P2" / "TEMPLATE_LAUNCH_qout1001.json"
c.TEMPLATE_LAUNCH = {"path": str(fix), "sha256": c.TEMPLATE_LAUNCH["sha256"]}
bundle = {k: v["sha256"] for k, v in sorted(c.bundle_files().items())}
sources = [[k, sha(v)] for k, v in mods["runner"].SOURCES.items()]
pins = sorted(c.chain_pins())
print(json.dumps({"where": where, "shared": shared, "bundle_sha": hashlib.sha256(json.dumps(bundle, sort_keys=True).encode()).hexdigest(),
                  "bundle_n": len(bundle), "sources": sources, "sup": sha(sup.__file__), "sup_dir": Path(sup.__file__).resolve().parent.name,
                  "pins": pins, "ledger_f": ledger_f, "extra": sorted(getattr(rem, "EXTRA_CONTROLS", [])),
                  "common_extra": sorted(c.EXTRA_CONTROLS)}))
'''


def fresh(chain, suffix, remote):
    out = subprocess.run([sys.executable, "-I", "-B", "-c", PROBE, str(chain), suffix, remote], capture_output=True,
                         timeout=600, cwd="/tmp" if Path("/tmp").is_dir() else None)
    assert out.returncode == 0, out.stderr.decode("utf-8", "replace")[-3000:]
    return json.loads(out.stdout.decode().strip().splitlines()[-1])


class Isolation(unittest.TestCase):
    def test_fresh_processes(self):
        s2ef = fresh(STEP2 / "CHAIN_S2EF", "f", "a4_detached_remote_v18f")
        s2ec = fresh(STEP2 / "CHAIN_S2EC", "c", "a4_detached_remote_v18")
        bad = {n: d for n, d in s2ef["where"].items() if d not in {"CHAIN_S2EF", "P2E"}}
        self.assertEqual(bad, {}, bad)
        self.assertEqual(len(s2ef["where"]), 10)  # 7 derived + supervisor + remote v18f + prepare_step2_v2c
        self.assertEqual(s2ef["ledger_f"], "P2F")
        self.assertEqual(s2ef["shared"], s2ec["shared"])
        self.assertEqual((s2ef["sup"], s2ef["sup_dir"]), (s2ec["sup"], "CHAIN_S2EF"))
        self.assertEqual((s2ef["bundle_sha"], s2ef["bundle_n"]), (s2ec["bundle_sha"], s2ec["bundle_n"]))
        renamed = [["a4_detached_remote_v18f" if k == "a4_detached_remote_v18" else k, v] for k, v in s2ec["sources"]]
        self.assertEqual([k for k, _ in s2ef["sources"]], [k for k, _ in renamed])
        differ = [k for (k, v), (_, w) in zip(s2ef["sources"], renamed) if v != w]
        self.assertEqual(differ, ["a4_detached_remote_v18f"])
        self.assertTrue({"a4_detached_remote_v18f.py", "attempt_ledger_v2f.py", "finish_proven_withdraw_v1.py"}
                        <= set(s2ef["pins"]))
        self.assertNotIn("a4_detached_remote_v18.py", s2ef["pins"])
        self.assertEqual(s2ef["extra"], s2ef["common_extra"])
        self.assertEqual(s2ec["sup_dir"], "CHAIN_S2EC")
        clis = {}
        for script in ("bindings_s2_v2f.py", "execute_delegated_action_v16f.py"):
            out = subprocess.run([sys.executable, "-I", "-B", str(STEP2 / "CHAIN_S2EF" / script)], capture_output=True,
                                 timeout=600)
            text = (out.stdout + out.stderr).decode("utf-8", "replace")
            self.assertIn("usage", text.lower(), script)
            self.assertNotIn("Traceback", text, script)
            clis[script] = "usage printed (exit %d)" % out.returncode
        RESULTS["isolation"] = {"s2ef_modules": s2ef["where"], "ledger_v2f": s2ef["ledger_f"],
                                "shared_helpers_equal": sorted(s2ef["shared"]), "bundle_equal": True,
                                "bundle_files": s2ef["bundle_n"], "sources_only_remote_differs": True,
                                "extra_controls_equal": s2ef["extra"], "clis": clis}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
