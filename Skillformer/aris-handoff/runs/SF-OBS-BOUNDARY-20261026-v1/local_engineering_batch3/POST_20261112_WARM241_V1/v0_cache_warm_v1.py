# 241 site version, derived by derive_warm241_v1.py (2026-11-12); see that file for every change.
# -*- coding: utf-8 -*-
"""Keep V0's role store hot in the server's page cache while the diagnostic batch runs (v1, V0 variant of d0_cache_warm_v1).

V0 variant: every file under the V0 role root (13.4 GB), so each run's load-time verification and each V0 evaluation
(sequential reads of the memory-mapped V0 arrays) come from cache. Otherwise as below.


Why: the batch's training worker spends most of each update blocked on page reads (folio_wait_bit_common, several
major faults per second): under CL107's saturating data reads, D0's agents/matrix pages are evicted between uses, so
random batch reads go to disk (~0.6-1.2 s per update; at 1.2 s a run would exceed its 6 h limit).
What it does: a detached, read-only loop of ours that reads every D0 parent's agents.npy and matrix.npy (10.2 GB)
to /dev/null, then sleeps 120 s, and repeats. After the first pass the reads come from cache; pages touched again
and again stay on the kernel's active list, so streaming reads elsewhere no longer push them out. It holds only
reclaimable page cache (no anonymous memory, no OOM pressure), never writes our data or the run's files, and never
signals anything. nice 10, best-effort low I/O priority, capped at 72 h by timeout. Each pass's start and end go
to passes.log; the loop's PID to warm.pid.
It must be stopped before the batch readback (executor v13's probe stops at an unknown process of ours).
usage: python -I -B d0_cache_warm_v1.py start <label> <probe_label>
       python -I -B d0_cache_warm_v1.py status <label>
       python -I -B d0_cache_warm_v1.py stop <label>
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
SITE_DIR = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"  # 241 site transport and probe
sys.path.insert(0, str(SITE_DIR))
import first_d0_server_request_runner_v3 as transport  # noqa: E402
if transport.HOST != "thsxw@10.4.42.241" or Path(transport.__file__).resolve().parent != SITE_DIR.resolve():
    raise SystemExit("241 transport differs")

BASE = "/home/thsxw/skillformer_obs_boundary_v1/selftests"
V0 = "/home/thsxw/skillformer_obs_boundary_v1/a4_roles_v0_20261106_v1/V0"
SCRIPT = ("while :; do s=$(date +%s); find " + V0 + " -type f -print0 | "
          "xargs -0 cat > /dev/null; e=$(date +%s); echo \"$s $e\" >> passes.log; sleep 120; done\n")


def run(folder, name, remote, timeout=90, payload=None):
    done = subprocess.run(transport.ssh_argv(remote), capture_output=True, timeout=timeout,
                          **({"input": payload} if payload is not None else {"stdin": subprocess.DEVNULL}))
    record = {"step": name, "remote": remote, "exit_code": done.returncode, "at_utc": datetime.now(timezone.utc).isoformat(),
              "stdout": done.stdout.decode("utf-8", "replace")[-4000:], "stderr": done.stderr.decode("utf-8", "replace")[-2000:]}
    with open(folder / "METHOD_RECORD.jsonl", "a", encoding="utf-8") as stream:
        stream.write(json.dumps(record) + "\n")
    print(record["exit_code"], record["stdout"], record["stderr"])
    return done.returncode


def main(mode, label, probe_label=None):
    if not re.fullmatch(r"[a-z0-9]{1,24}", label):
        raise SystemExit("label differs")
    folder = HERE / "SERVER_SANITY" / ("warmv0_" + label)
    remote_dir = BASE + "/v0warm_" + label
    if mode == "start":
        probe = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES" / probe_label
        inspection = json.loads((probe / "INSPECTION.json").read_bytes())
        if inspection.get("verdict") != "CLEAR":
            raise SystemExit("probe inspection missing or not CLEAR")
        folder.mkdir(parents=True, exist_ok=False)
        remote = ("/bin/sh -c 'mkdir %s && cd %s && cat > warm.sh || exit 9; setsid nohup nice -n 10 ionice -c2 -n7 "
                  "timeout 259200 /bin/sh %s/warm.sh > warm.out 2> warm.err < /dev/null & echo $! > %s/warm.pid; "
                  "sleep 2; cat %s/warm.pid; ps -o pid,stat,etime,args -p $(cat %s/warm.pid)'"
                  % (remote_dir, remote_dir, remote_dir, remote_dir, remote_dir, remote_dir))
        return run(folder, "start", remote, payload=SCRIPT.encode("ascii"))
    if mode == "status":
        return run(folder, "status", "/bin/sh -c 'cd %s && cat warm.pid && cat passes.log 2>/dev/null; cat warm.err; "
                                     "ps -o pid,stat,etime,args -p $(cat warm.pid)'" % remote_dir)
    if mode == "stop":  # our own loop only: the PID recorded at start, checked to be our timeout/loop
        return run(folder, "stop", "/bin/sh -c 'cd %s && p=$(cat warm.pid) && ps -o args= -p $p | grep -q v0warm\\|"
                                   "agents.npy\\|timeout && kill $p; sleep 2; ps -o pid,stat,args -p $p || echo stopped'"
                                   % remote_dir)
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
