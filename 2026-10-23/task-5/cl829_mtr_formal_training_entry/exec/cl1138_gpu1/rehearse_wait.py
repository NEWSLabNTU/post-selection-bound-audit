"""Rehearsal of wait_241.py (CL1138 G-2, G-3, G-5) in a folder of its own.   usage: python3 -I -B rehearse_wait.py NEW_FOLDER [real]
Each case takes the class of the waiter and changes only what the case is about. With "real" (on 241) the readings of the card, the process list and tmux are
the real ones, the chain of the first case is the real one, and the start runs the real run_241.sh (its root replaced by the case's folder) with a stand-in
zero_queue.py that only prints; no model, no card memory is used.
Without it (PC) they are replaced by fixed values."""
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
import wait_241 as M

TOP = Path(sys.argv[1]).resolve()
TOP.mkdir(parents=True)
RES = []
HERE = Path(__file__).resolve().parent
STUB = "import os, sys, time\nprint(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'ZQ_START host', sys.argv[1], 'pid', os.getpid(), flush=True)\ntime.sleep(40)\nprint(time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'STAND_IN_END', flush=True)\n"


def case(name, ok, w):
    RES.append(bool(ok))
    print("WCASE", "PASS" if ok else "FAIL", name, "|", " / ".join(w.lines[-3:])[-600:], flush=True)


def make(name, **change):
    root = TOP / name
    (root / "pkg").mkdir(parents=True)
    if REAL:
        body = (HERE / "run_241.sh").read_text()
        assert body.count(M.Wait.ROOT) == 1
        files = {"run_241.sh": body.replace(M.Wait.ROOT, str(root)), "zero_queue.py": STUB, **{n: (HERE / n).read_text() for n in ("claim_row.py", "TABLE_241.txt", "CONFIG_241.json")}}
        for n, x in files.items():
            (root / "pkg" / n).write_text(x)
        (root / "pkg/PACKAGE_SHA256.txt").write_text("".join("%s  %s\n" % (hashlib.sha256(x.encode()).hexdigest(), n) for n, x in files.items()))
    chain = root / "EXIT.json"

    class W(M.Wait):
        ROOT, CHAIN_EXIT, CHAIN_WORDS, SESSION = str(root), str(chain), ("no_program_has_these_words_%s" % name,), "mtr06_rehearsal_" + name
        POLL_S, LIMIT_S, CONFIRM_S, NEED_MIB, NEED_BYTES, free = 1, 12, 20, 1, 1, 30000
        started = 0

        def __init__(self):
            super().__init__()
            self.lines = []

        def log(self, *a):
            self.lines.append(" ".join(str(x) for x in a))

        def command(self):
            type(self).started += 1
            return super().command()
        if not REAL:
            def smi(self, *query):
                return [str(self.free)] if "free" in query[0] else ["77, 6702"]

            def commands(self):
                return ["python waiter.py"]

            def session_exists(self):
                return False

            def processes(self):
                return ["77 x 6702 MiB"]
    for k, v in change.items():
        setattr(W, k, v)
    return W, chain


def over(chain, status="completed"):
    chain.write_text(json.dumps({"status": status, "time": "x"}) + "\n")


if REAL:   # the real chain is running now: the real literals must not let anything start
    W, chain = make("real_chain", CHAIN_EXIT=M.Wait.CHAIN_EXIT, CHAIN_WORDS=M.Wait.CHAIN_WORDS, LIMIT_S=3, NEED_MIB=M.Wait.NEED_MIB, NEED_BYTES=M.Wait.NEED_BYTES)
    w = W()
    rc = w.main()
    case("G-2 the real Wayformer 07 chain is still running: nothing is started", rc == 5 and W.started == 0 and any("is not over" in x for x in w.lines), w)
