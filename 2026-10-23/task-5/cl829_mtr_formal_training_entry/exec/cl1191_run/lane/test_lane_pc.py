"""PC rehearsal of share_241.py and move_133.py with the real reading scripts, the real move_s08.py, move_count.py and reserve_rows.py; servers are folders. usage: python -B test_lane_pc.py NEW_FOLDER BUILD_DIR"""
import contextlib, io, json, re, sys, threading, time
from pathlib import Path
H = Path(__file__).resolve().parent; R3 = H.parents[1] / "cl1138_gpu1/s08_move_r3"; ROOT = Path(sys.argv[1]).resolve(); ROOT.mkdir(parents=True)
for f in ("move_s08.py", "move_count.py", "reserve_rows.py", "read_move_133.sh", "read_move_139.sh", "read_move_241.sh"): assert (H / f).read_bytes() == (R3 / f).read_bytes()
sys.path.insert(0, str(H)); import move_count as M, move_133 as P, share_241 as S, nas_box as box
src = (R3 / "test_move_pc_r3.py").read_text(encoding="utf-8"); ns = {"__file__": str(R3 / "test_move_pc_r3.py"), "__name__": "fixtures"}; keep = list(sys.argv); sys.argv = [keep[0], str(ROOT / "w"), keep[2]]
cut = [src.index("\ndef case("), src.index("\n# ---- worlds"), src.index("\n# ---- counting from real readings")]; exec(compile(src[:cut[0]] + src[cut[1]:cut[2]], "fixtures", "exec"), ns); world, claims, stamp, Z08 = ns["world"], ns["claims"], ns["stamp"], ns["Z08"]
res = []; out = []
def case(n, ok, note=""): res.append(bool(ok)); sys.__stdout__.write("CASE %s %s | %s\n" % ("PASS" if ok else "FAIL", n, re.sub(r"\s+", " ", str(note))[-330:])); sys.__stdout__.flush()
def setup(name, **k):
    w, z, f, conf = world(name, **k); nas = w / "nas/mtr_formal/womd_241_20261205/s08_move_20261214"; nas.mkdir(parents=True)
    c133 = dict(conf, nas=str(nas), rec=str(w / "rec"), gap_s=0, retry_s=.1, poll_s=.2, again_s=.2, fresh_s=6, receipt_s=12, limit_s=45)
    c241 = {"nas": str(nas), "rows_file": str(f), "read_script": str(H / "read_move_241.sh"), "read_cmd": [sys.executable, "-I", str(H / "fast_read.py"), str(w / "241/cl1138_gpu1")], "slow": conf["cmd241"] + ["bash", "-s"], "rows_limit_s": 10800, "poll_s": .2, "limit_s": 60, "after_s": 1}
    return w, z, f, c133, c241, nas
class Host241(threading.Thread):
    """share_241.py in a thread; stop ends it"""
    def __init__(self, c, rows=True): super().__init__(daemon=True); self.c, self.go, self.rows = c, True, rows
    def run(self):
        s = S.Share(self.c)
        if not self.rows: s.nas = Both(self.c["nas"])
        while self.go:
            try: s.turn()
            except Exception as e: out.append("241 " + repr(e))
            time.sleep(.15)
class Both:       # the way back is broken: readings arrive, lists are never seen
    def __init__(self, p): self.p = Path(p)
    def __truediv__(self, n): return self.p / n if n != "ROWS_S08.json" else self.p / "never"
def run(c, limit=None, host=None):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): rc = P.main(dict(c, limit_s=limit or c["limit_s"]), Path(c["rec"]))
    if host: host.go = False; host.join()
    return rc, b.getvalue()
log08 = lambda w: w / "241/cl1138_gpu1/s08/run_s08/queue.log"
mine = lambda z: sorted(r for r, t in claims(z).items() if t == "241-s08-1")

w, z, f, a, b, nas = setup("good"); h = Host241(b); h.start(); rc, o = run(a, host=h); d = json.loads(f.read_text()) if f.exists() else {}
case("all conditions hold: the last N rows are reserved, the list lies on 241, the receipt fits", rc == 0 and d["rows"] == Z08[-d["count"]:] and d["count"] > 0 and mine(z) == sorted(d["rows"]) and "ROWS_PLACED" in (nas / "RECEIPT_241.txt").read_text(), o); N = d["count"]
import subprocess
(w / "241/cl1138_gpu1/s08/wait.log").write_text("t W_ROUND 1 of 3\n"); (w / "241/cl1138_gpu1/run_s06_gpu0/logs").mkdir(parents=True); (w / "241/cl1138_gpu1/run_s06_gpu0/queue.log").write_text("t ZQ_START h\nt ZQ_CLAIMED 1 zero 06 0 750\nt ZQ_HOLD x\nRUN_241_GPU0_END rc 4 x\n")
x, y = (subprocess.run(b[k], input=Path(b["read_script"]).read_bytes(), capture_output=True).stdout.decode().replace("\r", "").splitlines()[:-2] for k in ("read_cmd", "slow")); case("the quick stand-in of the reading gives the very lines of read_move_241.sh", x == y and len(x) > 40, [(i, j) for i, j in zip(x, y) if i != j][:2] or (len(x), len(y)))
w, z, f, a, b, nas = setup("zero", rate241=60.0, share_left=0); h = Host241(b); h.start(); rc, o = run(a, host=h); case("the count is 0: no row, an empty list arrives", rc == 0 and json.loads(f.read_text())["rows"] == [] and not mine(z), o)

