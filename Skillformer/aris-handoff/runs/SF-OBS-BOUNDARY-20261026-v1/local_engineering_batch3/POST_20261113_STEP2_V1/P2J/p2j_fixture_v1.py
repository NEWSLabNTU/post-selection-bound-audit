# -*- coding: utf-8 -*-
"""p2j_fixture_v1 (package 2j test, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 4 item 3). Derived from the frozen p2i_fixture_v1 (411bf1db...) by P2J_BUILD_PARTS/derive_tests_p2j.py: chain s2ej names in the code body; world_config defaults to the prepare v2d config (64,800 s, `v64` pinned to the confirmed v6.4 V2 text).
Predecessor text follows.

p2i_fixture_v1 (package 2i test, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 3). Derived from the frozen p2f_fixture_v1 (348dc51a...) by P2I_BUILD_PARTS/derive_tests_p2i.py: chain s2ei names in the code body; test_bundle writes the chain's supervisor v17i into the TEST bundle (disclosed).
Predecessor text follows.

Shared helpers for the package-2f tests (test only; 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 4).

The caller puts CHAIN_S2EF first on sys.path and imports a4_action_common_v26f as c before this module.
- RealWorld: the REAL E plan b99548f5 (byte copies in FIXTURES_P2F) and the confirmed U files, registered in a
  temporary attempt_ledger_v2 ledger; the p2e World API (config, settle, register_qb, open_q2b) on it. Entries are
  a4_s2e_b99548f5_b9NN (test numbers 900+, never used by a real batch; a test refuses if the task root exists).
- run_remote(plan, config): the runner v26f payload for `config`, run in the REAL remote command line
  (runner.command: nice, env -i, timeout, python -I) on this host (241), as life2b R1 does. Returns (exit, stdout,
  stderr).
- test_bundle(entry): a test bundle root <entry>_bundle under WORK holding the bytes of the uploaded b1 bundle, with
  the stage entry a4_remote_stage_v20.py replaced by SHIM (disclosed test substitution) and the genuine stage bytes
  beside it as a4_remote_stage_v20_real.py. The shim runs the genuine stage's own `batch --preflight-only` (the real
  check_batch on the written task root), records the result in batch/shim_check.json, writes batch/batch_state.json
  only after a successful check, then waits for <root>/T2F_STOP (at most SHIM_WAIT seconds) and exits 0.
- write_record(...): a launch record (METHOD.json, stdout.bin, stderr.bin, SUMMARY.json) with the keys runner v26f
  run() writes, from a real remote reply validated by runner v26f validate (runner run()'s transport step replaced
  by run_remote; disclosed).
- policy_copy(path, entries): a policy file as the walks write it (json indent 2, LF).
"""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import shutil
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
FIX_F = STEP2 / "FIXTURES_P2F"
V64_FILE = STEP2 / "FIXTURES_P2J" / "AMENDMENT_V64_E_RUNCAP_DRAFT_V2.md"  # p2j: amendment v6.4 V2 (byte copy)
sys.path.insert(1, str(STEP2 / "P2E"))
import p2e_fixture_v1 as fx  # noqa: E402

REAL_PLAN_SHA = "b99548f56b005f6c5c8edf10756e9dd984aeb55b7e431650ae5f68bce53be3b4"
U_FILES = {"compute_u": "U_OUTPUT.json", "confirmation": "U_CONFIRMATION.json",
           "amendment_excerpt": "AMENDMENT_V6_ENTRY_EXCERPT_V2.md"}
B1_BUNDLE = "a4_s2e_b99548f5_b1_bundle"
SHIM_WAIT = 600
NEVER_STARTED = {"schema": "skillformer_a4_detached_never_started_v1", "phase": "PIDFD_PREFLIGHT",
                 "task_root_absent": True, "marker_child_spawned": False}

SHIM = r'''# TEST SHIM (package 2f T1; disclosed substitution of the stage entry in a TEST bundle only)
import contextlib, importlib.util, io, json, sys, time
from pathlib import Path
here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("a4_remote_stage_v20_real", str(here / "a4_remote_stage_v20_real.py"))
real = importlib.util.module_from_spec(spec)
sys.modules["a4_remote_stage_v20_real"] = real
spec.loader.exec_module(real)
args = sys.argv[1:]
spec_path, spec_sha = args[args.index("--spec") + 1], args[args.index("--spec-sha256") + 1]
out, err = io.StringIO(), io.StringIO()
with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
    code = real.main(["batch", "--spec", spec_path, "--spec-sha256", spec_sha, "--preflight-only"])
root = Path.cwd()
(root / "batch").mkdir(exist_ok=True)
(root / "batch" / "shim_check.json").write_text(json.dumps({"exit": code, "stdout": out.getvalue()[-4000:],
                                                           "stderr": err.getvalue()[-4000:]}, sort_keys=True))
if code != 0:
    sys.exit(2)
(root / "batch" / "batch_state.json").write_text(json.dumps({"test_shim": True}))
end = time.monotonic() + %d
while time.monotonic() < end and not (root / "T2F_STOP").exists():
    time.sleep(0.5)
sys.exit(0)
''' % SHIM_WAIT


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": sha(Path(path).read_bytes())}


