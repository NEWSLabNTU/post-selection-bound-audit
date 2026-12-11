# -*- coding: utf-8 -*-
"""prepare_step2_v1 (package 2a, design V2 sections 3.1, 3.5) on the 241 test copy (server, CPU). Suite `prep1`.

- Determinism: two builds from the same config give identical bytes (every file and the manifest).
- Serial calibration (design test 9): a config with max_parallel 2 is refused; no authorization carries the E-det flag.
- The REAL stage v19 check_batch, in a subprocess with the generated bundle as module_root (the way the server runs
  it), accepts the generated spec: all six runs pass entry v2 / boundary v17 common_gate (canonical request, policy
  binding, recorder block, plan row) and the A4 native plan gate. The bundle is assembled in a temporary WORK root
  from the uploaded reviewed closure and, read-only, from our deployed rerun bundle on 241 (shared controls, model
  sources, the 241 wire copy), each copied only when its SHA equals the pin.
- Continuation (design test 1 with prepare): after register, one row with a NEVER_STARTED attempt (ledger) gives a
  continuation batch of that row only with k = 2, a continuation record holding the ledger's current history
  byte-identically, and check_batch (incl. stage v19 check_continuation) accepts it; a row with an OPEN last attempt
  is refused; a second register is refused.
"""
from __future__ import annotations

import copy
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
P1 = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(P1)]
import s2_paths_v1  # noqa: E402  (closure folders; pinned bytes checked)

import a4_remote_stage_v19 as stage  # noqa: E402
import attempt_ledger_v1 as L  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import prepare_step2_v1 as prep  # noqa: E402

FIX = HERE / "FIXTURES_P2"
DEPLOYED = Path(json.loads((FIX / "task_spec.json").read_bytes())["module_root"])  # our deployed rerun bundle on 241
EXCERPT = P1 / "SERVER_FIXTURES_S2" / er.CALIBRATION_EXCERPT_NAME
RESULTS = {}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    return {"path": str(path), "sha256": sha(Path(path).read_bytes())}


def config(work, entry, max_parallel=1, continuation=None):
    expiry = (datetime.now(timezone.utc) + timedelta(hours=40)).replace(microsecond=0)
    return {"schema": prep.CONFIG_SCHEMA, "purpose": prep.PURPOSE,
            "template": {"request": pin(FIX / "request_qout1001.json"), "policy": pin(FIX / "policy_qout1001.json"),
                         "task": pin(FIX / "task_spec.json")},
            "work_root": str(work), "entry": entry,
            "limits": {"seconds": 16200, "output_bytes": 536313856, "gpu_memory_cap_mib": 8192},
            "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5,
            "max_parallel": max_parallel, "continuation": continuation, "excerpt": pin(EXCERPT)}


def closure_source(name, expected):
    for folder in s2_paths_v1.FOLDERS + (FIX, DEPLOYED):
        path = Path(folder) / name
        if path.is_file() and sha(path.read_bytes()) == expected:
            return path
    raise AssertionError("no source with the pinned bytes for " + name)


def assemble(files, work, entry):
    """Write the generated files under the WORK root and complete the bundle from pinned sources."""
    base = Path(work) / entry
    for rel, raw in files.items():
        if rel.startswith("task/") or rel.startswith("plan/"):
            path = (base / rel[5:]) if rel.startswith("task/") else (Path(work) / prep.PLAN_DIR / rel[5:])
            if path.exists():  # the shared plan folder: a later batch must find identical bytes
                assert path.read_bytes() == raw, rel
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
    bundle = Path(str(base) + "_bundle")
    bundle.mkdir(parents=True, exist_ok=True)
    for name, expected in stage.REVIEWED.items():
        shutil.copyfile(closure_source(name, expected), bundle / name)
    shutil.copyfile(P1 / "a4_remote_stage_v19.py", bundle / "a4_remote_stage_v19.py")
    spec = json.loads(files["task/task_spec.json"])
    request = json.loads(files["task/request_%s.json" % spec["runs"][0]["run_id"]])
    for item in list(spec["shared"].values()) + list(request["model_sources"].values()) + [spec["plan"]]:
        target = Path(item["path"])
        if not target.exists():
            source = DEPLOYED / target.name
            assert sha(source.read_bytes()) == item["sha256"], target.name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    return bundle


CHECK = r"""
import json, sys
bundle = sys.argv[1]
sys.path[:0] = [bundle]
import a4_remote_stage_v19 as stage
spec = json.loads(open(sys.argv[2] + "/task_spec.json", "rb").read())
info = stage.check_batch(spec)
print(json.dumps({"purpose": info["purpose"], "segment": info["segment"], "cap": info["cap"],
                  "runs": sorted(info["identities"]), "continuation_sha256": info["continuation_sha256"],
                  "attempts": sorted(v["attempt_id"] for v in info["identities"].values())}))
"""


