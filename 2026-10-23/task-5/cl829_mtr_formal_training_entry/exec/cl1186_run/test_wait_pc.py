"""PC test of missing() and of the start in wait_pad3.py. usage: python -I -B test_wait_pc.py NEW_FOLDER"""
import importlib.util, sys, types
from pathlib import Path
s = importlib.util.spec_from_file_location("w", Path(__file__).with_name("wait_pad3.py")); w = importlib.util.module_from_spec(s); s.loader.exec_module(w)
X = Path(sys.argv[1]); (X / "pos06/pkg").mkdir(parents=True); (X / "run_s06").mkdir()
res = []
def case(n, ok): res.append(bool(ok)); print("CASE", "PASS" if ok else "FAIL", n)
rows, twin, alive = X / "pos06/rows.log", X / "run_s06/queue.log", set()
run = lambda p: p in alive
rows.write_text("t PQ_START 241p0\n"); twin.write_text("t ZQ_STEP_END 06_order_formal rc 0 x\nt ZQ_STEP 06_order_certificate log\n")
case("nothing done: rows and twin", w.missing(X, run) == ["rows 0 of 8", "twin"])
for g in w.SEGS:
    d = X / "out/s06_curves/amp3_3p0m" / g; d.mkdir(parents=True)
    if g != w.SEGS[7]: (d / "SEG_VERIFIED.json").write_text("{}")
rows.write_text("t PQ_START 241p0\nt PQ_DONE rows\n")
case("seven verified, log says done: still waits", w.missing(X, run) == ["rows 7 of 8", "twin"])
(X / "out/s06_curves/amp3_3p0m" / w.SEGS[7] / "SEG_VERIFIED.json").write_text("{}")
case("rows done: twin only", w.missing(X, run) == ["twin"])
rows.write_text("t PQ_DONE check\nt PQ_START 241p0\nt PQ_STOP why : report\n"); case("rows stopped: named", w.missing(X, run) == ["rows 8 of 8 STOPPED", "twin"])
rows.write_text("t PQ_STOP x\nt PQ_START 241p0\nt PQ_DONE rows\n"); twin.write_text("t ZQ_STEP_END 06_order_certificate rc 3 bad\n")
case("twin ended badly: no start", w.missing(X, run) == ["twin ENDED_BADLY"])
twin.write_text("t ZQ_STEP_END 06_order_certificate rc 0 ORDER_END {}\n"); alive.add("cl1005_multiobj/[w]omd"); case("multi-object run there", w.missing(X, run) == ["multi-object run"])
alive.clear(); alive.add("[z]ero_queue.py 241g0 "); case("paused instance there", w.missing(X, run) == ["241g0 paused"])
alive.clear(); alive.add("[z]ero_queue.py 241g1 "); case("zero row on GPU1 is no hindrance", w.missing(X, run) == [])
# the start, with a stand-in queue
(X / "pos06/pkg/CONFIG_POS06.json").write_text('{"runtime": {"06": %r}}'.replace("%r", '"' + X.as_posix() + '"'))
(X / "pos06/pad3_s0.py").write_text("import os\nopen(os.environ['LOOK_OUT'], 'x').write(os.environ['CARD'])\n")
(X / "pos06/pkg/zero_queue.py").write_text("import os, sys\nclass Stop(Exception): pass\nclass Queue:\n    def __init__(s, h, c): s.c = c\n    def card(s, n): pass\n    def argv(s, seed, p, a, x): return [sys.executable, str(p)] + a\n    def env(s, seed, e): return dict(os.environ, CARD=s.c['gpu_uuid'], **e)\n")
w.subprocess.run, real = (lambda a, **k: types.SimpleNamespace(returncode=1) if a[0] == "pgrep" else real(a, **k)), w.subprocess.run
rc = w.main(X); case("starts once on GPU0 and writes its output", rc == 0 and (X / "pos06/pad3/S0.txt").read_text() == w.GPU0)
print("TEST_WAIT_PC %d of %d" % (sum(res), len(res)))
