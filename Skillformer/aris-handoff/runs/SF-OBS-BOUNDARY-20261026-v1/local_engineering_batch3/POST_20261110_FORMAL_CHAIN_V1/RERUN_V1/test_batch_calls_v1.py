# -*- coding: utf-8 -*-
"""Amendment v5.2, RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7 and §3.8: batch authorization before every remote call, the
fixed call slots, and the exact code inventory. Suite `batchcalls`, light, run on the local host in the 241 profile
(its fixtures are the batch fixtures of test_batch_approval_v1: plans pin local files).

SSH counters: an injected tool stands for the unchanged probe or clock tool; each tool call is exactly one SSH call
(readonly_server_probe_v2 and clock241_v1 each make one connection, no retry). One case runs the real probe tool with
an injected SSH runner. The monitor and the executor are run with injected transports / process hooks and counted.
In the 243 profile only the refusal of batch calls is tested.
usage: python -I -B test_batch_calls_v1.py
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import threading
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402

SITE = c.SSH_ENDPOINT in c.BATCH_SITES
RESULTS = {}
INVENTORY_PROBE = r'''
import sys
from pathlib import Path
here = Path(sys.argv[1]).resolve()
compiled = set()
def hook(event, args):
    if event == "compile" and len(args) > 1 and isinstance(args[1], str):
        compiled.add(args[1])
sys.addaudithook(hook)
sys.path.insert(0, str(here))
import a4_action_common_v24 as c
for name in ("a4_action_gate_v24", "a4_action_runner_v24", "execute_delegated_action_v14", "prepare_rerun_v1",
             "amended_state_v1", "classify_attempt_v1", "coexistence_evidence_v2", "monitor_rerun_v1",
             "a4_detached_accept_v15", "readonly_server_probe_v2", "clock241_v1", "batch_call_v1"):
    __import__(name)
import classify_attempt_v1 as cl, clock241_v1 as ck
cl.chain_for(cl.READBACK_ORIGINAL)  # lazy: the original readback's chain
cl.chain_for("a4_dr_lraw1002")
import original_certification_v1  # lazy in classify/amended_state/common (amendment v5.4)
ck.load(ck.MEASURE, "_m", ck.PINNED_MEASURE_SHA)  # path-loaded: the clock measurement helper
c.load_exact(c.TRANSPORT_DIR / "first_d0_server_request_runner_v3.py", c.TRANSPORT_SHA, "_t")  # the runner's transport
c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA, "_w")  # the gate's policy writer
root = c.PROJECT.resolve()
files = {Path(m.__file__).resolve() for m in list(sys.modules.values()) if getattr(m, "__file__", None)}
files |= {Path(f).resolve() for f in compiled if not f.startswith("<")}
out = []
for f in files:
    try:
        out.append(f.relative_to(root).as_posix())
    except ValueError:
        pass
print("\n".join(sorted(out)))
'''
ORIGINAL_PROBE = r'''
import sys
from pathlib import Path
here = Path(sys.argv[1]).resolve()
compiled = set()
def hook(event, args):
    if event == "compile" and len(args) > 1 and isinstance(args[1], str):
        compiled.add(args[1])
sys.addaudithook(hook)
sys.path.insert(0, str(here))
import classify_attempt_v1 as cl  # the original-site process's namespace (RERUN_V1)
cl.chain_for(cl.READBACK_ORIGINAL)
import a4_detached_supervisor_v15, a4_remote_stage_v17r, stabilization_artifacts_v6  # its in-function imports
import original_certification_v1
root = here.parents[4].resolve()
files = {Path(m.__file__).resolve() for m in list(sys.modules.values()) if getattr(m, "__file__", None)}
files |= {Path(f).resolve() for f in compiled if not f.startswith("<")}
out = []
for f in files:
    try:
        out.append(f.relative_to(root).as_posix())
    except ValueError:
        pass
print("\n".join(sorted(out)))
'''


@unittest.skipIf(SITE, "243 profile only")
class Profile243(unittest.TestCase):
    def test_refused(self):
        with self.assertRaises(ValueError) as caught:
            c.code_closure()
        self.assertIn("241 site profile", str(caught.exception))
        with self.assertRaises(ValueError):
            c.check_batch_spec({"path": __file__, "sha256": c.sha(Path(__file__))})
        RESULTS["profile243"] = str(caught.exception)


@unittest.skipUnless(SITE, "241 profile only")
class Inventory(unittest.TestCase):
    """[R2-nb-1, R3-nb-1] the exact inventory against a fresh interpreter's imports and path loads."""
    def test_inventory(self):
        done = subprocess.run([sys.executable, "-I", "-B", "-c", INVENTORY_PROBE, str(HERE)], capture_output=True,
                              timeout=300)
        self.assertEqual(done.returncode, 0, done.stderr.decode("utf-8", "replace")[-2000:])
        loaded = set(done.stdout.decode().split())
        original = c.HERE.parent / "RERUN_V1"  # the original-site process's folder (classify --original-process)
        done2 = subprocess.run([sys.executable, "-I", "-B", "-c", ORIGINAL_PROBE, str(original)], capture_output=True,
                               timeout=300, cwd=str(original))
        self.assertEqual(done2.returncode, 0, done2.stderr.decode("utf-8", "replace")[-2000:])
        loaded |= set(done2.stdout.decode().split())
        listed = set(c.batch_inventory())
        python = {rel for rel in listed if rel.endswith(".py")}
        self.assertEqual(loaded, python, "loaded-not-listed %s; listed-not-loaded %s"
                         % (sorted(loaded - python), sorted(python - loaded)))
        self.assertEqual(sorted(listed - python), sorted([
            "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261103_D0B08_LOCAL_PREP_V1/"
            "D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md",
            "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/"
            "site_bin_nvidia-smi.txt"]))
        self.assertEqual(set(c.code_closure()), listed)
        RESULTS["inventory"] = {"python": len(python), "other": len(listed - python)}