W, chain = make("chain_runs", LIMIT_S=3)
w = W()
rc = w.main()
case("G-2 the chain has no end record: nothing is started", rc == 5 and W.started == 0 and "no EXIT.json" in str(w.lines), w)
W, chain = make("chain_failed", LIMIT_S=3)
over(chain, "failed")
w = W()
rc = w.main()
case("G-2 the chain ended with status failed (its re-arm may go on): nothing is started", rc == 5 and W.started == 0 and "(failed)" in str(w.lines), w)
W, chain = make("chain_alive", LIMIT_S=3, CHAIN_WORDS=("python",))
over(chain)
w = W()
rc = w.main()
case("G-2 end record there, a program of the chain still alive: nothing is started", rc == 5 and W.started == 0 and "still alive" in str(w.lines), w)
W, chain = make("memory", LIMIT_S=3, NEED_MIB=M.Wait.NEED_MIB if REAL else 31000)
over(chain)
w = W()
rc = w.main()
case("G-2 free memory below the line: nothing is started", rc == 5 and W.started == 0 and "MiB free" in str(w.lines), w)
W, chain = make("space", LIMIT_S=3, NEED_BYTES=10 ** 17)
over(chain)
w = W()
rc = w.main()
case("G-2 not enough space: nothing is started", rc == 5 and W.started == 0 and "bytes free" in str(w.lines), w)
W, chain = make("exists")
over(chain)
(TOP / "exists/run_s06").mkdir()
w = W()
rc = w.main()
case("G-2 the run folder exists: refused at once", rc == 3 and W.started == 0 and "W_REFUSED" in w.lines[-1], w)
W, chain = make("reading", LIMIT_S=3)
chain.write_text("{half")
w = W()
rc = w.main()
case("G-2 a half-written end record: a failed reading never holds", rc == 5 and W.started == 0 and "a reading failed" in str(w.lines), w)
W, chain = make("limit", LIMIT_S=0)
over(chain)
w = W()
rc = w.main()
case("G-3 the limit is reached while every condition holds: nothing is started, a record stays", rc == 5 and W.started == 0 and "limit reached" in (TOP / "limit/wait_decisions.jsonl").read_text(), w)
if REAL:
    W, chain = make("start", LIMIT_S=60)
    threading.Thread(target=lambda: (time.sleep(4), over(chain)), daemon=True).start()
    w = W()
    rc = w.main()
    looks = [json.loads(x)["result"] for x in (TOP / "start/wait_decisions.jsonl").read_text().splitlines()]
    case("G-5 the chain ends while it waits: two looks that hold, one start in tmux, process number and first line read back, card before and after", rc == 0 and W.started == 1 and looks[-2:] == ["holds, one more look", "start"] and looks[0] == "wait"
         and any("W_READ_BACK" in x and "alive True" in x for x in w.lines) and any("W_GPU1_BEFORE" in x for x in w.lines) and any("W_GPU1_AFTER" in x for x in w.lines), w)
    case("G-5 the real run_241.sh made its folders, checked its package, placed the claim table and wrote one log", (TOP / "start/out").is_dir() and (TOP / "start/run_s06/TABLE.txt").read_bytes() == (HERE / "TABLE_241.txt").read_bytes()
         and (TOP / "start/run_s06/claim_row.py").is_file() and " ZQ_START host 241 pid " in (TOP / "start/run_s06/queue.log").read_text(), w)
    w2 = W()
    rc = w2.main()
    case("G-2 armed a second time after the start: refused", rc == 3 and W.started == 1, w2)
    W, chain = make("digest", LIMIT_S=60)
    over(chain)
    (TOP / "digest/pkg/CONFIG_241.json").write_text("{}")
    w = W()
    rc = w.main()
    case("the package was changed after its digests were taken: run_241.sh refuses, nothing runs, the waiter says so", rc == 4 and not (TOP / "digest/run_s06").exists() and "W_NOT_CONFIRMED" in w.lines[-1], w)
print("REHEARSE_WAIT", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
