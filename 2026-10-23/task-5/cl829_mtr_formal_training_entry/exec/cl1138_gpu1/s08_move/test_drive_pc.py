"""PC test of drive_s08.py: decide() and latest_end() on written readings, drive() with fake_host.py in the place of 241, 133 and 139 (arming script replaced by one that writes wait.log).
usage: python -I -B test_drive_pc.py NEW_FOLDER BUILD_FOLDER"""
import contextlib
import io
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
src = (H / "test_move_pc_r2.py").read_text(encoding="utf-8")
ns = {"__file__": str(H / "test_move_pc_r2.py"), "__name__": "fixtures"}
cut = [src.index("\ndef case("), src.index("\n# ---- worlds"), src.index("\nfor name, change in ")]
exec(compile(src[:cut[0]] + src[cut[1]:cut[2]], "fixtures", "exec"), ns)
world, claims = ns["world"], ns["claims"]
good, total = 0, 0


def case(name, ok, note=""):
    global good, total
    total, good = total + 1, good + bool(ok)
    print("CASE", "PASS" if ok else "FAIL", name, "|", re.sub(r"\s+", " ", str(note))[-260:], flush=True)


T = 1_797_200_000
st = lambda t: time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(t))
row = lambda t, k, r: "ZQ %s ZQ_CLAIMED %d %s" % (st(t), k, r)
text = lambda now, *x: "\n".join(x) + "\nNOW08 %d\nREAD_END x\n" % now
order, segs = row(T, 1, "order 06"), list(M.SEG)
d = lambda now, *x: D.decide(text(now, *x))
case("seed 06 has not started: not armed", d(T)[0] == "WAIT" and "has not started" in d(T)[1])
edge = T + D.WORST_S + D.MARGIN_S - D.LIMIT_S
a, b = d(edge - 1, order), d(edge, order)
case("no segment measured: armed 2 h 37 min after the start, when 8 h reach 1 h 30 min beyond the latest end; one second earlier not", a[0] == "WAIT" and b[0] == "ARM" and edge - T == 9420, b)
slow = [order, row(T + 5400, 2, "zero 06 " + segs[0]), row(T + 5400 + M.ZERO[segs[0]] / 100, 3, "zero 06 " + segs[1])]
left = sum(M.ZERO[g] for g in segs[1:]) / 100
last = T + 5400 + M.ZERO[segs[0]] / 100 + left
a, b = (d(int(last) + D.MARGIN_S - D.LIMIT_S + k, *slow) for k in (-60, 60))
case("a first segment at 100 passes/s: the latest end is the one of the measured speed, armed only when 8 h reach beyond it", last > T + D.WORST_S and a[0] == "WAIT" and b[0] == "ARM", (round(last - T), a, b))
over = [order, row(T + 4000, 2, "zero 06 " + segs[0]), "ZQ %s ZQ_DONE rows done on this host: 9" % st(T + 9000), "ZQ RUN_241_END rc 0 x"]
case("seed 06 is over with rc 0 and nothing is armed: armed at once", d(T + 9100, *over)[0] == "ARM")
case("seed 06 ended with rc 4: reported, not armed", d(T + 9100, order, "ZQ RUN_241_END rc 4 x")[0] == "REPORT")
case("seed 06 wrote ZQ_STOP and no end line: reported", d(T + 9100, order, "ZQ %s ZQ_STOP the check failed" % st(T + 50))[0] == "REPORT")
w0 = "WAIT08 %s W_ARMED pid 7 limit_s 28800" % st(T + 8000)
case("armed and seed 06 runs: read again later, never armed twice", d(T + 9000, order, w0)[::2] == ("WAIT", 1200))
case("armed and seed 06 is over: read every 5 min", d(T + 9100, *over, w0)[::2] == ("WAIT", 300))
case("the waiter at its limit, refused or unconfirmed: reported", all(d(T + 9100, *over, w0, "WAIT08 %s %s x" % (st(T), k))[0] == "REPORT" for k in ("W_LIMIT", "W_REFUSED", "W_NOT_CONFIRMED")))
run = lambda *k: ["RUN08 %s %s x y" % (st(T + 9000), x) for x in k]
case("seed 08 is being checked: wait", d(T + 9100, *over, w0, *run("ZQ_START", "ZQ_HOST_CHECK"))[::2] == ("WAIT", 300))
case("the check of seed 08 did not pass: reported, no move", d(T + 9100, *over, w0, *run("ZQ_START", "S08_CHECK_NOT_PASSED"))[0] == "REPORT")
case("the check of seed 08 passed: move", d(T + 9100, *over, w0, *run("ZQ_START", "S08_CHECK_PASS", "S08_WAITS_FOR_ROWS"))[0] == "MOVE")
case("the row list is there already: no second move", d(T + 9100, *over, w0, *run("ZQ_START", "S08_CHECK_PASS"), "ROWS08 abc")[0] == "REPORT")


