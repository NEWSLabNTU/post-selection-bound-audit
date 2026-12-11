# -*- coding: utf-8 -*-
"""Diagnostic for sup15_241 test (a) LAUNCH_UNKNOWN on 241 (test only; copied into RERUN_V1_241 by
derive_site241_v1.py). Runs the same launch as test (a) with the test's own bundle/config builders, then prints what
the task root holds at the ack, every 5 s until the watchdog proof appears (at most 330 s), and the marker's /proc
rows; removes its a4_tdr* roots at the end. No GPU, no signals.
usage: python -I -B sup15_diag241_v1.py
"""
import json
import os
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_supervisor15_remote16_v1 as t  # noqa: E402

NAMES = ("launch.json", "state.json", "watchdog.json", "result.json", "watchdog.stdout", "watchdog.stderr",
         "stdout.bin", "stderr.bin", "stage_args.json", "batch/batch_state.json")


def show(task, header):
    print("=====", header, "t=%.1f" % (time.monotonic() - ORIGIN))
    for name in NAMES:
        path = task / name
        if path.is_file():
            raw = path.read_bytes()
            print("--", name, len(raw))
            print(raw[:3000].decode("utf-8", "replace"))
        else:
            print("--", name, "absent")
    print("-- procs", t.cmdlines(MARKER) + [c for c in t.cmdlines(str(BUNDLE)) if c not in t.cmdlines(MARKER)])
    sys.stdout.flush()


case = t.Dispatch("test_a_real_watchdog_supervisor_stage")
case.setUp()
try:
    BUNDLE = case.make_bundle("b")
    files = {p.name: t.digest(p.read_bytes()) for p in BUNDLE.iterdir()}
    task = Path(t.WORK) / ("a4_tdrt_%s" % case.tag)  # same names as test (a)
    case.roots.append(task)
    config = case.config(BUNDLE, task, files)
    MARKER = config["target"]["marker"]
    ORIGIN = time.monotonic()
    print("python", sys.executable, "REMOTE_PYTHON", t.remote.base.REMOTE_PYTHON if hasattr(t.remote, "base") else "?")
    try:
        ack = t.remote.launch(config, ORIGIN, ORIGIN + 300)
        print("ACK", json.dumps({k: v for k, v in ack.items() if k in ("outcome", "launch_sha256")}))
    except Exception as exc:  # noqa: BLE001 - diagnostic prints the refusal
        print("LAUNCH_RAISED", type(exc).__name__, str(exc)[:2000])
    show(task, "after ack")
    end = time.monotonic() + 330
    while time.monotonic() < end and not (task / "watchdog.json").is_file():
        time.sleep(5)
        if int(time.monotonic() - ORIGIN) % 30 < 5:
            show(task, "waiting")
    show(task, "final")
finally:
    case.tearDown()
    print("roots removed", [str(r) for r in case.roots if not os.path.exists(r)])
