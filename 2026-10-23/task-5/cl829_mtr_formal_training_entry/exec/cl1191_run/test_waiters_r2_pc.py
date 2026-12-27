"""PC test of waiters_241_r2.py with the real zero_queue.py and claim_row.py; the card, pgrep and the computing steps are stand-ins. usage: python -I -B test_waiters_pc.py NEW_FOLDER"""
import contextlib, hashlib, importlib.util, io, json, shutil, sys, threading, time, types
from pathlib import Path
H = Path(__file__).resolve().parent; PKG = H.parent / "cl1138_gpu1/build_03/pkg_241"
s = importlib.util.spec_from_file_location("w", H / "waiters_241_r2.py"); w = importlib.util.module_from_spec(s); s.loader.exec_module(w)
sys.path.insert(0, str(PKG)); import claim_row as CR
ROOT, res, alive = Path(sys.argv[1]).resolve(), [], set(); ROOT.mkdir(parents=True); w.POLL_S = .02; w.running = lambda p: p in alive
G0, G1, PQ, MO = "[z]ero_queue.py 241g0 ", "[z]ero_queue.py 241g1 ", "pos06/pkg/[p]os_queue.py", "cl1005_multiobj/[w]omd"
def case(n, ok, note=""): res.append(bool(ok)); print("CASE", "PASS" if ok else "FAIL", n, "|", str(note).replace("\n", " / ")[-300:], flush=True)
LIM = "t ZQ_STOP the card, the space or HOLD did not let the next step start for 21600 s : report\n"
FAKE = '''import sys, pathlib, json
c = json.load(open(sys.argv[2])); W = pathlib.Path(c["work"]); n = W / "STARTS"; n.write_text((n.read_text() if n.exists() else "") + sys.argv[1] + "\\n")
print("t ZQ_START host 241g0 pid 2"); print(open(W / "SAY").read(), end="")
'''
TABLE = "".join(r + "\n" for r in ["order 06"] + ["zero 06 %d %d" % (a, min(a + 750, 5858)) for a in range(0, 5858, 750)]).encode()
assert hashlib.sha256(TABLE).hexdigest() == "924723f5b44e84de11d40a772156336a87dbf4555b8bb6d7f1e0f6b3c51743d6"   # the table of 241
def world(name, done=True):
    x = ROOT / name
    for d in ("pos06/pkg", "run_s06/claims", "run_s06_gpu0", "run_s06_gpu1b/ledgers", "pkg", "fix_cert32_r2", "out/s06_zero/zero/writing_241g1"): (x / d).mkdir(parents=True)
    for g in w.SEGS: (x / "out/s06_curves/amp3_3p0m" / g).mkdir(parents=True); (x / "out/s06_curves/amp3_3p0m" / g / "SEG_VERIFIED.json").write_text("{}")
    (x / "pos06/rows.log").write_text("t PQ_START a\n" + ("t PQ_DONE rows 8\n" if done else ""))
    (x / "run_s06_gpu0/HOLD").write_text("x"); (x / "run_s06_gpu0/queue.log").write_text("t ZQ_START host 241g0\nt ZQ_CLAIMED 1 zero 06 0 750\nt ZQ_HOLD paused by the file HOLD\n")
    (x / "run_s06_gpu0/SAY").write_text("t ZQ_DONE rows\n"); (x / "pkg/zero_queue.py").write_bytes(FAKE.encode())
    (x / "pkg/PACKAGE_SHA256_R4.txt").write_text("%s  zero_queue.py\n" % hashlib.sha256((x / "pkg/zero_queue.py").read_bytes()).hexdigest())
    (x / "fix_cert32_r2/CONFIG_241_GPU0.json").write_text(json.dumps({"work": str(x / "run_s06_gpu0")}))
    (x / "run_s06/TABLE.txt").write_bytes(TABLE)
    for r, t in (("order__06", "241-1 241 a"), ("zero__06__0__750", "241g0-1 241g0 a"), ("zero__06__750__1500", "241g1-1 241g1 a"), ("zero__06__1500__2250", "241g1-2 241g1 a")): (x / "run_s06/claims" / r).write_text(t + "\n")
    (x / "run_s06_gpu1b/queue.log").write_text("t ZQ_START a\nt ZQ_CLAIMED 2 zero 06 1500 2250\n" + LIM)
    return x
def go(f, x):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = f(x)
    return rc, b.getvalue()
