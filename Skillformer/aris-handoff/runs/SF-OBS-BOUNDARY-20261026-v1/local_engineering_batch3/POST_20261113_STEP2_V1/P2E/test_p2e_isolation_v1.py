# -*- coding: utf-8 -*-
"""Package 2e fresh-process isolation (server, CPU). Suite `p2eiso`. PACKAGE2E_RUNCAP_DESIGN_V2.md section 4 test 8
(round 1 B2; carry-forward item 1).

Each check runs in a NEW python -I -B process whose sys.path holds only the chain folder (the chain's own common sets
up the rest), so nothing of chain s2e can be preloaded:
- s2ec: gate, runner, executor, bindings, both acceptors and common import; every chain module (a4_action_*,
  a4_detached_*, accept_evidence_*, bindings_*, execute_delegated_action_*, prepare_step2_*) resolves inside CHAIN_S2EC
  or P2E, none inside CHAIN_S2E; supervisor v17 and remote v18 are the byte-identical copies (SHA equal to chain s2e's);
- the server bundle {name: sha256} map (common.bundle_files) and the runner's payload SOURCES for supervisor v17 and
  remote v18 are equal, by content SHA, to chain s2e's, computed in its own fresh process;
- the bindings and executor command lines start and print their usage (no arguments) from the chain folder;
- chain s2e itself still imports and reports its own folder (unchanged).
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
suffix = sys.argv[2]
sys.path.insert(0, str(chain))
names = {"c": "a4_action_common_v26" + suffix, "gate": "a4_action_gate_v26" + suffix,
         "runner": "a4_action_runner_v26" + suffix, "bindings": "bindings_s2_v2" + suffix,
         "acc": "a4_detached_accept_v17" + suffix, "acc_ev": "accept_evidence_v2" + suffix,
         "ex": "execute_delegated_action_v16" + suffix}
mods = {k: __import__(v) for k, v in names.items()}
__import__("prepare_step2_v2" + suffix)  # the chain's preparation tool, as common.prepared imports it
import a4_detached_supervisor_v17 as sup, a4_detached_remote_v18 as rem
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
own = set(names.values()) | {"a4_detached_supervisor_v17", "a4_detached_remote_v18", "prepare_step2_v2" + suffix}
where, shared = {}, {}
for name, m in sorted(sys.modules.items()):
    f = getattr(m, "__file__", None)
    if not f:
        continue
    if name in own:
        where[name] = str(Path(f).resolve().parent.name)
    elif name.startswith(("a4_action_", "a4_detached_", "accept_evidence_", "bindings_s2_", "execute_delegated_action_",
                          "prepare_step2_")):
        shared[name] = [str(Path(f).resolve()), sha(f)]  # shared helpers: must be the same files as chain s2e's
c = mods["c"]
fix = chain.parent / "FIXTURES_P2" / "TEMPLATE_LAUNCH_qout1001.json"  # the byte-identical template copy (as life2b)
c.TEMPLATE_LAUNCH = {"path": str(fix), "sha256": c.TEMPLATE_LAUNCH["sha256"]}
bundle ={k: v["sha256"] for k, v in sorted(c.bundle_files().items())}
sources = {k: sha(v) for k, v in mods["runner"].SOURCES.items() if k in ("a4_detached_supervisor_v17", "a4_detached_remote_v18")}
print(json.dumps({"where": where, "shared": shared, "bundle_sha": hashlib.sha256(json.dumps(bundle, sort_keys=True).encode()).hexdigest(),
                  "bundle_n": len(bundle), "sources": sources, "sup": sha(sup.__file__), "rem": sha(rem.__file__),
                  "sup_dir": Path(sup.__file__).resolve().parent.name, "s2e_loaded": sorted(
                      n for n, d in where.items() if d == "CHAIN_S2E")}))
'''


def fresh(chain, suffix):
    out = subprocess.run([sys.executable, "-I", "-B", "-c", PROBE, str(chain), suffix], capture_output=True,
                         timeout=600, cwd="/tmp" if Path("/tmp").is_dir() else None)
    assert out.returncode == 0, out.stderr.decode("utf-8", "replace")[-3000:]
    return json.loads(out.stdout.decode().strip().splitlines()[-1])


class Isolation(unittest.TestCase):
    def test_fresh_processes(self):
        s2ec = fresh(STEP2 / "CHAIN_S2EC", "c")
        s2e = fresh(STEP2 / "CHAIN_S2E", "")
        allowed = {"CHAIN_S2EC", "P2E"}
        bad = {n: d for n, d in s2ec["where"].items() if d not in allowed}
        self.assertEqual(s2ec["s2e_loaded"], [])
        self.assertEqual(bad, {}, bad)
        self.assertEqual(len(s2ec["where"]), 10)  # 7 derived + supervisor + remote + prepare_step2_v2c
        self.assertEqual(s2ec["shared"], s2e["shared"])  # the shared helpers are the same files in both chains
        self.assertEqual(s2ec["sup_dir"], "CHAIN_S2EC")
        self.assertEqual((s2ec["sup"], s2ec["rem"]), (s2e["sup"], s2e["rem"]))
        self.assertEqual((s2ec["bundle_sha"], s2ec["bundle_n"]), (s2e["bundle_sha"], s2e["bundle_n"]))
        self.assertEqual(s2ec["sources"], s2e["sources"])
        self.assertEqual(s2e["sup_dir"], "CHAIN_S2E")
        clis = {}
        for script in ("bindings_s2_v2c.py", "execute_delegated_action_v16c.py"):
            out = subprocess.run([sys.executable, "-I", "-B", str(STEP2 / "CHAIN_S2EC" / script)], capture_output=True,
                                 timeout=600)
            text = (out.stdout + out.stderr).decode("utf-8", "replace")
            self.assertIn("usage", text.lower(), script)
            self.assertNotIn("Traceback", text, script)
            clis[script] = "usage printed (exit %d)" % out.returncode
        RESULTS["isolation"] = {"s2ec_modules": s2ec["where"], "shared_helpers_equal": sorted(s2ec["shared"]),
                                "bundle_equal": True, "bundle_files": s2ec["bundle_n"],
                                "payload_sources_equal": True, "clis": clis}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
