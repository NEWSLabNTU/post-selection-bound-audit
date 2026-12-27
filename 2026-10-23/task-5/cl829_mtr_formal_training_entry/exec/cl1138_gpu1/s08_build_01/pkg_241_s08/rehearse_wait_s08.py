"""Rehearsal of wait_241_s08.py (CL1154 section 2) in a folder of its own.   usage: python3 -I -B rehearse_wait_s08.py NEW_FOLDER [real]
Each case takes the class of the waiter and changes only what the case is about. With "real" (on 241) the readings of the card and tmux are the real ones, the first case looks at
the real run of seed 06, and the start runs the real run_241_s08.sh (its root replaced by the case's folder) with a stand-in s08_run.py that only prints; no model, no card
memory is used. Without it (PC) they are replaced by fixed values."""
import hashlib
import json
import sys
import threading
import time
import types
from pathlib import Path

REAL = len(sys.argv) > 2 and sys.argv[2] == "real"
if not REAL:
    sys.modules.setdefault("pwd", types.ModuleType("pwd"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wait_241_s08 as M

TOP = Path(sys.argv[1]).resolve()
TOP.mkdir(parents=True)
RES = []
HERE = Path(__file__).resolve().parent
STUB = "import os, sys, time\nprint(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'ZQ_START host 241 pid', os.getpid(), flush=True)\ntime.sleep(40)\nprint(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'STAND_IN_END', flush=True)\n"


def case(name, ok, w):
    RES.append(bool(ok))
    print("WCASE", "PASS" if ok else "FAIL", name, "|", " / ".join(w.lines[-3:])[-600:], flush=True)


def make(name, log=None, **change):
    root = TOP / name
    (root / "pkg").mkdir(parents=True)
    if REAL:
        body = (HERE / "run_241_s08.sh").read_text()
        assert body.count(M.Wait.ROOT) == 1
        files = {"run_241_s08.sh": body.replace(M.Wait.ROOT, str(root)), "s08_run.py": STUB, **{n: (HERE / n).read_text() for n in ("claim_row.py", "CONFIG_241_S08.json")}}
        for n, x in files.items():
            (root / "pkg" / n).write_text(x)
        (root / "pkg/PACKAGE_SHA256.txt").write_text("".join("%s  %s\n" % (hashlib.sha256(x.encode()).hexdigest(), n) for n, x in files.items()))
    log06 = root / "queue06.log"
    if log is not None:
        log06.write_text(log)

    class W(M.Wait):
        ROOT, LOG06, SESSION06, SESSION = str(root), str(log06), "mtr06_no_such_session_" + name, "mtr08_rehearsal_" + name
        POLL_S, LIMIT_S, CONFIRM_S, NEED_MIB, NEED_BYTES, free, sessions = 1, 12, 20, 1, 1, 30000, ()
        started = 0

        def __init__(self):
            super().__init__()
            self.lines = []

        def log(self, *a):
            self.lines.append(" ".join(str(x) for x in a))

        def command(self):
            type(self).started += 1
            return super().command() if REAL else [sys.executable, "-c", "pass"]
        if not REAL:
            def smi(self, *query):
                return [str(self.free)] if "free" in query[0] else ["77, 6702"]

            def session_exists(self, name=None):
                return (name or self.SESSION) in self.sessions

            def processes(self):
                return ["77 x 6702 MiB"]
    for k, v in change.items():
        setattr(W, k, v)
    return W, log06


RUN, END = "2026-12-14T11:00:00+0800 ZQ_START host 241 pid 5\n", "2026-12-14T14:00:00+0800 ZQ_DONE rows done on this host: 9\nRUN_241_END rc %d 2026-12-14T14:00:01+08:00\n"
if REAL:   # seed 06 is waiting or running now: the real literals must not let anything start
    W, _ = make("real_06", LOG06=M.Wait.LOG06, SESSION06=M.Wait.SESSION06, LIMIT_S=3, NEED_MIB=M.Wait.NEED_MIB, NEED_BYTES=M.Wait.NEED_BYTES)
    w = W()
    rc = w.main()
    case("the real run of seed 06 is not over: nothing is started (when it is over already, this case says so)", (rc == 5 and W.started == 0 and any("is not over" in x for x in w.lines)) or M.Wait.run06(w) == "rc 0", w)
for name, log, want in (("not_started", None, "not started"), ("running", RUN, "running")):
    W, _ = make(name, log, LIMIT_S=3)
    w = W()
    rc = w.main()
    case("seed 06 is %s: nothing is started" % want, rc == 5 and W.started == 0 and "(%s)" % want in str(w.lines), w)
W, _ = make("rc4", RUN + END % 4)
w = W()
rc = w.main()
case("seed 06 ended with rc 4: refused at once", rc == 3 and W.started == 0 and "ended with rc 4" in w.lines[-1], w)
if not REAL:
    W, _ = make("session", RUN + END % 0, LIMIT_S=3, sessions=("mtr06_no_such_session_session",))
    w = W()
    rc = w.main()
    case("the end line is there, the tmux session of seed 06 too: nothing is started", rc == 5 and W.started == 0 and "is not over" in str(w.lines), w)
W, _ = make("memory", RUN + END % 0, LIMIT_S=3, **({"NEED_MIB": 10 ** 6} if REAL else {"NEED_MIB": M.Wait.NEED_MIB, "free": M.Wait.NEED_MIB - 1}))
w = W()
rc = w.main()
case("free memory below the line: nothing is started", rc == 5 and W.started == 0 and "MiB free" in str(w.lines), w)
W, _ = make("space", RUN + END % 0, LIMIT_S=3, NEED_BYTES=10 ** 17)
w = W()
rc = w.main()
case("not enough space: nothing is started", rc == 5 and W.started == 0 and "bytes free" in str(w.lines), w)
W, _ = make("exists", RUN + END % 0)
(TOP / "exists/run_s08").mkdir()
w = W()
rc = w.main()
case("the run folder exists: refused at once", rc == 3 and W.started == 0 and "W_REFUSED" in w.lines[-1], w)
W, _ = make("limit", RUN + END % 0, LIMIT_S=0)
w = W()
rc = w.main()
case("the limit is reached while every condition holds: nothing is started, a record stays", rc == 5 and W.started == 0 and "limit reached" in (TOP / "limit/wait_decisions.jsonl").read_text(), w)
W, log06 = make("start", RUN, LIMIT_S=60, **({} if REAL else {"CONFIRM_S": 2}))
threading.Thread(target=lambda: (time.sleep(4), log06.write_text(RUN + END % 0)), daemon=True).start()
w = W()
rc = w.main()
looks = [json.loads(x)["result"] for x in (TOP / "start/wait_decisions.jsonl").read_text().splitlines()]
two = W.started == 1 and looks[-2:] == ["holds, one more look", "start"] and looks[0] == "wait"
if REAL:
    case("seed 06 ends while it waits: two looks that hold, one start in tmux, process number and first line read back, card before and after", rc == 0 and two
         and any("W_READ_BACK" in x and "alive True" in x for x in w.lines) and any("W_GPU1_BEFORE" in x for x in w.lines) and any("W_GPU1_AFTER" in x for x in w.lines), w)
    case("the real run_241_s08.sh made its folders, checked its package and wrote one log", (TOP / "start/out").is_dir() and (TOP / "start/run_s08/claim_row.py").is_file()
         and " ZQ_START host 241 pid " in (TOP / "start/run_s08/queue.log").read_text(), w)
    w2 = W()
    rc = w2.main()
    case("armed a second time after the start: refused", rc == 3 and W.started == 1, w2)
    W, _ = make("digest", RUN + END % 0, LIMIT_S=60)
    (TOP / "digest/pkg/CONFIG_241_S08.json").write_text("{}")
    w = W()
    rc = w.main()
    case("the package was changed after its digests were taken: run_241_s08.sh refuses, nothing runs, the waiter says so", rc == 4 and not (TOP / "digest/run_s08").exists() and "W_NOT_CONFIRMED" in w.lines[-1], w)
else:
    case("seed 06 ends while it waits: two looks that hold, one start (the stand-in shows no first line: W_NOT_CONFIRMED, exit 4)", rc == 4 and two and "W_NOT_CONFIRMED" in w.lines[-1], w)
print("REHEARSE_WAIT_S08", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