def later(*acts):
    def run():
        for a in acts: time.sleep(.15); a()
    t = threading.Thread(target=run); t.start(); return t
# zero
alive.clear(); x = world("g0_alive", done=False); alive.update({G0, PQ}); log, hold = x / "run_s06_gpu0/queue.log", x / "run_s06_gpu0/HOLD"; seen = []
t = later(lambda: seen.append(hold.exists()), lambda: (x / "pos06/rows.log").write_text("t PQ_START a\nt PQ_DONE rows 8\n"), lambda: seen.append(hold.exists()), lambda: alive.discard(PQ), lambda: seen.append(hold.exists()), lambda: (log.write_text(log.read_text() + "t ZQ_DONE rows\n"), alive.discard(G0)))
rc, o = go(w.zero, x); t.join(); case("241g0 alive: HOLD stays until the rows are done and their queue is gone, then it goes on by itself and is not started", rc == 0 and seen == [True, True, False] and "G0_DONE" in o and not (x / "run_s06_gpu0/STARTS").exists() and (x / "run_s06_gpu0/HOLD_20261214_lifted_by_CL1190").is_file(), o)
alive.clear(); x = world("g0_gone"); p = x / "run_s06_gpu0/queue.log"; p.write_text(p.read_text() + LIM + "RUN_241_GPU0_END rc 4 x\n"); rc, o = go(w.zero, x)
case("241g0 ended by its limit: HOLD renamed, started once, its end is followed", rc == 0 and (x / "run_s06_gpu0/STARTS").read_text() == "241g0\n" and not (x / "run_s06_gpu0/HOLD").exists() and o.index("G0_HOLD_RENAMED") < o.index("G0_STARTED") < o.index("G0_DONE") and "RUN_241_GPU0_END rc 0" in p.read_text(), o)
alive.clear(); x = world("g0_race"); p = x / "run_s06_gpu0/queue.log"; alive.add(G0); t = later(lambda: (p.write_text(p.read_text() + LIM), alive.discard(G0))); rc, o = go(w.zero, x); t.join()
case("the limit strikes just after HOLD was renamed: started once", rc == 0 and (x / "run_s06_gpu0/STARTS").read_text() == "241g0\n", o)
alive.clear(); x = world("g0_twice"); p = x / "run_s06_gpu0/queue.log"; p.write_text(p.read_text() + LIM); (x / "run_s06_gpu0/SAY").write_text(LIM); rc, o = go(w.zero, x)
case("ends by the limit again: reported, no second start", rc == 4 and "G0_STOP" in o and (x / "run_s06_gpu0/STARTS").read_text() == "241g0\n", o)
for n, what in (("g0_check", "t ZQ_STOP zero 06 0 750: ['ZERO_CHECK_FAILED x'] : report\n"), ("g0_none", "")):
    x = world(n); p = x / "run_s06_gpu0/queue.log"; p.write_text(p.read_text() + what); rc, o = go(w.zero, x); case("another end (%s): reported, not started" % n, rc == 4 and "G0_STOP" in o and not (x / "run_s06_gpu0/STARTS").exists(), o)
x = world("g0_pkg"); p = x / "run_s06_gpu0/queue.log"; p.write_text(p.read_text() + LIM); (x / "pkg/zero_queue.py").write_bytes(b"#\n" + FAKE.encode()); rc, o = go(w.zero, x); case("a package file differs: not started", rc == 4 and "package digest" in o and not (x / "run_s06_gpu0/STARTS").exists(), o)
# release
tab = hashlib.sha256(TABLE).hexdigest()
x = world("rg"); alive.add(G1); t = later(lambda: alive.discard(G1)); rc, o = go(w.release, x); t.join(); C = x / "run_s06"
case("241g1 ended by its limit: the claim is put aside and the next instance gets this row", rc == 0 and "RG_RELEASED" in o and (C / "claims_given_back" / w.GIVEN).read_text() == "241g1-2 241g1 a\n" and CR.take("241g0-2", "241g0", tab, C) == "CLAIMED zero 06 1500 2250" and (C / "claims/zero__06__750__1500").is_file(), o)
def bad(n, ch, word):
    x = world(n); ch(x); rc, o = go(w.release, x); case("release refused: " + word, rc == 4 and word in o and not (x / "run_s06/claims_given_back").exists(), o)
