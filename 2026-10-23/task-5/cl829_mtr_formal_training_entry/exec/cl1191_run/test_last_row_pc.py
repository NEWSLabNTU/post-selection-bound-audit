"""PC test of last_row_241.py with the fixtures of test_waiters_r2_pc.py. usage: python -I -B test_last_row_pc.py NEW_FOLDER"""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent; src = (H / "test_waiters_r2_pc.py").read_text(encoding="utf-8"); ns = {"__file__": str(H / "test_waiters_r2_pc.py"), "__name__": "fixtures"}; exec(compile(src[:src.index("\n# zero\n")], "fixtures", "exec"), ns)
w, world, go, later, case, alive, CR = (ns[k] for k in ("w", "world", "go", "later", "case", "alive", "CR")); sys.modules["waiters_241_r2"] = w; import importlib.util
s = importlib.util.spec_from_file_location("lr", H / "last_row_241.py"); L = importlib.util.module_from_spec(s); s.loader.exec_module(L); w.POLL_S = .05; w.LIMIT_S = 5; MAIN, G0, PAD, MO = "[z]ero_queue.py 241 ", "[z]ero_queue.py 241g0 ", "[p]ad3_s0.py", "cl1005_multiobj/[w]omd"
def ready(n, rel=True, g0="t G0_DONE\n", pad="t W4_END rc 0\n", end="RUN_241_END rc 0 x\n"):
    alive.clear(); x = world(n); C = x / "run_s06"; (C / "claims_given_back").mkdir(); (C / "queue.log").write_text("RUN_241_END rc 4 old\nt ZQ_START a\nt ZQ_DONE rows\n" + end); (x / "pos06/zero_g0.log").write_text("t G0_STARTED\n" + g0); (x / "pos06/pad_r2_job.log").write_text("t W4_START\n" + pad); (x / "pos06/release_g1.log").write_text("t RG_WAIT\n")
    q = x / "run_s06_gpu0/queue.log"; q.write_text(q.read_text() + "t ZQ_DONE rows\n")
    if rel: release(x)
    return x
def release(x): (x / "run_s06/claims" / w.GIVEN).rename(x / "run_s06/claims_given_back" / w.GIVEN)
st = lambda x: (x / "run_s06_gpu0/STARTS").read_text() if (x / "run_s06_gpu0/STARTS").exists() else ""
x = ready("free"); rc, o = go(L.main, x); case("free and nobody left: 241g0 is started once and followed to its end", rc == 0 and st(x) == "241g0\n" and "LR_END rc 0 done" in o, o)
x = ready("main"); alive.add(MAIN); t = later(lambda: (x / "run_s06/claims" / w.GIVEN).write_text("241-2 241 a\n")); rc, o = go(L.main, x); t.join(); case("the main queue is alive and takes the row: nothing is started", rc == 0 and st(x) == "" and "LR_TAKEN" in o, o)
x = ready("notyet", rel=False); sn = []; t = later(lambda: sn.append(st(x)), lambda: release(x)); rc, o = go(L.main, x); t.join(); case("not given back: waits; after the release it starts", rc == 0 and sn == [""] and st(x) == "241g0\n", o)
x = ready("pad", pad="t W4_RUN\n"); alive.add(PAD); sn = []; t = later(lambda: sn.append(st(x)), lambda: ((x / "pos06/pad_r2_job.log").write_text("t W4_END rc 0\n"), alive.discard(PAD))); rc, o = go(L.main, x); t.join(); case("the measurement runs on GPU0: waits for its end", rc == 0 and sn == [""] and st(x) == "241g0\n", o)
w.LIMIT_S = .4
for n, k, a in (("g0", {}, G0), ("mo", {}, MO), ("g0word", {"g0": ""}, None), ("padword", {"pad": ""}, None), ("badend", {"end": "RUN_241_END rc 4 x\n"}, None), ("noend", {"end": ""}, None)):
    x = ready("not_" + n, **k); a and alive.add(a); rc, o = go(L.main, x); case("a condition is missing (%s): not started, report at the limit" % n, rc == 4 and st(x) == "", o)
x = ready("stop", rel=False); (x / "pos06/release_g1.log").write_text("t RG_STOP x\n"); rc, o = go(L.main, x); case("the release was refused: ends, report", rc == 4 and st(x) == "" and "LR_STOP" in o, o); w.LIMIT_S = 5
x = ready("pkg"); (x / "pkg/zero_queue.py").write_bytes(b"#"); rc, o = go(L.main, x); case("a package file differs: not started", rc == 4 and st(x) == "" and "digest" in o, o)
r = ns["res"] if "res" in ns else ns["RES"]; print("TEST_LAST_ROW_PC %d of %d" % (sum(r), len(r)))