# 1 the three conditions, one missing each time
w, z, f, a, b, nas = setup("nocheck", run08=()); h = Host241(b); h.start(); rc, o = run(a, 6, h); case("condition missing: the check of 08 has not passed: no row", rc == 5 and not mine(z) and not f.exists(), o)
w, z, f, a, b, nas = setup("seven"); q = w / "241/cl1138_gpu1/run_s06/queue.log"; q.write_text("".join(x + "\n" for x in q.read_text().splitlines() if "ZQ_ROW_DONE zero 06 5250 5858" not in x)); h = Host241(b); h.start(); rc, o = run(a, 6, h); case("condition missing: 7 of 8 segments of 06 are done: no row", rc == 5 and not mine(z) and "7 of 8" in o and not f.exists(), o)
w, z, f, a, b, nas = setup("late", run08=("OLD", "WAITS")); h = Host241(b); h.start(); rc, o = run(a, 6, h); case("condition missing: less than 30 min left: no row", rc == 5 and not mine(z) and "LATE" in o and not f.exists(), o)
w, z, f, a, b, nas = setup("failed", run08=("FAIL", "END")); h = Host241(b); h.start(); rc, o = run(a, host=h); case("the check of 08 did not pass: report, no row", rc == 3 and not mine(z), o)
w, z, f, a, b, nas = setup("gaveup", run08=()); (w / "241/cl1138_gpu1/s08/wait.log").write_text("t W_ROUND 1 of 3\nt W_REFUSED x\nt W_ROUNDS_END round 1 rc 3\n"); h = Host241(b); h.start(); rc, o = run(a, host=h); case("the waiter of 08 gave up: report", rc == 3 and "gave up" in o and not mine(z), o)
# 2 readings that stand still
w, z, f, a, b, nas = setup("still"); S.Share(b).turn(); rc, o = run(a, 4); case("a reading that does not change (left from before the start): no row", rc == 5 and not mine(z) and "no reading of 241" in o, o)
w, z, f, a, b, nas = setup("stopped", run08=()); h = Host241(b); h.start(); t = threading.Timer(3, lambda: setattr(h, "go", False)); t.start(); a["fresh_s"] = 2; P.main_rc = None
t2 = threading.Timer(7, lambda: log08(w).write_text("%s S08_CHECK_PASS a b\n%s S08_WAITS_FOR_ROWS f\n" % (stamp(time.time()), stamp(time.time())))); t2.start(); rc, o = run(a, 10); case("readings change, then stop: the later state is not acted on", rc == 5 and not mine(z) and "no reading of 241" in o, o)
# 3 half files
w, z, f, a, b, nas = setup("half"); sh = S.Share(b); doc = json.dumps({"rows": Z08[-2:], "claims": {}}).encode(); box.put(nas / "ROWS_S08.json", doc); whole = (nas / "ROWS_S08.json").read_bytes(); no = []
for cutat in (0, 10, 80, len(whole) - 1): (nas / "ROWS_S08.json").write_bytes(whole[:cutat]); sh.turn(); no.append(f.exists())
(nas / "ROWS_S08.json").write_bytes(whole[:-1] + b"x"); sh.turn(); no.append(f.exists()); (nas / "ROWS_S08.json").write_bytes(whole); sh.turn(); case("a list cut at four places or with one byte changed is not placed; the whole one is", not any(no) and f.read_bytes() == doc, no)
box.put(nas / "R", b"abc"); r = (nas / "R").read_bytes(); (nas / "R").write_bytes(r[:-1]); case("a cut reading counts as none", box.get(nas / "R") is None and box.get(nas / "nothing") is None)
sh.turn(); box.put(nas / "ROWS_S08.json", b"{}"); sh.turn(); case("another list afterwards: not replaced, the receipt names the digest that is there", f.read_bytes() == doc and "ROWS_OTHER " + S.sha(doc) in (nas / "RECEIPT_241.txt").read_text())
# 4 interruptions
class Cut(BaseException): pass
def cut_at(name, c):
    real = box.put
    def put(p, body):
        if Path(p).name == "ROWS_S08.json":
            if name == "after": real(p, body)
            raise Cut()
        real(p, body)
    P.box.put = put
    try: run(c); return False
    except Cut: return True
    finally: P.box.put = real