def real_check(bundle):
    proc = subprocess.run([sys.executable, "-I", "-B", "-c", CHECK, str(bundle), str(bundle)[:-len("_bundle")]],
                          capture_output=True, text=True,
                          timeout=600)
    if proc.returncode != 0:
        raise AssertionError("stage v19 check_batch refused:\n" + proc.stderr[-4000:])
    return json.loads(proc.stdout.strip().splitlines()[-1])


class Prepare(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.work = self.tmp / "work"
        self.work.mkdir()
        # learn the plan's first 8 hex from the refusal of a placeholder entry
        try:
            prep.build(config(self.work, "a4_s2u_00000000_b1"))
            self.fail("an entry without the plan prefix must be refused")
        except prep.PrepareError as exc:
            self.assertIn("plan's first 8 hex", str(exc))
            self.plan8 = str(exc).rsplit(": ", 1)[1]
        self.entry = "a4_s2u_%s_b1" % self.plan8

    def test_determinism_and_serial(self):
        a = prep.build(config(self.work, self.entry))
        b = prep.build(config(self.work, self.entry))
        self.assertEqual(a, b)
        with self.assertRaises(prep.PrepareError):
            prep.build(config(self.work, self.entry, max_parallel=2))
        spec = json.loads(a["task/task_spec.json"])
        self.assertEqual(spec["max_parallel"], 1)
        for rel, raw in a.items():
            if rel.startswith("task/policy_"):
                self.assertNotIn("edet_pair_parallel_authorized", json.loads(raw)["calibration_pilot"])
        RESULTS["determinism"] = {"files": len(a), "manifest": sha(a["PREPARE_MANIFEST.json"])}

    def test_real_check_first_batch(self):
        files = prep.build(config(self.work, self.entry))
        bundle = assemble(files, self.work, self.entry)
        got = real_check(bundle)
        self.assertEqual((got["purpose"], got["segment"], got["continuation_sha256"]),
                         (stage.PURPOSE_UCAL, er.CALIBRATION_SEGMENT, None))
        self.assertEqual(len(got["runs"]), 6)
        self.assertTrue(all(a.startswith("s2_k1_") for a in got["attempts"]))
        RESULTS["check_first"] = got

    def test_continuation(self):
        out = self.tmp / "prep1"
        files = prep.build(config(self.work, self.entry))
        prep.write(files, out)
        ledger_root = self.tmp / "ledger"
        prep.register(out, ledger_root)
        with self.assertRaises(L.LedgerError):
            prep.register(out, ledger_root)
        plan = json.loads(files["plan/ucal_plan.json"])
        led = L.Ledger(ledger_root, er.PLAN_SCHEMA_UCAL, sha(files["plan/ucal_plan.json"]), er.CALIBRATION_SEGMENT,
                       er.CALIBRATION_ATTENTION, None)
        rows = {r["run_id"]: r for r in plan["rows"]}
        paused, open_row = rows["ucal_raw_1002"], rows["ucal_out_1003"]
        for row, status in ((paused, "NOT_STARTED_PAUSED"), (open_row, "UNKNOWN")):
            aid = "s2_k1_" + row["run_id"]
            led.register_launch(row, aid, json.loads(files["PREPARE_MANIFEST.json"])["files"][
                "task/request_%s.json" % row["run_id"]], "launch_b1", "d" * 64)
            led.stage1(row, aid, {"status": status, "readback_entry": "rb_b1", "summary_sha256": "a" * 64},
                       "rb_b1", "e" * 64)
        entry2 = "a4_s2u_%s_b2" % self.plan8
        cont = {"ledger_root": str(ledger_root), "rows": ["ucal_out_1003"], "rulings": None}
        with self.assertRaises(prep.PrepareError):  # UNKNOWN last attempt: not launchable
            prep.build(config(self.work, entry2, continuation=cont))
        cont["rows"] = ["ucal_raw_1002"]
        files2 = prep.build(config(self.work, entry2, continuation=cont))
        spec = json.loads(files2["task/task_spec.json"])
        self.assertEqual([r["run_id"] for r in spec["runs"]], ["ucal_raw_1002"])
        record = json.loads(files2["task/continuation.json"])
        raw, digest, _ = L.current_history_bytes(led, paused)
        self.assertEqual(json.dumps(record["histories"]["ucal_raw_1002"], sort_keys=True),
                         json.dumps(json.loads(raw), sort_keys=True))
        cover = json.loads(files2["local/CONTINUATION_COVER.json"])
        self.assertEqual(cover["rows"]["ucal_raw_1002"]["history_sha256"], digest)
        bundle = assemble(files2, self.work, entry2)
        got = real_check(bundle)
        self.assertEqual(got["attempts"], ["s2_k2_ucal_raw_1002"])
        self.assertEqual(got["continuation_sha256"], sha(files2["task/continuation.json"]))
        RESULTS["continuation"] = got


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("PREP1_RESULTS " + json.dumps(RESULTS, sort_keys=True))
    sys.exit(0 if result.wasSuccessful() else 1)
