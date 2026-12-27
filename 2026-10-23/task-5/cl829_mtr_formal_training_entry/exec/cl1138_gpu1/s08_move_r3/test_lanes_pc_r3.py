"""PC test of the second version: seed 06 computed in three work folders on 241, the stop of 07:21 in the log. Servers are folders (fake_host.py) with the real reading scripts.
usage: python -I -B test_lanes_pc.py NEW_FOLDER BUILD_FOLDER"""
import json
import re
import sys
import time
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
argv = list(sys.argv)
import drive_s08 as D
import move_count as M

sys.argv = [argv[0], str(Path(argv[1]) / "w"), argv[2]]
Path(argv[1]).mkdir(parents=True)
src = (H / "test_move_pc_r3.py").read_text(encoding="utf-8")
ns = {"__file__": str(H / "test_move_pc_r3.py"), "__name__": "fixtures"}
cut = [src.index("\ndef case("), src.index("\n# ---- worlds"), src.index("\n# ---- counting from real readings")]
exec(compile(src[:cut[0]] + src[cut[1]:cut[2]], "fixtures", "exec"), ns)
world, call, claims = ns["world"], ns["call"], ns["claims"]
res = []


def case(name, ok, note=""):
    res.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", re.sub(r"\s+", " ", str(note))[-330:], flush=True)


st = lambda t: time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(t))
STOP = lambda t: ["%s ZQ_CLAIMED 1 order 06" % st(t), "%s ZQ_STOP 06_cert32 ended with 3" % st(t + 2900), "RUN_241_END rc 4 2026-12-14T07:21:30+08:00"]


def lanes(w, speeds, drop=None, end="RUN_241_END rc 0 x"):
    """The same world with the eight segments of seed 06 in three logs: speeds = passes/s of lane 241, gpu0, gpu1b; drop = a segment nobody measured."""
    x, segs, t0 = w / "241/cl1138_gpu1", list(M.SEG), time.time() - 60000
    part = {"run_s06": segs[6:], "run_s06_gpu0": segs[:2], "run_s06_gpu1b": segs[2:6]}
    for (d, g), v in zip(part.items(), speeds):
        (x / d).mkdir(exist_ok=True)
        log, t, k = (STOP(t0 - 20000), t0, 1) if d == "run_s06" else ([], t0, 0)
        if d == "run_s06":
            log += ["%s ZQ_CLAIMED 1 order 06" % st(t)]
            t += 22000
        for s in g:
            if s == drop:
                continue
            k += 1
            log.append("%s ZQ_CLAIMED %d zero 06 %s" % (st(t), k, s))
            log += ns["steps"](x, d, k, s, [(t, t + M.ZERO[s] / v, M.ZERO[s])])
            t += M.ZERO[s] / v
        log += [st(t) + " ZQ_NO_ROW NONE_LEFT", st(t) + " ZQ_DONE rows done on this host: %d" % k, end if d == "run_s06" else "RUN_241_GPU0_END rc 0 x"]
        (x / d / "queue.log").write_text("\n".join(log) + "\n")


w, z, f, conf = world("lanes")
lanes(w, (600.0, 500.0, 550.0))
rc, said = call(w, conf, "rec")
got = json.loads(f.read_text())
u = float(re.search(r"INPUT u ([0-9.]+)", said).group(1))
case("eight segments in three logs, a settled stop before them: all eight are read, the slowest lane counts, rows are reserved and sent", rc == 0 and abs(u - 500) < 1 and 0 < got["count"] <= 8 and got["rows"] == ns["Z08"][-got["count"]:], said)
w1, _, f1, conf1 = world("one_lane", rate241=500.0)
rc, said1 = call(w1, conf1, "rec")
keep = lambda t: re.findall(r"FORMULA (n \d: 241 \d+ s)", t)
case("the same slowest speed in one log, as before: the same times of 241 in the formula", rc == 0 and len(keep(said)) == 8 and all(abs(int(a.split()[3]) - int(b.split()[3])) <= 600 for a, b in zip(keep(said), keep(said1))), (keep(said)[:2], keep(said1)[:2]))
w, z, f, conf = world("lane_short")
lanes(w, (600.0, 500.0, 550.0), drop="2250 3000")
rc, said = call(w, conf, "rec")
case("one segment measured in no log: count 0, nothing is reserved", rc == 0 and "MOVE_COUNT 0 | only 7 of 8" in said and json.loads(f.read_text())["rows"] == [] and len(claims(z)) == 2, said)
w, z, f, conf = world("lane_rc4")
lanes(w, (600.0, 500.0, 550.0), end="RUN_241_END rc 4 x")
rc, said = call(w, conf, "rec")
case("the run that computes the twin has no end mark with rc 0: count 0", rc == 0 and "MOVE_COUNT 0 | seed 06 on 241 has no end mark" in said and len(claims(z)) == 2, said)

T = 1_797_200_000
text = lambda now, *x: "\n".join(x) + "\nNOW08 %d\nREAD_END x\n" % now
d = lambda now, *x: D.decide(text(now, *x))
old = ["ZQ " + x for x in STOP(T - 15000)]
on = "ZQ %s ZQ_CLAIMED 1 order 06" % st(T)
edge = T + D.ORDER_S + D.MARGIN_S - D.LIMIT_S
a, b = d(edge - 1, *old, on), d(edge, *old, on)
case("the settled stop of 07:21 is not reported again; armed when 8 h reach 1 h 30 min beyond the latest end of the twin, one second earlier not", a[0] == "WAIT" and b[0] == "ARM" and edge - T == 11600, (a, b[0]))
case("before seed 06 went on the stop is reported", d(T, *old)[0] == "REPORT")
case("a new stop after the settled one is reported", d(T + 99, *old, on, "ZQ %s ZQ_STOP x" % st(T + 50))[0] == "REPORT" and d(T + 99, *old, on, "ZQ RUN_241_END rc 4 x")[0] == "REPORT")
case("seed 06 over with rc 0 after the settled stop: armed at once", d(T + 9100, *old, on, "ZQ RUN_241_END rc 0 x")[0] == "ARM")
w0 = "WAIT08 %s W_ARMED pid 7 limit_s 28800" % st(T + 8000)
run = lambda *k: ["RUN08 %s %s x y" % (st(T + 9000), x) for x in k]
done = old + [on, "ZQ RUN_241_END rc 0 x", w0]
marks = ["DONE06 t ZQ_ROW_DONE zero 06 " + g for g in M.SEG]
case("seven segments of 06 done: the move waits, at the eighth it starts", d(T + 9100, *done, *marks[:7], *run("S08_CHECK_PASS"))[0] == "WAIT" and d(T + 9100, *done, *marks, *run("S08_CHECK_PASS"))[0] == "MOVE")
case("the check of seed 08 passed: move; did not pass: reported; row list there: reported", d(T + 9100, *done, *marks, *run("ZQ_START", "S08_CHECK_PASS", "S08_WAITS_FOR_ROWS"))[0] == "MOVE" and d(T + 9100, *done, *run("ZQ_START", "S08_CHECK_NOT_PASSED"))[0] == "REPORT"
     and d(T + 9100, *done, *run("ZQ_START", "S08_CHECK_PASS"), "ROWS08 abc")[0] == "REPORT")
print("TEST_LANES_PC", "ALL_PASS" if all(res) else "FAIL", "%d of %d" % (sum(res), len(res)), flush=True)
sys.exit(0 if all(res) else 1)
