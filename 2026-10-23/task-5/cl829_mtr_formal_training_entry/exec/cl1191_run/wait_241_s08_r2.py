"""CL1191 section 2: wait_241_s08.py with ONE change, in run06(): an end line of seed 06 counts only when it stands after the last "ZQ_START" of that log
(the log still holds "RUN_241_END rc 4" of 07:21 on 12-14; the run went on in the same log). Lies outside the package of seed 08, whose files stay as they are.
CL1154 section 2: waits on 241 until the run of seed 06 on GPU1 (run_241.sh, CL1138) is over, then starts run_241_s08.sh once, in tmux: the 32-window zero check
of seed 08, and only then rows. wait_241.py with other literals and condition 1. Not to be armed before its digest is approved.
usage: /usr/bin/python3 -I -B wait_241_s08_r2.py       (in tmux, by wait_rounds_s08.sh)
Every condition is a literal below and is judged here, every POLL_S seconds; the start needs two looks in a row that hold:
  1 the run of seed 06 is over: run_s06/queue.log has the line "RUN_241_END rc 0" (the last line of run_241.sh) and its tmux session is gone. Another
    exit code: refused, this program ends and nothing is started.
  2 GPU1 has at least NEED_MIB free memory now.
  3 the run folder and the output folder do not exist, and no tmux session has the run's name.
  4 the disk has at least NEED_BYTES free.
After LIMIT_S it only writes a line and exits; the limit is looked at before every start. It sends no signal, deletes nothing, starts one tmux session at most.
Writes wait_decisions.jsonl (one line per look) beside its package folder; prints changes only. Exit 0 started and confirmed, 4 started but not confirmed,
5 limit reached, 3 refused."""
import json
import os
import pwd
import shutil
import subprocess
import sys
import time
from pathlib import Path