for name in ("before", "after"):
    w, z, f, a, b, nas = setup("cut_" + name); h = Host241(b, rows=False); h.start(); c = cut_at(name, a); held = mine(z); h.go = False; h.join(); h = Host241(b); h.start(); rc, o = run(a, host=h); d = json.loads(f.read_text()) if f.exists() else {}
    case("ended after the reservation, %s the list was on the NAS; started again: the same rows, not one more" % name, c and held and rc == 0 and mine(z) == held == sorted(d["rows"]) and len(held) == N, o)
w, z, f, a, b, nas = setup("lost"); (w / "DOWN_139").write_text("6"); h = Host241(b); h.start(); rc, o = run(a, host=h); case("139 does not answer six times: asked again later, the rows come, not one more", rc == 0 and len(mine(z)) == N and "MOVE_END 6" in o, o)
# 5 giving back
def ends(w, *words): log08(w).write_text(log08(w).read_text() + "".join(x + "\n" for x in words))
for name, words, want, back in (("limit", ("%s S08_ROWS_LIMIT no row list came", "RUN_241_S08_END rc 5 x"), 2, True), ("claimed", ("%s S08_ROWS x", "%s ZQ_CLAIMED 1 zero 08 5250 5858", "RUN_241_S08_END rc 4 x"), 3, False), ("claimed_limit", ("%s S08_ROWS_LIMIT no", "%s ZQ_CLAIMED 1 zero 08 5250 5858", "RUN_241_S08_END rc 4 x"), 3, False), ("other_end", ("RUN_241_S08_END rc 1 x",), 3, False)):
    w, z, f, a, b, nas = setup("end_" + name); a["receipt_s"] = 2; h = Host241(b, rows=False); h.start(); t = threading.Timer(12, lambda: ends(w, *(x % stamp(time.time()) if "%s" in x else x for x in words))); t.start(); rc, o = run(a, host=h)
    given = len(list((z / "claims_given_back").iterdir())) if (z / "claims_given_back").exists() else 0
    case("the list never arrived, the run ended (%s): %s" % (name, "the rows are given back" if back else "nothing is given back, report"), rc == want and (given == N and not mine(z) if back else given == 0 and len(mine(z)) == N), o)
w, z, f, a, b, nas = setup("held_late", run08=("OLD", "WAITS")); (z / "claims/zero__08__5250__5858").write_text("241-s08-1 241 x\n"); h = Host241(b); h.start(); t = threading.Timer(4, lambda: ends(w, stamp(time.time()) + " S08_ROWS_LIMIT x", "RUN_241_S08_END rc 5 x")); t.start(); rc, o = run(a, host=h); case("a row held from before, too late for the list: given back once the wait on 241 is over, not earlier", rc == 2 and not mine(z) and "LATE" in o, o)
w, z, f, a, b, nas = setup("late241"); log08(w).write_text("%s S08_CHECK_PASS a b\n%s S08_WAITS_FOR_ROWS f\n" % (stamp(time.time() - 10700), stamp(time.time() - 10700))); box.put(nas / "ROWS_S08.json", b"{}"); S.Share(b).turn(); case("241 itself does not place a list in the last 5 min of its wait", not f.exists() and "ROWS_LATE" in (nas / "RECEIPT_241.txt").read_text())
w, z, f, a, b, nas = setup("other"); f.write_text("{}"); h = Host241(b); h.start(); rc, o = run(a, host=h); case("a list of somebody else lies on 241: report, no row", rc == 3 and not mine(z), o)
w, z, f, a, b, nas = setup("sh_end", run08=("PASS", "WAITS", "LIMIT", "END")); bb = io.StringIO()
with contextlib.redirect_stdout(bb): rc = S.Share(b).main()
case("share_241.py ends by itself after the run of 08 is over", rc == 0 and "SH_END" in bb.getvalue(), bb.getvalue())
# 6 the dry run
w, z, f, a, b, nas = setup("dry", run08=()); nd = nas / "dry"; nd.mkdir(); fd = w / "dry_rows.json"; h = Host241(dict(b, nas=str(nd), rows_file=str(fd), dry=True)); h.start(); bb = io.StringIO()
with contextlib.redirect_stdout(bb): rc = P.dry(dict(a, nas=str(nd)), w / "rec")
h.go = False; h.join(); case("the dry run: all ways there and back, no row reserved, nothing at the real place", rc == 0 and not mine(z) and not f.exists() and fd.exists(), bb.getvalue())
print("TEST_LANE_PC %d of %d ; unexpected in the 241 thread: %s" % (sum(res), len(res), out[:3])); sys.exit(not all(res))
