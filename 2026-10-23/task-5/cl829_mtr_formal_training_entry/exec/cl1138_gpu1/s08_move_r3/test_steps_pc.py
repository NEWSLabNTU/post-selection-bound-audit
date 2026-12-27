"""CL1190 section 4, the three cases: a pause changes nothing; a segment computed in two goes; without a pause old and new differ by no more than the gaps. usage: python -I -B test_steps_pc.py NEW_FOLDER BUILD_FOLDER"""
import contextlib, importlib.util, io, re, sys, time
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); argv = list(sys.argv); import move_count as M
def load(p, n): s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
OLD = load(H.parent / "s08_move_r2/move_count.py", "old"); sys.argv = [argv[0], str(Path(argv[1]) / "w"), argv[2]]; Path(argv[1]).mkdir(parents=True)
src = (H / "test_move_pc_r3.py").read_text(encoding="utf-8"); ns = {"__file__": str(H / "test_move_pc_r3.py"), "__name__": "fixtures"}
cut = [src.index("\ndef case("), src.index("\n# ---- worlds"), src.index("\n# ---- counting from real readings")]; exec(compile(src[:cut[0]] + src[cut[1]:cut[2]], "fixtures", "exec"), ns)
world, call, stamp, steps, res = ns["world"], ns["call"], ns["stamp"], ns["steps"], []
def case(n, ok, note=""): res.append(bool(ok)); print("CASE", "PASS" if ok else "FAIL", n, "|", re.sub(r"\s+", " ", str(note))[-300:], flush=True)
G = list(M.SEG)
def run06(name, pause=0.0, split=None, gap=30.0, v=420.0, undone=None):
    """Seed 06 in one folder: every segment at v passes per s; the first waits `pause` between claim and step; `split` is computed in two goes with a pause between them."""
    w, z, f, conf = world(name); x = w / "241/cl1138_gpu1"; t, log = time.time() - 90000, []
    log.append("%s ZQ_CLAIMED 1 order 06" % stamp(t)); t += 4800
    for k, g in enumerate(G):
        log.append("%s ZQ_CLAIMED %d zero 06 %s" % (stamp(t), k + 2, g)); t += gap + (pause if k == 0 else 0); n = M.ZERO[g]; a = t; t += n / v
        if g == split: m = n // 3; parts = [(a, a + m / v, m), (a + m / v + 7000, t + 7000, n - m)]; t += 7000
        else: parts = [(a, t, n)]
        log += steps(x, "run_s06", k, g, parts, done=g != undone)
        if g == split: log.insert(-3, "%s ZQ_CLAIMED %d zero 06 %s" % (stamp(parts[1][0] - 5), k + 2, g))
    log += [stamp(t) + " ZQ_NO_ROW NONE_LEFT", "RUN_241_END rc 0 x"]; (x / "run_s06/queue.log").write_text("\n".join(log) + "\n")
    rc, said = call(w, conf, "rec"); read = M.parse((w / "rec/01_241_read.txt").read_text(encoding="utf-8")); h = {g: p / s for g, (p, s) in M.computed(read).items()}
    old = OLD.parse((w / "rec/01_241_read.txt").read_text(encoding="utf-8")); return rc, said, h, {r[8:]: OLD.ZERO[r[8:]] / s for r, s in OLD.spans(old["ZQ"]).items() if r.startswith("zero ")}
rc, said, h, o = run06("plain"); worst = max(abs(M.ZERO[g] / o[g] - M.ZERO[g] / h[g]) for g in G)
case("no pause: the seconds of old and new differ by the gap of 30 s at most", rc == 0 and set(h) == set(G) and 25 <= worst <= 32, (round(worst, 1), said)); u = re.search(r"INPUT u ([0-9.]+)", said).group(1)
rc2, said2, h2, o2 = run06("pause", pause=22000.0)
case("6 h between the claim and the step of the first segment: the same speed; the old way gives 36 to 37 passes per s", rc2 == 0 and abs(h2[G[0]] - 420) < .5 and 35 < o2[G[0]] < 38 and abs(float(re.search(r"INPUT u ([0-9.]+)", said2).group(1)) - float(u)) < .5, (h2[G[0]], o2[G[0]]))
rc3, said3, h3, o3 = run06("split", split=G[1]); case("a segment computed in two goes, two hours apart, claimed twice: its speed is that of the two goes together; the old way counts from the second claim only and is more than 100 per s off", rc3 == 0 and abs(h3[G[1]] - 420) < .5 and abs(o3[G[1]] - 420) > 100, (h3[G[1]], o3[G[1]]))
case("the formula then gives the same number of rows with and without the pauses", len({re.search(r"MOVE_COUNT (\d+)", s).group(1) for s in (said, said2, said3)}) == 1 and "MOVE_COUNT 0" not in said, [re.search(r"MOVE_COUNT (\d+)", s).group(0) for s in (said, said2, said3)])
rc4, said4, h4, _ = run06("undone", undone=G[7]); case("a segment without its mark of completion is not counted: 0 rows", "only 7 of 8" in said4 and len(h4) == 7, said4)
print("TEST_STEPS_PC %d of %d" % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
