# -*- coding: utf-8 -*-
"""Clean up what the walk3 integrated walk left on 243 (runs ON 243 with the env python; test only; our own test
objects only). No signal of any kind.

Left by walk3 (drreplay on 243, marker a4_dr_qout1003_k3:1:d7e0529afc0f61eefc8823581d3f5134): the test task root
a4_dr_qout1003_k3, the bundle root a4_dr_bundle and the replay's receipt. The test watchdog (PID 1448653, supervisor
before the round-3 retry fix) exited at its own term deadline (gone in probe s243p_b3t1, 2026-11-11 03:1xZ).
Steps, each checked first; anything that does not match is left untouched and reported:
1. no process of ours may carry the marker in its environment (otherwise stop: nothing is removed, nothing signalled);
2. the receipt must name this marker, and the device/inode of both roots must equal the receipt's, and the task
   root's launch.json must carry the marker; only then both roots and the receipt are removed.
Never touches any other process or path; the formal reruns use 241, not these 243 paths. Prints one JSON report.
usage: <env python> -I -B cleanup_walk3_243_v1.py
"""
import json
import os
import shutil
from pathlib import Path

WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
MARKER = "a4_dr_qout1003_k3:1:d7e0529afc0f61eefc8823581d3f5134"
ROOT, BUNDLE = Path(WORK + "/a4_dr_qout1003_k3"), Path(WORK + "/a4_dr_bundle")
RECEIPT = Path(WORK + "/selftests/drreplay_receipts/" + MARKER.rsplit(":", 1)[1] + ".json")
REPORT = {"marker": MARKER}


def marked():
    rows = []
    for name in os.listdir("/proc"):
        if not name.isdigit():
            continue
        try:
            if os.stat("/proc/" + name).st_uid != os.getuid():
                continue
            env = open("/proc/%s/environ" % name, "rb").read().split(b"\0")
        except OSError:
            continue
        if ("SF_A4_TASK_MARKER=" + MARKER).encode() in env:
            rows.append(int(name))
    return rows


def identity(path):
    st = os.lstat(path)
    return {"dev": st.st_dev, "ino": st.st_ino}


REPORT["marked"] = marked()
REPORT["present_before"] = {str(p): os.path.lexists(p) for p in (ROOT, BUNDLE, RECEIPT)}
if REPORT["marked"]:
    REPORT["result"] = "STOPPED: a process still carries the marker; nothing removed"
elif not RECEIPT.is_file():
    REPORT["result"] = "STOPPED: no receipt; nothing removed"
else:
    receipt = json.loads(RECEIPT.read_bytes())
    launch = json.loads((ROOT / "launch.json").read_bytes())
    ok = (receipt.get("marker") == MARKER and receipt.get("task_root") == identity(ROOT)
          and receipt.get("bundle_root") == identity(BUNDLE) and launch.get("marker") == MARKER
          and not ROOT.is_symlink() and not BUNDLE.is_symlink())
    REPORT["receipt_matches"] = ok
    if ok:
        for path in (ROOT, BUNDLE):
            shutil.rmtree(path)
        RECEIPT.unlink()
        REPORT["result"] = "REMOVED"
    else:
        REPORT["result"] = "STOPPED: receipt, identities or launch marker differ; nothing removed"
REPORT["present_after"] = {str(p): os.path.lexists(p) for p in (ROOT, BUNDLE, RECEIPT)}
print(json.dumps(REPORT))
