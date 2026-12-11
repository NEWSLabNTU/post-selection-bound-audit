# -*- coding: utf-8 -*-
"""Read-only diagnostic on 241 (test only): why same-account censuses report `unknown`.

Repeats the census logic of a4_detached_process_v3.scan 40 times, 0.25 s apart, with a fixed foreign marker scope
and task_session = a dead session id, and records for every `unknown` the branch and the process (pid, comm, state,
session, ppid when readable). Reads /proc only. usage: <env python> -I -B scan_noise241_v1.py
"""
import collections
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, "/home/thsxw/skillformer_obs_boundary_v1/a4_diagb_bundle_1109")
import a4_detached_process_v3 as proc  # noqa: E402

scope = proc.selector("a4_tnoise:1:" + "cd" * 16)
uid = os.getuid()
reasons = collections.Counter()
who = collections.Counter()
per_scan = []
for i in range(40):
    deadline = time.monotonic() + 5
    unknown = 0
    for path in Path("/proc").iterdir():
        if not path.name.isdecimal():
            continue
        try:
            if uid not in proc.owner(path, deadline)[:2]:
                continue
            row = proc.proc_stat(path, deadline)
            try:
                env = proc.bounded_file(path / "environ", proc.PROC_CAP, deadline)
            except (OSError, ValueError):
                env = None
            check = proc.proc_stat(path, deadline)
            if not proc.same_instance(row, check):
                unknown += 1
                reasons["instance_changed"] += 1
                who[(row["comm"], row["state"])] += 1
                continue
            if env is not None and not proc.matches(env, scope) and row["state"] == "Z" and row["session"] == 1:
                pass
        except (OSError, IndexError, ValueError) as exc:
            unknown += 1
            reasons["read_error:" + type(exc).__name__] += 1
            try:
                comm = (path / "comm").read_text().strip()
            except OSError:
                comm = "?(gone)"
            who[(comm, "?")] += 1
    per_scan.append(unknown)
    time.sleep(0.25)
print(json.dumps({"scans": len(per_scan), "uncertain_scans": sum(1 for u in per_scan if u), "per_scan": per_scan,
                  "reasons": dict(reasons), "who": {"%s/%s" % k: v for k, v in who.most_common(15)}}))