bad("rg_folder", lambda x: (x / "out/s06_zero/zero/writing_241g1/seg_1500_2250").mkdir(), "seg_1500_2250 exists"); bad("rg_final", lambda x: (x / "out/s06_zero/zero/seg_1500_2250").mkdir(), "seg_1500_2250 exists")
bad("rg_led", lambda x: (x / "run_s06_gpu1b/ledgers/zero_06_seg_1500_2250").mkdir(), "seg_1500_2250 exists"); bad("rg_name", lambda x: (x / "run_s06/claims" / w.GIVEN).write_text("241-2 241 a\n"), "not in the name of 241g1")
bad("rg_stop", lambda x: (x / "run_s06_gpu1b/queue.log").write_text("t ZQ_START a\nt ZQ_STOP zero 06 750 1500: V : report\n"), "ended otherwise")
# pad
QF = "import os, sys\nclass Stop(Exception): pass\nclass Queue:\n    def __init__(s, h, c): s.c = c\n    def card(s, n): pass\n    def argv(s, seed, p, a, x): return [sys.executable, str(p)] + a\n    def env(s, seed, e): return dict(os.environ, CARD=s.c['gpu_uuid'], **e)\n"
def padworld(n):
    x = world(n); (x / "pos06/pkg/CONFIG_POS06.json").write_text(json.dumps({"runtime": {"06": str(x)}})); (x / "pos06/pkg/zero_queue.py").write_text(QF); shutil.copyfile(H.parent / "cl1172_pad/pad_s0.py", x / "pos06/pad3_s0.py"); (x / "pos06/zero_g0.log").write_text("t G0_START\nt G0_WAIT nothing\n"); return x
x = padworld("pad"); real = w.subprocess.run; calls = []
w.subprocess.run = lambda a, **k: (calls.append((a, k["env"]["CARD"], k["env"]["LOOK_OUT"])), types.SimpleNamespace(returncode=0))[1]
sys.modules.pop("zero_queue", None); alive.clear(); alive.update({G0}); g = x / "pos06/zero_g0.log"; seen = []
t = later(lambda: seen.append(len(calls)), lambda: g.write_text("t G0_STARTED\nt G0_DONE\n"), lambda: seen.append(len(calls)), lambda: (alive.add(MO), alive.discard(G0)), lambda: seen.append(len(calls)), lambda: alive.discard(MO)); rc, o = go(w.pad, x); t.join()
case("the measurement waits for G0_DONE, for the end of 241g0 and of a multi-object run; then starts once on GPU0 (no word about the twin)", rc == 0 and seen == [0, 0, 0] and len(calls) == 1 and calls[0][1] == w.GPU0 and calls[0][2].replace("\\", "/").endswith("pos06/pad3/S0.txt") and "twin" not in o, o)
x = padworld("pad_bytes"); (x / "pos06/zero_g0.log").write_text("t G0_DONE\n"); (x / "pos06/pad3_s0.py").write_bytes(b"#"); calls.clear(); sys.modules.pop("zero_queue", None); rc, o = go(w.pad, x); case("another pad3_s0.py: not started", rc == 4 and not calls and "digest" in o, o)
x = padworld("old_first"); (x / "pos06/zero_g0.log").write_text("t G0_DONE\n"); (x / "pos06/pad3").mkdir(); calls.clear(); sys.modules.pop("zero_queue", None); rc, o = go(w.pad, x); case("the old waiter was first (pad3 exists): one line, exit 0, nothing started", rc == 0 and not calls and "W4_LEFT" in o, o)
x = padworld("new_first"); (x / "pos06/zero_g0.log").write_text("t G0_DONE\n"); calls.clear(); sys.modules.pop("zero_queue", None); rc, o = go(w.pad, x); one = len(calls)
so = importlib.util.spec_from_file_location("old3", H.parent / "cl1186_run/wait_pad3.py"); old3 = importlib.util.module_from_spec(so); so.loader.exec_module(old3); old3.missing = lambda *a: []; sys.modules.pop("zero_queue", None)
try: old3.main(x); left = "ran"
except FileExistsError: left = "FileExistsError"
case("the new waiter was first: the old one then ends at its mkdir; one measurement in all", rc == 0 and one == 1 and len(calls) == 1 and left == "FileExistsError", (one, len(calls), left))
calls.clear()
x = padworld("pad_stop"); (x / "pos06/zero_g0.log").write_text("t G0_STOP x\n"); w.LIMIT_S = .1; rc, o = go(w.pad, x); case("zero rows stopped: named, not started", rc == 4 and "STOPPED" in o and not calls, o)
print("TEST_WAITERS_PC %d of %d" % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