def go(w, conf, name, arm="echo x", tick=0):
    (w / "conf.json").write_text(json.dumps(conf))
    (w / "arm.sh").write_bytes(arm.encode())
    said, clock = io.StringIO(), [time.time()]
    with contextlib.redirect_stdout(said):
        rc = D.drive(w / "conf.json", w / "arm.sh", w / name, clock[0] + 5, clock[0] + 40000, nap=lambda s: clock.__setitem__(0, clock[0] + s), clock=lambda: clock[0])
    return rc, said.getvalue()


w, z, f, conf = world("real_move")
rc, said = go(w, conf, "rec")
got = json.loads(f.read_text())
case("whole path: the reading says passed, move_s08.py is called, rows are reserved on 139 and sent", rc == 0 and "DRIVE_END move rc 0 calls 1" in said and got["rows"] and {r for r, t in claims(z).items() if t == "241-s08-1"} == set(got["rows"]), said)
w, z, f, conf = world("answer_missing")
(w / "DOWN_139").write_text("5")
rc, said = go(w, conf, "rec")
got = json.loads(f.read_text()) if f.exists() else {}
case("139 does not answer five times: move_s08.py ends with 6, is called again and gets through", rc == 0 and "DRIVE_END move rc 0 calls 2" in said and len(got["rows"]) == sum(t == "241-s08-1" for t in claims(z).values()), said)
w, z, f, conf = world("arm_ok", run08=())
A = "echo PACKAGE_OK; printf '%s W_ARMED pid 7 limit_s 28800\\n' \"$(date -Iseconds)\" | tee -a /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/wait.log; echo \"ARM_END x\"\n"
rc, said = go(w, conf, "rec", A)
n = (w / "241/cl1138_gpu1/s08/wait.log").read_text().count("W_ARMED")
case("whole path: nothing armed yet: the arming script is sent once, the program ends with armed", rc == 0 and "DRIVE_END armed" in said and n == 1, said)
w, z, f, conf = world("arm_refused", run08=())
rc, said = go(w, conf, "rec", "echo PACKAGE_OK; exit 1\n")
case("the arming script refuses: reported, not sent again", rc == 4 and "DRIVE_REPORT the arming was refused" in said and len(list((w / "rec").glob("*_arm.txt"))) == 1, said)
w, z, f, conf = world("down")
(w / "DOWN_241").write_text("50")
rc, said = go(w, conf, "rec")
case("241 cannot be reached: four readings ten minutes apart, then reported, nothing done", rc == 4 and said.count("no answer from 241") == 3 and "no connection" in said and not any(t == "241-s08-1" for t in claims(z).values()), said)
w, z, f, conf = world("down_then_back")
(w / "DOWN_241").write_text("2")
rc, said = go(w, conf, "rec")
case("241 cannot be reached twice, then it can: the move is done", rc == 0 and said.count("no answer from 241") == 2 and f.exists(), said)
print("TEST_DRIVE_PC", "ALL_PASS" if good == total else "FAILED", good, "of", total)
sys.exit(good != total)