@unittest.skipUnless(SITE, "241 profile only")
class Calls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import test_batch_approval_v1 as tba
        import batch_call_v1 as bc
        import execute_delegated_action_v14 as ex
        import monitor_rerun_v1 as monitor
        cls.tba, cls.bc, cls.ex, cls.monitor = tba, bc, ex, monitor
        tba.Batch.setUpClass()
        cls.fx = tba.Batch
        cls.tmp = cls.fx.tmp
        cls.ledger = cls.tmp / "calls"
        cls.valid = c.batch_valid_until(json.loads(cls.fx.spec_path.read_bytes()), cls.fx.approval)

    @classmethod
    def tearDownClass(cls):
        cls.fx.tearDownClass()

    def tool(self, kind, counter, *, code=0, raises=None):
        """An injected tool: one call = one SSH call; writes a record like the real tool."""
        folder = self.tmp / ("records_" + kind)

        def main(label):
            counter.append(label)
            if raises is not None:
                raise raises
            (folder / label).mkdir(parents=True, exist_ok=False)
            (folder / label / "RECORD.json").write_bytes(c.canonical({"label": label, "exit": code}))
            return code
        return main, (lambda label: folder / label / "RECORD.json")

    def call(self, kind, item, key, label, counter, *, at=None, ledger=None, **tool):
        times = at if isinstance(at, list) else [at or c.now()] * 2
        clock = iter(times)
        return self.bc.test_main(kind, self.tmp / item, key, label, root=ledger or self.ledger,
                                 tool=self.tool(kind, counter, **tool), now=lambda: next(clock))

    def refused(self, call, expect=None):
        with self.assertRaises((ValueError, OSError, KeyError)) as caught:
            call()
        if expect:
            self.assertIn(expect, str(caught.exception))
        return type(caught.exception).__name__ + ": " + str(caught.exception)[:90]

    # ------------------------------------------------------------------------------------- [R2-2] sequences
    def test_expired_zero_ssh(self):
        """An already expired batch: wrapper probe and clock, monitor and executor make no SSH call."""
        late = self.valid + timedelta(seconds=1)
        out, probes, clocks, pops, procs = {}, [], [], [], []
        ledger = self.tmp / "calls_expired"
        out["probe"] = self.refused(lambda: self.call("probe", "item2", "launch", "EXP_P", probes, at=late,
                                                      ledger=ledger), "past its validity")
        out["clock"] = self.refused(lambda: self.call("clock", "item2", "launch", "EXP_C", clocks, at=late,
                                                      ledger=ledger), "past its validity")
        self.assertFalse(ledger.exists() and any(ledger.rglob("CALL.json")))

        def popen(argv, **kwargs):
            pops.append(argv)
            raise OSError("no SSH in this test")
        with patch.object(self.monitor, "utcnow", lambda: late):
            out["monitor"] = self.refused(lambda: self.monitor.test_main(
                self.tmp / "item2", "EXPMON", policy_path=self.tmp / "no_policy.json",
                root=self.tmp / "monitors", popen=popen), "past its validity")

        def process(argv, **kwargs):
            procs.append(argv)
            raise OSError("no subprocess in this test")
        with patch.object(c, "now", lambda: late):
            code = self.ex.main("launch", str(self.fx.response["path"]), "EXP_P", "EXP_V", "EXP_C",
                                policy_path=self.tmp / "no_policy.json", process=process,
                                out_root=self.tmp / "exec", bindings=self.tmp / "item2",
                                probe_root=self.tmp / "records_probe", vpn_root=self.tmp / "vpn",
                                clock_root=self.tmp / "records_clock", calls_root=ledger)
        texts = [f.read_text(encoding="utf-8", errors="replace") for f in (self.tmp / "exec").rglob("*") if f.is_file()]
        self.assertTrue(any("past its validity" in x for x in texts), "the executor refused for another reason")
        out["executor"] = {"exit": code, "subprocesses": len(procs), "reason": "past its validity"}
        self.assertNotEqual(code, 0)
        self.assertEqual((len(probes), len(clocks), len(pops), len(procs)), (0, 0, 0, 0))
        RESULTS["expired_zero_ssh"] = out

    def test_expiry_between_probe_and_clock(self):
        probes, clocks = [], []
        ledger = self.tmp / "calls_between"
        self.assertEqual(self.call("probe", "item2", "readback1", "BTW_P", probes,
                                   at=self.valid - timedelta(seconds=600), ledger=ledger), 0)
        msg = self.refused(lambda: self.call("clock", "item2", "readback1", "BTW_C", clocks,
                                             at=self.valid - timedelta(seconds=60), ledger=ledger),
                           "does not cover this remote call")
        self.assertEqual((len(probes), len(clocks)), (1, 0))
        self.assertFalse((ledger / "a4_dr_lraw1003_r1" / "a1_clock").exists())
        RESULTS["expiry_between_probe_and_clock"] = msg

    def test_expiry_inside_wrapper(self):
        """Valid at the claim, not immediately before the call: called false, no SSH, the slot stays used."""
        clocks = []
        ledger = self.tmp / "calls_inside"
        times = [self.valid - timedelta(seconds=200), self.valid - timedelta(seconds=100)]
        msg = self.refused(lambda: self.call("clock", "item2", "readback2", "IN_C", clocks, at=times, ledger=ledger),
                           "does not cover this remote call")
        result = json.loads((ledger / "a4_dr_lraw1003_r2" / "a1_clock" / "RESULT.json").read_bytes())
        self.assertIs(result["called"], False)
        again = self.refused(lambda: self.call("clock", "item2", "readback2", "IN_C2", clocks, ledger=ledger))
        self.assertEqual(len(clocks), 0)
        RESULTS["expiry_inside_wrapper"] = {"first": msg, "again": again}

    def test_runner_revalidates(self):
        """The runner's validate_approval starts with check_rerun_approval at the current time (no `at`): past the
        batch validity it refuses before transport_once (the walk shows the accepted path reaching SSH)."""
        plan, sha = self._plan("item2", "LAUNCH_FINAL.json")
        member = json.loads((self.tmp / "item2" / "RERUN_APPROVAL.json").read_bytes())
        c.check_rerun_approval(member, plan, sha)
        with patch.object(c, "now", lambda: self.valid + timedelta(seconds=1)):
            msg = self.refused(lambda: c.check_rerun_approval(member, plan, sha), "past its validity")
        RESULTS["runner_revalidates"] = msg

    def _plan(self, item, name):
        path = self.tmp / item / name
        return c.load_plan({"path": str(path.resolve()), "sha256": c.sha(path)}), c.sha(path)

    def test_monitor_reserve(self):
        """Within 150 s of the end of validity the monitor refuses before its claim and SSH."""
        pops = []

        def popen(argv, **kwargs):
            pops.append(argv)
            raise OSError("no SSH in this test")
        with patch.object(self.monitor, "utcnow", lambda: self.valid - timedelta(seconds=100)):
            msg = self.refused(lambda: self.monitor.test_main(
                self.tmp / "item2", "RESMON", policy_path=self.tmp / "no_policy.json", root=self.tmp / "monitors2",
                popen=popen), "does not cover this remote call")
        self.assertEqual(len(pops), 0)
        RESULTS["monitor_reserve"] = msg

    # ------------------------------------------------------------------------------------- [R3-1] fixed slots
    def test_slots(self):
        out, probes, clocks = {}, [], []
        ledger = self.tmp / "calls_slots"
        self.assertEqual(self.call("probe", "item2", "launch", "S_P1", probes, ledger=ledger), 0)
        out["other_label"] = self.refused(lambda: self.call("probe", "item2", "launch", "S_P2", probes,
                                                            ledger=ledger))
        self.assertEqual(self.call("probe", "item2", "readback3", "S_F1", probes, ledger=ledger, code=2), 2)
        out["after_failed"] = self.refused(lambda: self.call("probe", "item2", "readback3", "S_F2", probes,
                                                             ledger=ledger))
        self.assertEqual(self.call("clock", "item2", "readback3", "S_T1", clocks, ledger=ledger,
                                   raises=subprocess.TimeoutExpired(["ssh"], 30)), 2)
        out["after_timeout"] = self.refused(lambda: self.call("clock", "item2", "readback3", "S_T2", clocks,
                                                              ledger=ledger))
        shutil.copytree(self.tmp / "item2", self.tmp / "item2_copy")
        out["copied_bindings"] = self.refused(lambda: self.call("probe", "item2_copy", "launch", "S_CP", probes,
                                                                ledger=ledger))
        self.assertEqual((len(probes), len(clocks)), (2, 1))
        # concurrent claims with different labels on a fresh slot: exactly one reaches SSH
        racers, codes = [], []
        gate = threading.Barrier(2)

        def race(label):
            gate.wait()
            try:
                codes.append(self.call("clock", "item2", "readback1", label, racers, ledger=ledger))
            except (OSError, ValueError) as exc:
                codes.append(type(exc).__name__)
        threads = [threading.Thread(target=race, args=(n,)) for n in ("S_R1", "S_R2")]
        for t in threads:
            t.start()
        for t in threads:
            t.join(60)
        self.assertEqual(len(racers), 1)
        self.assertEqual(sorted(map(str, codes)), ["0", "FileExistsError"])
        out["concurrent"] = codes
        # distinct actions keep their own slots (item 1: launch, readback1, upload; item 2's launch was used above)
        own = []
        for key in ("launch", "readback1", "upload"):
            self.assertEqual(self.call("probe", "item1", key, "S_O_" + key, own, ledger=ledger), 0)
        self.assertEqual(len(own), 3)
        out["own_slots"] = sorted(p.parent.name + "/" + p.name for p in ledger.glob("*/a1_*"))
        RESULTS["slots"] = out

    def test_crash_states(self):
        """A crash after the slot's exclusive creation: the slot without CALL.json, or with CALL.json and without
        RESULT.json. Both keep the allowance used (no second call reaches the tool) and the executor refuses them."""
        out, calls = {}, []
        ledger = self.tmp / "calls_crash"
        launch = self.ex.pin(self.tmp / "item1" / "LAUNCH_FINAL.json")
        rb2 = self.ex.pin(self.tmp / "item1" / "READBACK_R2_FINAL.json")
        (ledger / "a4_dr_lraw1002" / "a1_probe").mkdir(parents=True)  # crashed before CALL.json
        out["no_call_json_new_call"] = self.refused(lambda: self.call("probe", "item1", "launch", "CR_1", calls,
                                                                      ledger=ledger))
        out["no_call_json_executor"] = self.refused(lambda: self.bc.check_evidence(
            self.tmp / "item1", launch, "probe", "CR_1", ledger / "x.json", ledger))
        with patch.object(self.bc, "utcnow", c.now):  # crashed after CALL.json, before RESULT.json: tool raises
            def crash(label):
                raise KeyboardInterrupt("TEST: interrupted inside the tool")
            with self.assertRaises(KeyboardInterrupt):
                self.bc.test_main("clock", self.tmp / "item1", "readback2", "CR_2", root=ledger,
                                  tool=(crash, lambda lab: ledger / "none.json"))
        slot = ledger / "a4_dr_lraw1002_r2" / "a1_clock"
        self.assertTrue((slot / "CALL.json").is_file() and not (slot / "RESULT.json").exists())
        out["no_result_json_new_call"] = self.refused(lambda: self.call("clock", "item1", "readback2", "CR_3", calls,
                                                                        ledger=ledger))
        out["no_result_json_executor"] = self.refused(lambda: self.bc.check_evidence(
            self.tmp / "item1", rb2, "clock", "CR_2", ledger / "none.json", ledger))
        self.assertEqual(len(calls), 0)
        RESULTS["crash_states"] = out

    def test_ledger_not_redirectable(self):
        """Production: main() always uses BATCH_CALLS and the live policy; the executor on the live policy accepts
        only BATCH_CALLS; a test entry refuses BATCH_CALLS (and paths inside it) and the live policy."""
        import inspect
        src = inspect.getsource(self.bc.main)
        self.assertIn("root=CALLS", src)
        self.assertIn("policy_path=c.LIVE_POLICY", src)
        out = {}
        out["test_inside_production_ledger"] = self.refused(lambda: self.bc.test_main(
            "probe", self.tmp / "item2", "launch", "LR1", root=self.bc.CALLS / "sub", tool=self.tool("probe", [])),
            "production slot ledger")
        out["test_on_live_policy"] = self.refused(lambda: self.bc.test_main(
            "probe", self.tmp / "item2", "launch", "LR2", root=self.tmp / "calls_lr", tool=self.tool("probe", []),
            policy_path=c.LIVE_POLICY), "live policy")
        procs = []
        code = self.ex.main("launch", str(self.fx.response["path"]), "LRP", "LRV", "LRC", process=lambda *a, **k:
                            procs.append(a), out_root=self.tmp / "exec_lr", bindings=self.tmp / "item2",
                            calls_root=self.tmp / "calls_lr")
        texts = [f.read_text(encoding="utf-8", errors="replace") for f in (self.tmp / "exec_lr").rglob("*")
                 if f.is_file()]
        self.assertTrue(any("live policy accepts only" in x for x in texts))
        self.assertEqual((code != 0, len(procs)), (True, 0))
        out["executor_live_other_ledger"] = "refused before any subprocess"
        RESULTS["ledger_not_redirectable"] = out

    def test_real_probe_tool_once(self):
        """The real probe tool through the wrapper with an injected SSH runner: one SSH call, then the slot is used."""
        runs = []

        def runner(argv, **kwargs):
            runs.append(argv)
            return subprocess.CompletedProcess(argv, 0, b"", b"")
        import readonly_server_probe_v2 as probe_tool
        label = "TESTBC_%s" % c.digest(str(self.tmp).encode())[:8]
        ledger = self.tmp / "calls_real"
        tool = (lambda lab: probe_tool.main(lab, runner=runner), lambda lab: self.ex.PROBES / lab / "PROBE.json")
        try:
            code = self.bc.test_main("probe", self.tmp / "item1", "readback2", label, root=ledger, tool=tool)
            again = self.refused(lambda: self.bc.test_main("probe", self.tmp / "item1", "readback2", label + "b",
                                                           root=ledger, tool=tool))
            result = json.loads((ledger / "a4_dr_lraw1002_r2" / "a1_probe" / "RESULT.json").read_bytes())
        finally:
            shutil.rmtree(self.ex.PROBES / label, ignore_errors=True)
            shutil.rmtree(self.ex.PROBES / (label + "b"), ignore_errors=True)
        self.assertEqual((code, len(runs)), (0, 1))
        self.assertEqual(result["called"], True)
        RESULTS["real_probe_tool_once"] = {"ssh_calls": len(runs), "again": again}

    def test_production_guards(self):
        out = {}
        out["test_on_production_ledger"] = self.refused(lambda: self.bc.test_main(
            "probe", self.tmp / "item2", "launch", "PG1", root=self.bc.CALLS, tool=self.tool("probe", [])),
            "production slot ledger")
        import readonly_server_probe_v2 as probe_tool
        out["real_tool_on_test_ledger"] = self.refused(lambda: self.bc.test_main(
            "probe", self.tmp / "item2", "launch", "PG2", root=self.tmp / "calls_pg",
            tool=(probe_tool.main, lambda lab: Path(lab))), "injected tool")
        RESULTS["production_guards"] = out

    def test_executor_evidence(self):
        """check_evidence: accepted for the slot's own call; refused for another label, member path, plan, record,
        and for a probe made outside the wrapper (no slot)."""
        out, probes = {}, []
        ledger = self.tmp / "calls_ev"
        self.assertEqual(self.call("probe", "item1", "launch", "EV_P", probes, ledger=ledger), 0)
        launch = self.ex.pin(self.tmp / "item1" / "LAUNCH_FINAL.json")
        record = self.tmp / "records_probe" / "EV_P" / "RECORD.json"
        self.bc.check_evidence(self.tmp / "item1", launch, "probe", "EV_P", record, ledger)
        out["other_label"] = self.refused(lambda: self.bc.check_evidence(
            self.tmp / "item1", launch, "probe", "EV_X", record, ledger), "another label")
        shutil.copytree(self.tmp / "item1", self.tmp / "item1_moved")
        out["relocated_member"] = self.refused(lambda: self.bc.check_evidence(
            self.tmp / "item1_moved", launch, "probe", "EV_P", record, ledger), "another label, member")
        rb1 = self.ex.pin(self.tmp / "item1" / "READBACK_R1_FINAL.json")
        out["no_slot_for_this_action"] = self.refused(lambda: self.bc.check_evidence(
            self.tmp / "item1", rb1, "probe", "EV_P", record, ledger))
        other = self.tmp / "records_probe" / "EV_P" / "OTHER.json"
        other.write_bytes(b"{}")
        out["other_record"] = self.refused(lambda: self.bc.check_evidence(
            self.tmp / "item1", launch, "probe", "EV_P", other, ledger), "no completed call")
        RESULTS["executor_evidence"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"results": RESULTS, "failures": len(program.result.failures),
                      "errors": len(program.result.errors), "tests": program.result.testsRun}, sort_keys=True,
                     ensure_ascii=False, default=str))
    raise SystemExit(0 if program.result.wasSuccessful() else 1)
