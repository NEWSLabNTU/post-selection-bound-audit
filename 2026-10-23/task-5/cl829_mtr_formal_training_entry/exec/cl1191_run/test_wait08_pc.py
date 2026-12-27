"""CL1191 section 2: the waiter of seed 08 and its three rounds, on the PC with stand-ins for the card, tmux and the clock. usage: python -I -B test_wait08_pc.py NEW_FOLDER"""
import importlib.util, json, subprocess, sys, types
from pathlib import Path
H, T = Path(__file__).resolve().parent, Path(sys.argv[1]); T.mkdir(parents=True); res = []
REAL = [x[3:] for x in (H.parent / "cl1190_run/records/READ_MOVE_R3_01.txt").read_text(encoding="utf-8").splitlines() if x.startswith("ZQ ")]
START = "2026-12-14T%s+0800 ZQ_START host 241 pid 1"; LOG = [START % "06:32:54"] + REAL[:3] + [START % "11:23:01"] + REAL[3:]   # the real lines with the two starts the reading leaves out
GOOD, BAD, NEW = "RUN_241_END rc 0 2026-12-15T01:00:00+08:00", "RUN_241_END rc 4 2026-12-15T01:00:00+08:00", START % "22:00:00"
def case(n, ok, note): res.append(bool(ok)); print("CASE", "PASS" if ok else "FAIL", n, "|", str(note)[:400], flush=True)
DRIVER = T / "driver.py"
DRIVER.write_text('''import importlib.util, json, sys, types
from pathlib import Path
sys.modules["pwd"] = types.ModuleType("pwd"); src, root = sys.argv[1], Path(sys.argv[2]); s = importlib.util.spec_from_file_location("w", src); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
c = json.loads((root / "case.json").read_text())
n = int((root / "round.txt").read_text()) + 1 if (root / "round.txt").exists() else 1; (root / "round.txt").write_text(str(n))
(root / "queue.log").write_text("\\n".join(c["rounds"][min(n, len(c["rounds"])) - 1]) + "\\n")
class W(m.Wait):
    ROOT, LOG06, POLL_S, LIMIT_S, CONFIRM_S = str(root), str(root / "queue.log"), .05, c.get("limit", .4), 3
    def session_exists(self, name=None): return name == self.SESSION06 and c.get("session06", False)
    def smi(self, *q): return [str(c.get("free", 20000))] if "free" in q[0] else []
    def command(self): return [sys.executable, "-c", "import os,pathlib;p=pathlib.Path(r'%s')/'run_s08';p.mkdir();(p/'queue.log').write_text('t ZQ_START host 241 pid 999999999\\\\n')" % root]
m.shutil = types.SimpleNamespace(disk_usage=lambda p: types.SimpleNamespace(free=c.get("bytes", 10 ** 13)))
w = W()
if len(sys.argv) > 3: print("ANSWER", w.look()[0]); sys.exit(0)
sys.exit(w.main())
''', encoding="utf-8")
R2 = H / "wait_241_s08_r2.py"; OLD = H.parent / "cl1138_gpu1/s08_build_01/pkg_241_s08/wait_241_s08.py"
def look(name, log, src=R2, **k):
    r = T / name; r.mkdir(); (r / "case.json").write_text(json.dumps(dict(k, rounds=[log]))); p = subprocess.run([sys.executable, "-I", "-B", str(DRIVER), str(src), str(r), "look"], capture_output=True, text=True); return (p.stdout + p.stderr[-300:]).strip()
def rounds(name, logs, **k):
    r = T / name; r.mkdir(); (r / "case.json").write_text(json.dumps(dict(k, rounds=logs))); sh = (H / "wait_rounds_s08.sh").read_text(encoding="utf-8"); a = "/usr/bin/python3 -I -B /home/thsxw/mtr_formal_241/cl1138_gpu1/s08_wait_r2/wait_241_s08_r2.py"; assert sh.count(a) == 1
    (r / "rounds.sh").write_bytes(sh.replace(a, '"%s" -I -B "%s" "%s" "%s"' % tuple(x.replace("\\", "/") for x in (sys.executable, str(DRIVER), str(R2), str(r)))).encode())
    p = subprocess.run(["C:/Program Files/Git/bin/bash.exe", str(r / "rounds.sh")], capture_output=True, text=True); return p.stdout + p.stderr[-300:], (r / "run_s08").exists()
a = look("old_prog", LOG, OLD); case("the installed program on the lines of today: refused (the fault)", a == "ANSWER refused: seed 06 ended with rc 4", a)
a = look("now", LOG, session06=True); case("1 the old end line is there, the run goes on: not over", a == "ANSWER seed 06 is not over (running)", a)
a = look("now2", LOG); case("1b the same with the tmux session gone (it died without an end line): not over, no start", a == "ANSWER seed 06 is not over (running)", a)
a, s = rounds("good", [LOG + [GOOD]]); case("2 the run ended with 0: started in round 1", s and "W_STARTED" in a and "W_ROUND 2" not in a, a[-300:])
a = look("sess", LOG + [GOOD], session06=True); case("2b ended with 0 but its session is still there: not started", a.startswith("ANSWER seed 06 is not over"), a)
a, s = rounds("bad", [LOG + [BAD]]); case("3 the run ended with 4: refused, no further round", not s and "W_REFUSED refused: seed 06 ended with rc 4" in a and "W_ROUNDS_END round 1 rc 3" in a, a[-200:])
a, s = rounds("second", [LOG, LOG + [GOOD]]); case("4 round 1 reaches its limit, round 2 starts the run", s and a.count("W_LIMIT") == 1 and "W_ROUND 2 of 3" in a and "W_ROUND 3" not in a, a[-300:])
a, s = rounds("never", [LOG]); case("5 never over: three rounds and no more, nothing started", not s and a.count("W_LIMIT") == 3 and "W_ROUNDS_END round 3 rc 5" in a, a[-200:])
a = look("again", LOG + [BAD, NEW]); case("6 a third start after another failure: not over", a == "ANSWER seed 06 is not over (running)", a)
a = look("again2", LOG + [GOOD, NEW, BAD]); case("7 good end, new start, bad end: refused by the last", a == "ANSWER refused: seed 06 ended with rc 4", a)
a = look("card", LOG + [GOOD], free=12287); case("8 the card has too little memory: waits", a.startswith("ANSWER GPU1 has less"), a)
a = look("disk", LOG + [GOOD], bytes=10 ** 11); case("9 the disk has too little space: waits", a.startswith("ANSWER the disk has less"), a)
a = look("nolog", []); case("10 an empty log: not over", a == "ANSWER seed 06 is not over (running)", a)
print("TEST_WAIT08_PC %d of %d" % (sum(res), len(res))); sys.exit(not all(res))
