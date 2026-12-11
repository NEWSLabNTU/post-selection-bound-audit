# -*- coding: utf-8 -*-
"""v3: the marker is the first argument (walk k3 onward). Clean up what the 241 integrated walk k2 left (runs ON 241 with python3; test only; our own test objects only).

Left by walk k2 (drreplay p1, 2026-11-10 12:09Z): the test watchdog of marker a4_dr_qout1003_k3:1:e58e...
(supervisor v15 before the round-3 retry fix: one uncertain cancel census, then sleeping until its term deadline; it
ignores TERM by design), the test task root a4_dr_qout1003_k3 and bundle root a4_dr_bundle, and the replay's
receipt. Steps, each checked first; anything that does not match is left untouched and reported:
1. every process whose environ carries exactly this marker must be ours (uid), its command line the test watchdog
   `<env python> -I -B <WORK>/a4_dr_bundle/a4_detached_supervisor_v15.py watchdog <WORK>/a4_dr_qout1003_k3 <sha>`,
   and the only one; it is sent SIGKILL through a pidfd opened before the final identity check;
2. after it is gone (no process carries the marker), both roots are removed only if their device/inode equal the
   completed receipt and launch.json carries the marker; then the receipt is removed.
Never touches any other process or path. Prints one JSON report.
v2: pidfd through the chain's own a4_detached_process_v3 helpers (the env python has no os.pidfd_open).
usage: <env python> -I -B cleanup_walk_k2_241_v2.py
"""
import json
import os
import shutil
import signal
import time
from pathlib import Path
import sys
sys.path.insert(0, "/home/thsxw/skillformer_obs_boundary_v1/a4_dr_bundle")
import a4_detached_process_v3 as proc  # noqa: E402  (pidfd_open / pidfd_send_signal)

WORK = "/home/thsxw/skillformer_obs_boundary_v1"
MARKER = sys.argv[1]
assert MARKER.startswith("a4_dr_qout1003_k3:1:") and len(MARKER.rsplit(":", 1)[1]) == 32
ROOT, BUNDLE = Path(WORK + "/a4_dr_qout1003_k3"), Path(WORK + "/a4_dr_bundle")
RECEIPT = Path(WORK + "/selftests/drreplay_receipts/" + MARKER.rsplit(":", 1)[1] + ".json")
PY = WORK + "/env/sf_server_cu128/bin/python"
REPORT = {}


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
            cmd = open("/proc/%s/cmdline" % name, "rb").read().split(b"\0")
            stat = open("/proc/%s/stat" % name).read().rsplit(")", 1)[1].split()
            rows.append({"pid": int(name), "cmd": [c.decode() for c in cmd if c], "starttime": stat[19]})
    return rows


def identity(path):
    st = os.lstat(path)
    return {"dev": st.st_dev, "ino": st.st_ino}


rows = marked()
REPORT["marked_before"] = rows
expected_prefix = [PY, "-I", "-B", WORK + "/a4_dr_bundle/a4_detached_supervisor_v15.py", "watchdog", str(ROOT)]
if len(rows) == 1 and rows[0]["cmd"][:6] == expected_prefix and len(rows[0]["cmd"]) == 7:
    pid = rows[0]["pid"]
    fd = proc.pidfd_open(pid)
    try:
        again = [r for r in marked() if r["pid"] == pid]
        if again and again[0]["starttime"] == rows[0]["starttime"]:
            proc.pidfd_send_signal(fd, signal.SIGKILL)
            REPORT["killed"] = pid
    finally:
        os.close(fd)
    for _ in range(50):
        if not marked():
            break
        time.sleep(0.1)
elif rows:
    REPORT["kill"] = "SKIPPED: marked processes differ from the single expected test watchdog"
REPORT["marked_after"] = marked()
if not REPORT["marked_after"] and RECEIPT.is_file():
    receipt = json.loads(RECEIPT.read_bytes())
    launch = json.loads((ROOT / "launch.json").read_bytes())
    ok = (receipt["marker"] == MARKER and receipt.get("task_root") == identity(ROOT)
          and receipt["bundle_root"] == identity(BUNDLE) and launch["marker"] == MARKER)
    REPORT["receipt_matches"] = ok
    if ok:
        for path in (ROOT, BUNDLE):
            shutil.rmtree(path)
        RECEIPT.unlink()
REPORT["remaining"] = {str(p): os.path.lexists(p) for p in (ROOT, BUNDLE, RECEIPT)}
print(json.dumps(REPORT))
