"""CL1138 (supplement 02 to CL1124, CL1132, CL1123): waits on 241 until the Wayformer WOMD seed-07 noise chain on GPU1 is over, then starts run_241.sh
once, in tmux. Not to be armed before its digest is approved. usage: /usr/bin/python3 -I -B wait_241.py          (in tmux, by arm_241.sh)
Every condition is a literal below and is judged here, every POLL_S seconds; the start needs two looks in a row that hold:
  1 the chain is over: its waiter wrote EXIT.json with status "completed" (code_p7g/waiter.py line 234, its last statement; written after the last segment
    was sealed), and no process of the chain or of its re-arm program is alive. Status "failed" does not count: the re-arm program may move the folder
    aside and go on, so this program keeps waiting and says so.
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
    ROOT = "/home/thsxw/mtr_formal_241/cl1138_gpu1"
    CHAIN_EXIT = "/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/EXIT.json"
    CHAIN_WORDS = ("wf_p7_cl1020/waiter_s07_later", "wf_p7_cl1020/s07_rearm_chain")   # in the command line of every program of the chain
    GPU1 = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
    NEED_MIB = 12288            # measured: 6,702 MiB in use on 133 with this model at 128 rows per call, the largest batch here (ssh133_01_precheck.txt); 12,288 is the line of the MTR queues
    NEED_BYTES = 400_000_000_000   # the products of seed 06 are about 105 GB; the rest stays for others
    POLL_S = 60
    LIMIT_S = 54_000            # 15 h from arming. Basis: at 23:08 on 12-13 the chain had 27,195.8 s left at seed 06's measured durations (CL1121 ESTIMATE.txt); twice that
    SESSION = "mtr06_gpu1_run"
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

    def commands(self):
        out = []
        for p in Path("/proc").glob("[0-9]*/cmdline"):
            try:
                out.append(p.read_bytes().replace(b"\0", b" ").decode(errors="replace"))
            except OSError:
                pass
        return out

    def session_exists(self):
        return subprocess.run(["tmux", "has-session", "-t", "=" + self.SESSION], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0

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
            try:
                seen["chain"] = json.loads(Path(self.CHAIN_EXIT).read_bytes())["status"]
            except FileNotFoundError:
                seen["chain"] = "no EXIT.json"
            seen["chain_programs"] = sum(any(w in c for w in self.CHAIN_WORDS) for c in self.commands())
            seen["free_mib"] = int(self.smi("--query-gpu=memory.free")[0])
            seen["free_bytes"] = shutil.disk_usage(self.root).free
            seen["exists"] = [n for n in ("run_s06", "out") if os.path.lexists(self.root / n)] + (["tmux " + self.SESSION] if self.session_exists() else [])
        except (OSError, ValueError, KeyError, TypeError, IndexError, subprocess.SubprocessError) as exc:
            return "a reading failed: %s" % type(exc).__name__, seen
        if seen["exists"]:
            return "refused: exists already: " + ", ".join(seen["exists"]), seen
        if seen["chain"] != "completed":
            return "the Wayformer 07 chain is not over (%s)" % seen["chain"], seen
        if seen["chain_programs"]:
            return "a program of the Wayformer 07 chain is still alive", seen
        if seen["free_mib"] < self.NEED_MIB:
            return "GPU1 has less than %d MiB free" % self.NEED_MIB, seen
        if seen["free_bytes"] < self.NEED_BYTES:
            return "the disk has less than %d bytes free" % self.NEED_BYTES, seen
        return None, seen

    # ---- the start
    def command(self):
        return ["tmux", "new-session", "-d", "-s", self.SESSION, "-c", str(self.root / "pkg"), "bash run_241.sh"]

    def start(self):
        self.log("W_GPU1_BEFORE", json.dumps(self.processes()))
        rc = subprocess.run(self.command(), stdin=subprocess.DEVNULL).returncode
        self.log("W_STARTED tmux", self.SESSION, "rc", rc)
        t, queue_log = time.monotonic(), self.root / "run_s06/queue.log"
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
        self.log("W_ARMED pid", os.getpid(), "limit_s", self.LIMIT_S, "poll_s", self.POLL_S, "need_mib", self.NEED_MIB, "chain", self.CHAIN_EXIT)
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