class Wait:
    ROOT = "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08"
    LOG06 = "/home/thsxw/mtr_formal_241/cl1138_gpu1/run_s06/queue.log"
    SESSION06 = "mtr06_gpu1_run"
    GPU1 = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
    NEED_MIB = 12288            # measured: 6,702 MiB in use on 133 with this model at 128 rows per call, the largest batch here (ssh133_01_precheck.txt); 12,288 is the line of the MTR queues
    NEED_BYTES = 400_000_000_000   # eight segments are about 105 GB; the rest stays for others
    POLL_S = 60
    LIMIT_S = 28_800            # 8 h from arming. Basis: armed after 10:00 on 12-14 at the earliest; the latest end of 06 in the delivered queue table is 15:51, 5.9 h later
    SESSION = "mtr08_gpu1_run"
    CONFIRM_S = 180

    def __init__(self):
        self.root, self.t0, self.last, self.held = Path(self.ROOT), time.monotonic(), None, 0

    def log(self, *a):
        print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)

    # ---- what is looked at
    def smi(self, *query):
        r = subprocess.run(["nvidia-smi", "-i", self.GPU1] + list(query) + ["--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=60)
        if r.returncode:
            raise OSError("nvidia-smi rc %d" % r.returncode)
        return [x.strip() for x in r.stdout.splitlines() if x.strip()]

    def session_exists(self, name=None):
        return subprocess.run(["tmux", "has-session", "-t", "=" + (name or self.SESSION)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0

    def run06(self):
        """"rc N" of the end line of seed 06, or why there is none."""
        try:
            text = Path(self.LOG06).read_text(errors="replace")
        except FileNotFoundError:
            return "not started"
        rows = text.splitlines()
        last = max([k for k, x in enumerate(rows) if " ZQ_START " in x] or [0])
        end = [x.split(" ")[2] for x in rows[last:] if x.startswith("RUN_241_END rc ")]
        return "rc " + end[-1] if end else "running"

    def processes(self):
        rows = []
        for x in self.smi("--query-compute-apps=pid,used_memory"):
            pid, mib = (y.strip() for y in x.split(",", 1))
            try:
                user = pwd.getpwuid(os.stat("/proc/" + pid).st_uid).pw_name
            except (OSError, KeyError):
                user = "unknown"
            rows.append("%s %s %s MiB" % (pid, user, mib))
        return rows

    def look(self):
        """(None when everything holds, else the reason; what was seen). A reading that fails or cannot be read never holds."""
        seen = {}
        try:
            seen["run06"], seen["session06"] = self.run06(), self.session_exists(self.SESSION06)
            seen["free_mib"] = int(self.smi("--query-gpu=memory.free")[0])
            seen["free_bytes"] = shutil.disk_usage(self.root).free
            seen["exists"] = [n for n in ("run_s08", "out") if os.path.lexists(self.root / n)] + (["tmux " + self.SESSION] if self.session_exists() else [])
        except (OSError, ValueError, KeyError, TypeError, IndexError, subprocess.SubprocessError) as exc:
            return "a reading failed: %s" % type(exc).__name__, seen
        if seen["exists"]:
            return "refused: exists already: " + ", ".join(seen["exists"]), seen
        if seen["run06"].startswith("rc ") and seen["run06"] != "rc 0":
            return "refused: seed 06 ended with " + seen["run06"], seen
        if seen["run06"] != "rc 0" or seen["session06"]:
            return "seed 06 is not over (%s)" % seen["run06"], seen
        if seen["free_mib"] < self.NEED_MIB:
            return "GPU1 has less than %d MiB free" % self.NEED_MIB, seen
        if seen["free_bytes"] < self.NEED_BYTES:
            return "the disk has less than %d bytes free" % self.NEED_BYTES, seen
        return None, seen

    # ---- the start
    def command(self):
        return ["tmux", "new-session", "-d", "-s", self.SESSION, "-c", str(self.root / "pkg"), "bash run_241_s08.sh"]

    def start(self):
        self.log("W_GPU1_BEFORE", json.dumps(self.processes()))
        rc = subprocess.run(self.command(), stdin=subprocess.DEVNULL).returncode
        self.log("W_STARTED tmux", self.SESSION, "rc", rc)
        t, queue_log = time.monotonic(), self.root / "run_s08/queue.log"
        while rc == 0 and time.monotonic() - t < self.CONFIRM_S:
            first = queue_log.read_text(errors="replace").splitlines()[:1] if queue_log.exists() else []
            if first and " ZQ_START " in first[0]:
                pid = first[0].split()[-1]
                alive = os.path.exists("/proc/" + pid)
                self.log("W_READ_BACK pid", pid, "alive", alive, "first line:", first[0])
                time.sleep(min(60, self.CONFIRM_S / 3))
                self.log("W_GPU1_AFTER", json.dumps(self.processes()))
                return 0 if alive else 4
            time.sleep(1)
        self.log("W_NOT_CONFIRMED the run did not show its first line: report")
        return 4

    def main(self):
        self.log("W_ARMED pid", os.getpid(), "limit_s", self.LIMIT_S, "poll_s", self.POLL_S, "need_mib", self.NEED_MIB, "after", self.LOG06)
        with open(self.root / "wait_decisions.jsonl", "a") as out:
            while True:
                why, seen = self.look()
                self.held = self.held + 1 if why is None else 0
                over = time.monotonic() - self.t0 >= self.LIMIT_S
                result = "limit reached, not started" if over else "start" if self.held == 2 else "holds, one more look" if why is None else "wait"
                out.write(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "why": why, "seen": seen, "result": result}, sort_keys=True) + "\n")
                out.flush()
                if (why, result) != self.last:
                    self.log("W_LOOK", result, "|", why or "all conditions hold", "|", json.dumps(seen, sort_keys=True))
                    self.last = (why, result)
                if over:
                    self.log("W_LIMIT not started, nothing was touched")
                    return 5
                if why and why.startswith("refused"):
                    self.log("W_REFUSED", why)
                    return 3
                if self.held == 2:
                    return self.start()
                time.sleep(self.POLL_S)


if __name__ == "__main__":
    sys.exit(Wait().main())
