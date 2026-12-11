# -*- coding: utf-8 -*-
"""241 site profile checks (runs in RERUN_V1_241 on the 241 server). Suite `site241`.

- every site module resolves to this folder and carries the 241 constants (WORK, host, transport SHA);
- `original()` holds no 243 path, and `site_rebase` changes nothing outside the original WORK;
- the expected bundle replaces exactly supervisor v14, stage v17 and wire (241 bytes);
- the runner's launch command pins GPU0 by UUID and puts the shim first on PATH; readbacks get no GPU;
- the probe command checks the shim's SHA and names GPU0 for both queries; the installed shim has those bytes and
  `nvidia-smi` through it lists exactly one GPU (this server, read-only);
- coexistence: CL125 rows are the other mainline's job `task_CL125_formal_s20261007` with GPU-work evidence; a CL125
  reply record covers it, a CL107-shaped pair does not; our own target tree is recognised with this WORK.
usage: python -I -B test_site241_v1.py
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402
import a4_action_runner_v24 as runner  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402
import readonly_server_probe_v2 as probe  # noqa: E402

RESULTS = {}
SITE_WORK = "/home/thsxw/skillformer_obs_boundary_v1"
CL125 = ("/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B "
         "/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/train_entry.py --mode train --config "
         "/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/configs/x.json")


class Site(unittest.TestCase):
    def test_modules_and_constants(self):
        import a4_action_wire_v3 as wire
        import first_d0_server_request_runner_v3 as transport
        import a4_action_common_v23 as v23
        for module in (wire, transport, probe):
            self.assertEqual(Path(module.__file__).resolve().parent, HERE, module.__name__)
        self.assertEqual((c.WORK, v23.WORK, wire.WORK), (SITE_WORK,) * 3)
        self.assertEqual(transport.HOST, "thsxw@10.4.42.241")
        self.assertEqual(hashlib.sha256((HERE / "first_d0_server_request_runner_v3.py").read_bytes()).hexdigest(),
                         c.TRANSPORT_SHA)
        RESULTS["constants"] = "ok"

    def test_rebase(self):
        if not Path(c.ORIGINAL_LAUNCH_PLAN["path"]).is_file():  # the original plans live only on the local host
            RESULTS["rebase"] = "local-only: checked by smoke241 on the local host"
            return
        launch, upload = c.original()
        blob = json.dumps([launch, upload])
        self.assertEqual(blob.count("/mnt/disk1"), 0)
        self.assertEqual(c.site_rebase({"a": "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/x", "b": "/mnt/disk1/other",
                                        "c": [1, "D:\\local"]}),
                         {"a": SITE_WORK + "/x", "b": "/mnt/disk1/other", "c": [1, "D:\\local"]})
        RESULTS["rebase"] = "ok"

    def test_bundle(self):
        if not Path(c.ORIGINAL_LAUNCH_PLAN["path"]).is_file():  # the original plans live only on the local host
            RESULTS["bundle"] = "local-only: checked by smoke241 on the local host"
            return
        shas = c.expected_bundle_shas()
        self.assertEqual(len(shas), 43)
        self.assertEqual(shas["a4_action_wire_v3.py"],
                         hashlib.sha256((HERE / "a4_action_wire_v3.py").read_bytes()).hexdigest())
        self.assertNotIn("a4_detached_supervisor_v14.py", shas)
        self.assertNotIn("a4_remote_stage_v17.py", shas)
        RESULTS["bundle"] = "ok"

    def test_runner_command(self):
        launch = runner.command({"action": "task-launch", "limits": {"action_seconds": 72720, "gate_overhead_seconds": 60,
                                                                     "output_bytes": 1, "return_bytes": 1}})
        readback = runner.command({"action": "task-readback", "limits": {"action_seconds": 1800, "gate_overhead_seconds": 60,
                                                                         "output_bytes": 1, "return_bytes": 1}})
        self.assertIn("CUDA_VISIBLE_DEVICES=" + c.GPU0_UUID, launch)
        self.assertIn("PATH=" + SITE_WORK + "/site_bin:/usr/bin:/bin", launch)
        self.assertIn(" CUDA_VISIBLE_DEVICES= ", readback)
        self.assertEqual(runner.SOURCES["a4_action_wire_v3"], HERE / "a4_action_wire_v3.py")
        RESULTS["runner_command"] = "ok"

    def test_probe_and_shim(self):
        shim = (HERE / "site_bin_nvidia-smi.txt").read_bytes()
        self.assertIn(hashlib.sha256(shim).hexdigest(), probe.COMMANDS)
        self.assertEqual(probe.COMMANDS.count("-i " + c.GPU0_UUID), 2)
        installed = Path(SITE_WORK) / "site_bin" / "nvidia-smi"
        self.assertEqual(installed.read_bytes(), shim)
        self.assertTrue(os.access(installed, os.X_OK))
        out = subprocess.run([str(installed), "--query-gpu=uuid", "--format=csv,noheader"], capture_output=True,
                             text=True, timeout=20).stdout.split()
        self.assertEqual(out, [c.GPU0_UUID])
        RESULTS["probe_shim"] = {"gpus_via_shim": out}

    def test_coexistence(self):
        procs = coexist.classify([{"pid": 7, "ppid": 1, "comm": "python", "args": CL125}], [])
        self.assertEqual((procs[0]["job"], procs[0]["gpu_work"]), ("task_CL125_formal_s20261007", True))
        reply = "不用问CL125了，我直接回答同意".encode("utf-8")  # the user's verbatim answer
        decision = c.canonical({"schema": coexist.RECORD_SCHEMA, "job_key": "task_CL125_formal_s20261007",
                                "other_mainline_reply_sha256": coexist.sha(reply)})
        coexist.check_record("task_CL125_formal_s20261007", decision, reply)
        self.assertTrue(coexist.check_coverage(procs, {"task_CL125_formal_s20261007"}, True))
        with self.assertRaises(ValueError):
            coexist.check_coverage(procs, set(), True)
        identity = c.task_entry_identity("a4_dr_lraw1001")
        py, b = SITE_WORK + "/env/sf_server_cu128/bin/python", SITE_WORK + "/a4_dr_bundle"
        rows = [{"pid": 10, "ppid": 1, "sid": 10, "args": "%s -I -B %s/a4_detached_supervisor_v15.py watchdog %s %s"
                 % (py, b, identity["task_root"], "6" * 64)}]
        self.assertEqual(c.target_tree(rows, identity, "5" * 64, None), {10})
        RESULTS["coexistence"] = "ok"


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True,
                     ensure_ascii=False))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
