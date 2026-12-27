"""PC rehearsal of extra_cert32.py with the real programs (zero_queue.py, cert_check.py, host_check.py) on the synthetic world of pc_world.py, stand-in model, seed 06 in the
place of seed 08.   usage: python -B test_extra_pc.py NEW_FOLDER"""
import hashlib
import json
import sys
import threading
import time
from pathlib import Path

X = Path(__file__).resolve().parent
E = X.parent.parent
sys.path[:0] = [str(E / "cl1123_zero"), str(X)]
import pc_world as W

ROOT, sys.argv[1] = Path(sys.argv[1]).resolve(), str(E / "cl1123_zero")
import extra_cert32 as M

ROOT.mkdir(parents=True)
RES = []
W.build(ROOT, 40)
RT = ROOT / "rt"
RUN = "import json, os, subprocess, sys\nf = json.load(open(%r)).get(%r, 'none')\nos.environ['PYTHONPATH'] = %r\nsys.exit(subprocess.call([sys.executable, '-B', %r, 'call', %r, f, %r] + sys.argv[1:]))\n"
M.Extra.SEED, M.Extra.ROW = "06", "order__06"


def stamp(ago=0):
    return time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(time.time() - ago))


def case(name, ok, x):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", " / ".join(x.lines[-2:])[-420:], flush=True)


def make(name, owner, log, fault="none", limit=600):
    home = ROOT / name / "pkg"
    (home / "claims").mkdir(parents=True)
    (home / "FAULTS.json").write_text(json.dumps({"cert_check": fault}))
    for p in ("cert_check", "host_check"):
        (home / (p + ".py")).write_text(RUN % (str(home / "FAULTS.json"), p, str(ROOT / "tree/tools"), str(ROOT / "tree/tools/pc_world.py"), p, str(RT)))
    if owner:
        (home / "claims/order__06").write_text("%s-2 %s %s\n" % (owner, owner, stamp()))
    (home / "queue.log").write_text("".join(x + "\n" for x in log))
    c = {"home": str(home), "out_root": str(ROOT), "floor_bytes": 1, "need_order": 1, "gpu_uuid": "GPU-A", "user": "x", "dense_pattern": None, "python": sys.executable, "runtime": {"06": str(RT)},
         "ref_cert": {"06": str(RT / "ref_cert")}, "retry_s": 0.2, "gap_s": 0.01, "poll_s": 0.2, "every_s": 0}
    new = ROOT / name / "extra"
    new.mkdir()

    class P(M.Extra):
        LIMIT_S, free = limit, 20000

        def __init__(self):
            super().__init__(c, new)
            self.lines = []

        def log(self, *a):
            self.lines.append(" ".join(str(x) for x in a))

        def free_mib(self):
            return self.free
    return P(), home, new


def tree(home):
    return {str(p.relative_to(home)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(home.rglob("*")) if p.is_file()}


START = stamp(5000) + " ZQ_START host 139 pid 1"
INSIDE = [START, stamp(900) + " ZQ_CLAIMED 2 zero 07 0 750", stamp(890) + " ZQ_STEP 07_seg_0000_0750 log a.log"]
x, home, new = make("mine", "139", INSIDE)
rc = x.go()
case("139 claimed 08 itself: not needed, nothing computed", rc == 0 and "EXTRA_NOT_NEEDED" in x.lines[-1] and not list(new.rglob("cert32_*")), x)
x, home, new = make("other", "241", INSIDE)
case("a claim of another host than 133 and 139 is refused", x.go() == 3 and not list(new.rglob("cert32_*")), x)
x, home, new = make("nobody", None, INSIDE, limit=1)
case("nobody claimed until the limit: ends, nothing computed", x.go() == 5 and not list(new.rglob("cert32_*")), x)
for name, log in (("just_begun", [START, stamp(30) + " ZQ_STEP 07_seg_0000_0750 log a.log"]), ("between", INSIDE + [stamp(3) + " ZQ_STEP_END 07_seg_0000_0750 rc 0 x"]), ("not_turned", [START, stamp(300) + " ZQ_WAIT the 80 shared rows (running)"]), ("no_log", [])):
    x, home, new = make(name, "133", log, limit=2)
    case("the card has room but the queue of 139 may take it (%s): not started" % name, x.go() == 5 and not list(new.rglob("cert32_*")) and any("may be about to start" in y for y in x.lines), x)
x, home, new = make("full", "133", INSIDE, limit=600)
x.free = 12287
t = threading.Thread(target=lambda: setattr(x, "rc", x.go()))
t.start()
time.sleep(2)
waited = not list(new.rglob("cert32_*")) and any("ZQ_CARD" in y for y in x.lines)
before = tree(home)
x.free = 12288
t.join()
r = json.loads((new / "cert32_139_01/CERT32_RESULT.json").read_text())
case("12287 MiB free: waits; 12288 MiB twice: computes, 32 of 32 bitwise, the queue's folder is unchanged", waited and x.rc == 0 and r["summary"]["windows_pass"] == 32 and r["summary"]["controls_failed_as_required"] and tree(home) == before
     and json.loads((new / "HOST_CHECK_certificate_139.json").read_text())["pass"], x)
x, home, new = make("done", "133", INSIDE + [stamp(3) + " ZQ_STEP_END 07_seg_0000_0750 rc 0 x", stamp(1) + " ZQ_DONE rows done on this host: 3"])
case("the queue of 139 is over: computes", x.go() == 0, x)
x, home, new = make("bit", "133", INSIDE, fault="one_bit")
rc = x.go()
r = json.loads((new / "cert32_139_01/CERT32_RESULT.json").read_text())
case("one bit of one action differs: EXTRA_FAILED, exit 4", rc == 4 and r["summary"]["windows_pass"] == 31 and "EXTRA_FAILED" in x.lines[-1], x)
print("TEST_EXTRA_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