def put(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def jload(path):
    return json.loads(Path(path).read_bytes())


class RealWorld(fx.World):
    def __init__(self, tmp, work):  # noqa: super().__init__ is replaced: the real plan, not synthetic sources
        import make_e_plan_v1 as mk
        self.tmp, self.work = Path(tmp), str(work)
        shutil.copytree(FIX_F / "plan_out", self.tmp / "plan_out")
        self.plan_raw = (self.tmp / "plan_out" / "e_plan.json").read_bytes()
        self.plan = json.loads(self.plan_raw)
        self.plan_sha = sha(self.plan_raw)
        assert self.plan_sha == REAL_PLAN_SHA and self.plan["U"] == 38400
        self.ledger = self.tmp / "ledger"
        mk.register(self.tmp / "plan_out", self.ledger)
        self.sources = {k: {"local_path": str(FIX_F / f), "sha256": sha((FIX_F / f).read_bytes())}
                        for k, f in U_FILES.items()}
        self.u_local = {k: {"path": v["local_path"], "sha256": v["sha256"]} for k, v in self.sources.items()}
        self.lock_sha = None


def entry_for(world, n):
    return "a4_s2e_%s_b%d" % (world.plan_sha[:8], n)


def world_config(world, c, b, segment, rows, *, seconds=64800, v64="default", max_parallel=1, joint=None,
                 edet_inputs=None, proceed=(), expires_hours=40):
    """p2e World.config with the chain's common passed in (World.config imports common v26c, absent from the 2f
    suites' path); the same fields and values otherwise."""
    from datetime import datetime, timezone
    import prepare_step2_v2d as prep
    expiry = (datetime.now(timezone.utc) + timedelta(hours=expires_hours)).replace(microsecond=0)
    return {"schema": prep.CONFIG_SCHEMA,
            "template": {"request": fx.pin(fx.FIX / "request_qout1001.json"), "policy": fx.pin(fx.FIX / "policy_qout1001.json"),
                         "task": fx.pin(fx.FIX / "task_spec.json")},
            "work_root": world.work, "entry": "a4_s2e_%s_b%d" % (world.plan_sha[:8], b),
            "limits": {"seconds": seconds, "output_bytes": c.RUN_OUTPUT_BYTES, "gpu_memory_cap_mib": 8192},
            "expires_at": expiry.isoformat(), "poll_seconds": 60, "max_admissions": 5,
            "max_parallel": max_parallel, "plan": fx.pin(world.tmp / "plan_out" / "e_plan.json"),
            "u_local": world.u_local, "segment": segment, "rows": list(rows), "ledger_root": str(world.ledger),
            "rulings": None, "joint_decision": joint, "edet_inputs": edet_inputs, "q1c_proceed": list(proceed),
            "v64": fx.pin(V64_FILE) if v64 == "default" else v64}  # p2j: the prepare v2d config


def make_batch(test, world, c, bind, n, segment, rows, canonical, **kw):
    """Generate a batch through the REAL bindings v2f (prepare v2c); returns (bindings folder, launch plan, pin)."""
    kw.setdefault("expires_hours", 160)
    cfg = world.tmp / ("cfg_%d.json" % n)
    put(cfg, canonical(world_config(world, c, n, segment, rows, **kw)))
    folder = world.tmp / ("bind_%d" % n)
    bind.batch(str(cfg), 14400, folder)
    plan_path = folder / "LAUNCH_FINAL.json"
    return folder, jload(plan_path), pin(plan_path)


def run_remote(runner, plan, config, timeout=900):
    script = runner.payload_for(plan, config)
    proc = subprocess.run(["/bin/sh", "-c", runner.command(plan)], input=script, capture_output=True,
                          timeout=timeout, cwd="/tmp")
    return proc.returncode, proc.stdout, proc.stderr


def marker_for(entry):
    return entry + ":1:" + secrets.token_hex(16)


def test_bundle(test, c, entry):
    """A TEST bundle root (see module docstring); removed at cleanup. Returns {name: pin} of its files."""
    src = Path(c.WORK) / B1_BUNDLE
    test.assertTrue(src.is_dir(), "the uploaded b1 bundle is not on this host")
    dst = Path(c.WORK) / (entry + "_bundle")
    test.assertFalse(dst.exists(), "the test bundle root exists already")
    dst.mkdir()
    test.addCleanup(shutil.rmtree, dst, True)
    for p in sorted(src.iterdir()):
        if p.is_file() and not p.is_symlink():
            shutil.copyfile(p, dst / p.name)
    genuine = (dst / "a4_remote_stage_v20.py").read_bytes()
    (dst / "a4_remote_stage_v20_real.py").write_bytes(genuine)
    (dst / "a4_remote_stage_v20.py").write_bytes(SHIM.encode("utf-8"))
    # p2i TEST (disclosed): the chain's supervisor v17i beside the uploaded b1 bundle's v17 (remote v18i launches v17i)
    (dst / "a4_detached_supervisor_v17i.py").write_bytes((STEP2 / "CHAIN_S2EJ" / "a4_detached_supervisor_v17i.py").read_bytes())
    return {p.name: pin(p) for p in sorted(dst.iterdir()) if p.is_file()}


def own_marker_processes(marker):
    """PIDs of this user's processes whose environment carries `marker` (own processes only; read-only)."""
    found = []
    uid = os.getuid()
    for proc_dir in Path("/proc").iterdir():
        if not proc_dir.name.isdigit():
            continue
        try:
            if proc_dir.stat().st_uid != uid:
                continue
            if marker.encode() in (proc_dir / "environ").read_bytes():
                found.append(int(proc_dir.name))
        except OSError:
            continue
    return found


def wait_terminal(root, terminal, seconds=300):
    end = time.monotonic() + seconds
    state = None
    while time.monotonic() < end:
        try:
            state = json.loads((Path(root) / "state.json").read_bytes())
        except (OSError, ValueError):
            state = None
        if state is not None and state.get("status") in terminal:
            return state
        time.sleep(1)
    return state


def write_record(c, runner, record, plan, plan_pin, marker, code, stdout, *, registered=True, transported=True):
    """A launch record with runner v26f run()'s SUMMARY keys, from a real remote reply (validated here)."""
    record.mkdir(parents=True)
    from formal_data_boundary_v3 import canonical
    put(record / "METHOD.json", canonical({"entry": plan["entry"], "test": "package 2f: run_remote replaced the SSH call"}))
    put(record / "stdout.bin", stdout)
    put(record / "stderr.bin", b"")
    status, verified, artifacts, (s0, s1) = runner.validate(stdout, plan, plan_pin["sha256"], plan, marker, code)
    for name, data in artifacts.items():
        put(record / "RETURNED" / name, data)
    summary = {"schema": c.SUMMARY_SCHEMA, "entry": plan["entry"], "plan_sha256": plan_pin["sha256"],
               "runner_sha256": c.sha(runner.__file__), "marker": marker, "status": status, "ssh_exit": code,
               "error": None, "verified": verified, "stdout_sha256": sha(stdout),
               "local_started_at": s0, "local_finished_at": s1, "server_started_at": s0, "server_finished_at": s1,
               "transport_errors": [], "streams": runner.stream_pins(record), "hold_released": False,
               "ledger_launch_registered": registered, "transport_started": transported}
    put(record / "SUMMARY.json", canonical(summary))
    return status, verified


def closed_entry(c, plan, plan_pin, request_pin, marker):
    """A launch entry at CLOSED_PENDING_RESULT (TEST seed; init/open/close are walked by W-2f and the 2e walks)."""
    entry = {"schema": c.ENTRY_SCHEMA, "entry": plan["entry"], "plan": plan_pin, "request": request_pin,
             "chain_sha256": plan["chain_sha256"], "status": "CLOSED_PENDING_RESULT", "attempts_started": 1,
             "remote_root": plan["remote_root"], "execution_forbidden": True, "active_action": None,
             "active_approval": None, "planned_action": "task-launch", "task_marker": marker,
             "remote_occupancy": "LAUNCH_UNKNOWN"}
    entry.update({key: False for key in c.ALL_AUTH})
    return entry


def policy_copy(path, entries):
    raw = (json.dumps(entries, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    put(path, raw)
    return sha(raw)


def config_for(runner, plan, plan_pin, marker, *, hours=None):
    from a4_action_wire_v3 import now
    import a4_action_common_v26j as c
    seconds = c.action_seconds(plan) + 7200 if hours is None else hours * 3600
    return runner.config_for(plan, plan_pin["sha256"], now() + timedelta(seconds=seconds), plan, marker)
