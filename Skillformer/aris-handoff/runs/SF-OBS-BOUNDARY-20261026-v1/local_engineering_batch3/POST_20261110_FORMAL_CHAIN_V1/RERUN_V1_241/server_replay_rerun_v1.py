# -*- coding: utf-8 -*-
"""Server half of the integrated rerun walk (test only; suite `drreplay` of run_server_tests_v4).

It runs, byte for byte, the SSH payloads that the real local runner v24 produced for walk_rerun_v2 (the stdin script
and the remote command string `command(plan)`, exactly as ssh would hand them to the remote shell), and saves each
stdout/stderr/exit code under the test's own tmp/ folder for fetch_server_test_output_v1.py. Input:
SERVER_FIXTURES/PLAN.json = {"phase", "task_root", "bundle_root", "marker", "bundle_files", "steps": [...]}.
Phases (one identity, a4_dr_qout1003_k3, whose run authorization expires 1 h after preparation, so the stage
guard stops with NOT_STARTED_DEADLINE before any admission, GPU query or training):
- p1: refuse unless both roots are absent; replay r1 (task root absent -> UNRESOLVED); build the bundle root as
  the original a4_diagb_bundle_1109 files with supervisor v14 -> v15 and stage v17 -> v17r from this upload and
  check every SHA against the plan's bundle pins; replay the launch; wait for the terminal state, the watchdog
  proof and no process carrying the marker;
- p2: with the terminal task in place, start a stand-in session carrying the marker (session leader = watchdog
  identity, child = supervisor identity, grandchild = stage identity; all `sleep`), write state.json RUNNING with
  the supervisor's own `state` writer, move watchdog.json aside, replay r2 (-> RUNNING_BY_READBACK), then end the
  stand-in session (our own test processes only) and restore both files byte for byte;
- p3: replay r3 (-> COMPLETE terminal readback); then remove the task root and the bundle root.
Code review round 2, item 9: p1 refuses unless both roots and the marker's receipt are absent, and writes a creation
receipt (device and inode of both directories, marker of the task's launch.json) under selftests/drreplay_receipts/;
p2 and p3 act only when both directories still match that receipt, and p3 deletes the receipt after cleanup.
Walk on 241 (2026-11-10): the bundle is built from the plan's own pins. Each pinned file comes from the original
bundle when its SHA matches, else from this upload's file of that name when its SHA matches (so a site's replacement
set, such as the 241 wire, needs no list here). Every source is resolved before anything is created. The receipt is
first written right after the bundle root is created (task root null) and completed after the launch, so a failure
in between still leaves a creation record; p2/p3 refuse a receipt without the task root.
Nothing else is touched; no process outside this test's own session and the replayed task is signalled.
usage: python -I -B server_replay_rerun_v1.py
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
B3 = HERE.parents[1]
for extra in (HERE, B3 / "POST_20261108_DIAG_BATCH_V1", B3 / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261106_SHARED_GPU_V1"):
    sys.path.append(str(extra))
import a4_detached_supervisor_v15 as sup  # noqa: E402
from a4_action_wire_v3 import WORK  # noqa: E402

ORIGINAL_BUNDLE = Path(WORK) / "a4_diagb_bundle_1109"
RECEIPTS = Path(WORK) / "selftests" / "drreplay_receipts"  # outside every per-run test folder
OUT = Path(os.environ.get("TMPDIR", "/tmp"))
MARKER_KEY = "SF_A4_TASK_MARKER"
REPORT = {}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, message):
    if not ok:
        raise SystemExit("REFUSED: " + message)


def marked_pids(marker):
    found = []
    needle = (MARKER_KEY + "=" + marker).encode()
    for name in os.listdir("/proc"):
        if name.isdigit():
            try:
                if needle in Path("/proc/%s/environ" % name).read_bytes().split(b"\0"):
                    found.append(int(name))
            except OSError:
                pass
    return found


def replay(step, timeout):
    payload = base64.b64decode(step["payload_b64"], validate=True)
    require(digest(payload) == step["payload_sha256"], "payload SHA differs for " + step["name"])
    argv = shlex.split(step["command"])
    started = time.time()
    done = subprocess.run(argv, input=payload, capture_output=True, timeout=timeout)
    (OUT / ("%s_stdout.bin" % step["name"])).write_bytes(done.stdout)
    (OUT / ("%s_stderr.bin" % step["name"])).write_bytes(done.stderr)
    try:
        outcome = json.loads(done.stdout).get("outcome")
    except ValueError:
        outcome = None
    row = {"exit": done.returncode, "stdout_bytes": len(done.stdout), "stdout_sha256": digest(done.stdout),
           "stderr": done.stderr.decode("utf-8", "replace")[-400:], "outcome": outcome,
           "seconds": round(time.time() - started, 1)}
    (OUT / ("%s_exit.json" % step["name"])).write_text(json.dumps(row))
    REPORT[step["name"]] = row
    return row


def identity_of(path):
    st = os.lstat(path)
    return {"dev": st.st_dev, "ino": st.st_ino}


def receipt_path(plan):
    return RECEIPTS / (plan["marker"].rsplit(":", 1)[1] + ".json")


def write_bundle_receipt(plan):
    """First creation record, written right after the bundle root is created (exclusive create)."""
    RECEIPTS.mkdir(parents=True, exist_ok=True)
    raw = json.dumps({"marker": plan["marker"], "task_root": None, "bundle_root": identity_of(Path(plan["bundle_root"])),
                      "created_at_epoch": time.time()}).encode()
    fd = os.open(receipt_path(plan), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)


def write_receipt(plan):
    """Creation receipt (code review round 2, item 9): the exact directories this replay created, by device and
    inode, and the marker in the task's own launch.json; later phases act only on directories matching it. Completes
    the bundle-only record of this same replay (same marker and bundle identity) by an atomic replace."""
    root, bundle = Path(plan["task_root"]), Path(plan["bundle_root"])
    launch = json.loads((root / "launch.json").read_bytes())
    require(launch["marker"] == plan["marker"], "task launch.json carries another marker")
    first = json.loads(receipt_path(plan).read_bytes())
    require(first["marker"] == plan["marker"] and first["task_root"] is None
            and first["bundle_root"] == identity_of(bundle), "bundle creation record differs")
    raw = json.dumps(dict(first, task_root=identity_of(root), completed_at_epoch=time.time())).encode()
    tmp = receipt_path(plan).with_suffix(".tmp")
    fd = os.open(tmp, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
    os.replace(tmp, receipt_path(plan))


def check_receipt(plan):
    receipt = json.loads(receipt_path(plan).read_bytes())
    require(receipt.get("task_root") is not None, "receipt has no task root (p1 did not complete)")
    root, bundle = Path(plan["task_root"]), Path(plan["bundle_root"])
    require(receipt["marker"] == plan["marker"] and receipt["task_root"] == identity_of(root)
            and receipt["bundle_root"] == identity_of(bundle)
            and json.loads((root / "launch.json").read_bytes())["marker"] == plan["marker"],
            "test roots are not the directories this replay created")
    return receipt


def bundle_sources(plan):
    """Every pinned bundle file from the original bundle when its SHA matches, else from this upload's file of that
    name when its SHA matches; anything else is refused before the bundle root is created."""
    sources = {}
    for name, pin in plan["bundle_files"].items():
        require("/" not in name and name not in {"", ".", ".."}, "bundle file name differs")
        for candidate in (ORIGINAL_BUNDLE / name, HERE / name):
            if candidate.is_file() and not candidate.is_symlink() and digest(candidate.read_bytes()) == pin:
                sources[name] = candidate
                break
        else:
            require(False, "no source matches the plan's pin for bundle file " + name)
    return sources


def build_bundle(plan, sources):
    bundle = Path(plan["bundle_root"])
    bundle.mkdir()
    write_bundle_receipt(plan)
    for name, source in sources.items():
        shutil.copyfile(source, bundle / name)
    found = {p.name: digest(p.read_bytes()) for p in bundle.iterdir()}
    require(found == plan["bundle_files"], "bundle copy differs from the plan's bundle pins")
    REPORT["bundle_files"] = len(found)


def wait_terminal(root, marker, seconds):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        state = root / "state.json"
        if state.is_file() and (root / "watchdog.json").is_file() and not marked_pids(marker):
            status = json.loads(state.read_bytes()).get("status")
            if status in sup.TERMINAL:
                return status
        time.sleep(1.0)
    raise SystemExit("REFUSED: task did not reach a cleared terminal state in time")


def phase1(plan, steps):
    root, bundle = Path(plan["task_root"]), Path(plan["bundle_root"])
    require(not os.path.lexists(root) and not os.path.lexists(bundle), "a test root already exists")
    require(not os.path.lexists(receipt_path(plan)), "a receipt for this marker already exists")
    require(not marked_pids(plan["marker"]), "a process already carries the marker")
    sources = bundle_sources(plan)  # resolved before anything is created
    REPORT["bundle_sources"] = sorted({str(s.parent) for s in sources.values()})
    replay(steps["r1"], 1800)
    build_bundle(plan, sources)
    replay(steps["launch"], 600)
    write_receipt(plan)
    REPORT["receipt"] = str(receipt_path(plan))
    REPORT["terminal_status"] = wait_terminal(root, plan["marker"], 900)
    result = json.loads((root / "result.json").read_bytes())
    runs = result["task"]["details"]["runs"] if result["task"].get("details") else None
    REPORT["runs"] = runs and {k: {"status": v["status"], "training_dir_present": v["training_dir_present"],
                                   "gpu_checks_dir_present": v["gpu_checks_dir_present"]} for k, v in runs.items()}
    state = json.loads((root / "batch" / "batch_state.json").read_bytes())
    REPORT["stop_sample"] = state.get("stop_sample") and {k: state["stop_sample"][k] for k in ("outcome", "failed")}


STAND_IN = r'''
import subprocess, sys, time
if sys.argv[1] == "leader":
    subprocess.Popen([sys.executable, "-I", "-c", sys.argv[2], "supervisor", sys.argv[2]])
    time.sleep(900)
elif sys.argv[1] == "supervisor":
    subprocess.Popen([sys.executable, "-I", "-c", sys.argv[2], "stage", sys.argv[2]])
    time.sleep(900)
else:
    time.sleep(900)
'''


def phase2(plan, steps):
    root = Path(plan["task_root"])
    check_receipt(plan)
    launch = json.loads((root / "launch.json").read_bytes())
    saved = {name: (root / name).read_bytes() for name in ("state.json", "watchdog.json")}
    require(json.loads(saved["state.json"])["status"] in sup.TERMINAL, "phase 2 needs the terminal task")
    env = {"PATH": "/usr/bin:/bin", MARKER_KEY: plan["marker"]}
    leader = subprocess.Popen([sys.executable, "-I", "-c", STAND_IN, "leader", STAND_IN], env=env,
                              start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL)
    try:
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline and len(marked_pids(plan["marker"])) < 3:
            time.sleep(0.2)
        pids = marked_pids(plan["marker"])
        require(len(pids) == 3, "stand-in session did not start")
        stats = {pid: sup.proc.proc_stat(Path("/proc") / str(pid), time.monotonic() + 10) for pid in pids}
        lead = stats[leader.pid]
        mid = next(s for s in stats.values() if s["ppid"] == leader.pid)
        low = next(s for s in stats.values() if s["ppid"] == mid["pid"])
        require(lead["session"] == lead["pid"] == mid["session"] == low["session"], "stand-in session differs")
        (root / "watchdog.json").unlink()
        sup.state(root, launch, "RUNNING", 2, time.monotonic() + 10, supervisor=mid, watchdog=lead, stage=low,
                  startup=None)
        REPORT["stand_in"] = {"watchdog": lead["pid"], "supervisor": mid["pid"], "stage": low["pid"]}
        replay(steps["r2"], 1800)
    finally:
        try:
            os.killpg(leader.pid, signal.SIGKILL)  # our own stand-in session only
        except ProcessLookupError:
            pass
        leader.wait(timeout=30)
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline and marked_pids(plan["marker"]):
            time.sleep(0.2)
        for name, raw in saved.items():
            tmp = root / (name + ".restore")
            tmp.write_bytes(raw)
            os.replace(tmp, root / name)
        REPORT["restored"] = all((root / n).read_bytes() == raw for n, raw in saved.items())
        REPORT["marked_after"] = len(marked_pids(plan["marker"]))


def phase3(plan, steps):
    root, bundle = Path(plan["task_root"]), Path(plan["bundle_root"])
    check_receipt(plan)
    replay(steps["r3"], 1800)
    check_receipt(plan)
    require(not marked_pids(plan["marker"]), "a process carries the marker before cleanup")
    for path in (root, bundle):
        require(str(path.parent) == WORK and path.name in {"a4_dr_qout1003_k3", "a4_dr_bundle"}, "cleanup target")
        shutil.rmtree(path)
    REPORT["cleanup"] = {str(p): os.path.lexists(p) for p in (root, bundle)}
    receipt_path(plan).unlink()


def main():
    plan = json.loads((HERE / "SERVER_FIXTURES" / "PLAN.json").read_bytes())
    require(plan["task_root"] == WORK + "/a4_dr_qout1003_k3" and plan["bundle_root"] == WORK + "/a4_dr_bundle",
            "replay is limited to the test identity a4_dr_qout1003_k3 and the bundle root")
    steps = {s["name"]: s for s in plan["steps"]}
    {"p1": phase1, "p2": phase2, "p3": phase3}[plan["phase"]](plan, steps)
    REPORT["phase"] = plan["phase"]
    (OUT / ("replay_%s.json" % plan["phase"])).write_text(json.dumps(REPORT, indent=1))
    print(json.dumps(REPORT, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
