"""PC rehearsal of the formula (move_count.py), the row-reserving program (reserve_rows.py), the PC program (move_s08.py) and their meeting with claim_row.py and s08_run.py.
Servers are folders, reached through fake_host.py with the real reading scripts. No model.   usage: python -B test_move_pc.py NEW_FOLDER BUILD_DIR"""
import contextlib
import hashlib
import io
import json
import random
import sys
import threading
import time
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parent.parent / "cl1123_zero")]
import claim_row
import move_count as M
import move_s08 as V
import reserve_rows as R
import s08_run

ROOT, CONF = Path(sys.argv[1]).resolve(), json.loads((Path(sys.argv[2]) / "MOVE_CONF.json").read_bytes())
CFG = json.loads((Path(sys.argv[2]) / "pkg_241_s08/CONFIG_241_S08.json").read_bytes())
ROOT.mkdir(parents=True)
TABLE = (H.parent / "build_03/pkg_139/TABLE.txt").read_bytes()
SHARE = (H.parent.parent / "mtr_133_gap_20261211/share_s34/SHARE_TABLE.txt").read_bytes()
SHA, RES = hashlib.sha256(TABLE).hexdigest(), []
Z08 = [r for r in TABLE.decode().splitlines() if r.startswith("zero 08")]
ALL = TABLE.decode().splitlines()


def case(name, ok, note=""):
    RES.append(bool(ok))
    print("CASE", "PASS" if ok else "FAIL", name, "|", str(note).replace("\n", " / ")[-430:], flush=True)


# ---- the formula
free = [r[8:] for r in Z08]
n, shown = M.count(free, 3_000_000, 0, 500.0, 1200.0, 5400)     # by hand: Z(1) 622731, 900 + 622731/500 = 2145.5 s against (3000000 - 622731)/1200 = 1981.1 s
case("by hand: one row is already too many", n == 0 and shown[0] == "n 1: 241 2145 s, 133 and 139 1981 s", shown[0])
n, shown = M.count(free, 6_147_246, 1, 600.0, 1200.0, 5000)     # by hand: Z(3) 2085440, 900 + 3475.7 = 4375.7 s against 4061806 / 1200 + 2500 = 5884.8 s ; Z(4) 2874445, 900 + 4790.7 = 5690.7 s against 5227.3 s
case("by hand: three rows, a fourth would be too many", n == 3 and shown[2] == "n 3: 241 4376 s, 133 and 139 5885 s" and shown[3] == "n 4: 241 5691 s, 133 and 139 5227 s", (n, shown[2:4]))
g, worse, some, zero_when_slow, tight = random.Random(1154), 0, 0, True, True
for _ in range(20000):
    v, u, k = [g.uniform(250, 900), g.uniform(250, 900)], g.choice([g.uniform(40, 200), g.uniform(200, 1300)]), g.randint(0, 2)
    before = [g.choice([M.SEG[s][0], 2 * M.SEG[s][1]]) for s in g.choices(list(M.SEG), k=g.randint(0, 30))]
    seven, eight = list(M.SEG)[g.randint(0, 8):], free[g.randint(0, 8):]
    o, jobs = g.uniform(2000, 5400), [("z", x) for x in before]
    jobs += [("o", None)] * k + [("z", M.ZERO[s]) for s in seven]
    w = sum(before) + sum(M.ZERO[s] for s in seven + eight)
    best, _ = M.count(eight, w, k, u, sum(v), o)

    def end(n, busy=[g.uniform(0, 1500), g.uniform(0, 1500)], slower=[g.uniform(1, 1.5), g.uniform(1, 1.5)], real_o=o * g.uniform(1, 1.5), real_u=u * g.uniform(1, 1.4)):
        """133 and 139 take the rows in table order, each with its own (never faster) speed; 241 takes the last n rows"""
        at = list(busy)
        for kind, x in jobs + [("z", M.ZERO[s]) for s in (eight[:-n] if n else eight)]:
            i = at.index(min(at))
            at[i] += real_o if kind == "o" else x * slower[i] / v[i]
        return max(at + ([M.A + sum(M.ZERO[s] for s in eight[-n:]) / real_u] if n else []))
    worse += end(best) > end(0) + 1e-6
    some += best > 0
case("20000 random states: the end with the formula's number is never later than without moving", worse == 0 and some > 5000, "later in %d, some rows moved in %d" % (worse, some))


# ---- worlds
def stamp(t):
    return time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(t))


def steps(x, d, k, g, parts, done=True):
    """parts: (start, end, passes) of each computing step of segment g in the folder d"""
    (x / d / "logs").mkdir(exist_ok=True)
    out, name = [], "06_seg_%04d_%04d" % tuple(int(v) for v in g.split(" "))
    for i, (a, b, n) in enumerate(parts, 1):
        out += ["%s ZQ_STEP %s_hostcheck log %s_hostcheck_01.log" % (stamp(a), name, name), "%s ZQ_STEP %s log %s_%02d.log" % (stamp(a), name, name, i), "%s ZQ_STEP_END %s rc 0 NOISE_END {..." % (stamp(b), name)]
        (x / d / "logs" / ("%s_%02d.log" % (name, i))).write_text("NOISE_START {}\nNOISE_END " + json.dumps({"amplitude_m": 0.0, "rows": {"n1": n // 2, "n2": n - n // 2}, "stop_reason": "range done"}) + "\n")
    return out + (["%s ZQ_ROW_DONE zero 06 %s" % (stamp(parts[-1][1]), g)] if done else [])


def world(name, rate241=600.0, share_left=10, claimed=("order 07 139", "order 08 133"), end06="RUN_241_END rc 0 x", speed133="640.0", speed139="610.0", run08=("PASS", "WAITS")):
    w = ROOT / name
    s139, z139 = w / "139/thsxw_mtr_womd_share_pkg_20261212", w / "139/thsxw_mtr_womd06_139_zero_20261214/pkg"
    s133, z133 = w / "133/thsxw_mtr_womd_share_pkg_20261212", w / "nas/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg"
    x = w / "241/cl1138_gpu1"
    for p in (s139 / "claims", z139 / "claims", s133, z133, x / "run_s06", x / "s08/run_s08"):
        p.mkdir(parents=True)
    now = time.time()
    line = "2026-12-14T09:00:00+08:00 SQ_COMPUTED shared 07 amp2_1p0m seg_2250_3000 loop_seconds: 1136.9 rows_per_s: %s write_drain_s: 0.7\n"
    for s, v in ((s133, speed133), (s139, speed139)):
        (s / "queue.log").write_text("2026-12-13T16:00:00+08:00 SQ_START x\n" + (line % v if v else ""))
    (s139 / "SHARE_TABLE.txt").write_bytes(SHARE)
    for r in SHARE.decode().splitlines()[:80 - share_left]:
        (s139 / "claims" / r.replace(" ", "__")).write_text("133-1 133 x\n")
    (z139 / "TABLE.txt").write_bytes(TABLE)
    for p in (z133, z139):
        (p / "queue.log").write_text("%s ZQ_START host x pid 1\n" % stamp(now - 9000))
    for r in claimed:
        row, h = r.rsplit(" ", 1)
        (z139 / "claims" / row.replace(" ", "__")).write_text("%s-1 %s x\n" % (h, h))
    t, log = now - 60000, []
    for k, r in enumerate(["order 06"] + ["zero 06 " + g for g in M.SEG]):
        log.append("%s ZQ_CLAIMED %d %s" % (stamp(t), k + 1, r))
        t0 = t
        t += 4800 if k == 0 else M.ZERO[r[8:]] / (rate241 if k != 3 else rate241 * .98)
        log += steps(x, "run_s06", k, r[8:], [(t0, t, M.ZERO[r[8:]])]) if k else []
    log += [stamp(t) + " ZQ_NO_ROW NONE_LEFT", stamp(t) + " ZQ_DONE rows done on this host: 9", end06]
    (x / "run_s06/queue.log").write_text("\n".join(log) + "\n")
    words = {"PASS": "%s S08_CHECK_PASS a b" % stamp(now - 60), "WAITS": "%s S08_WAITS_FOR_ROWS f" % stamp(now - 60), "FAIL": "%s S08_CHECK_NOT_PASSED H-1 seed 08" % stamp(now - 60), "OLD": "%s S08_CHECK_PASS a b" % stamp(now - 9500),
             "LIMIT": "%s S08_ROWS_LIMIT no row list came" % stamp(now - 5), "END": "RUN_241_S08_END rc 5 x"}
    if run08:
        (x / "s08/run_s08/queue.log").write_text("".join(words[k] + "\n" for k in run08))
    fake = [sys.executable, str(H / "fake_host.py")]
    conf = dict(CONF, cmd133=fake + ["133", str(w)], cmd139=fake + ["139", str(w)], cmd241=fake + ["241", str(w)], gap_s=0, retry_s=.1)
    return w, z139, x / "s08/ROWS_S08.json", conf


def call(w, conf, name, back=False):
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        try:
            m = V.Mover(conf, w / name)
            m.back() if back else m.go()
        except SystemExit as exc:
            rc = exc.code
    return rc, said.getvalue()


def claims(z):
    return {p.name.replace("__", " "): p.read_text().split(" ")[0] for p in (z / "claims").iterdir()}


# ---- counting from real readings
for name, change in (("slow241", {"rate241": 60.0, "share_left": 0}), ("no_end06", {"end06": ""}), ("rc4_06", {"end06": "RUN_241_END rc 4 x"}), ("no_139", {"speed139": ""}), ("no_free", {"claimed": tuple("%s 133" % r for r in Z08)})):
    w, z, f, conf = world(name, **change)
    before = claims(z)
    rc, said = call(w, conf, "rec")
    d = json.loads(f.read_text())
    case("count is 0 (%s): nothing is reserved, an empty row list goes to 241" % name, rc == 0 and "MOVE_COUNT 0 |" in said and claims(z) == before and d["rows"] == [] and "take" not in " ".join(p.name for p in (w / "rec").iterdir()), said)
w, z, f, conf = world("slow241_much_left", rate241=60.0)
rc, said = call(w, conf, "rec")
case("241 is slow but very much work is left: one row, by hand 11491 s against 15500 s and more, two rows would be too many", rc == 0 and "MOVE_COUNT 1 |" in said and json.loads(f.read_text())["rows"] == Z08[-1:], said)
w, z, f, conf = world("all")
rc, said = call(w, conf, "rec")
n = int(said.split("MOVE_COUNT ")[-1].split(" ")[0]) if rc else json.loads(f.read_text())["count"]
got = json.loads(f.read_text())
case("the formula gives N > 0: the last N rows of 08 are reserved, the list on 241 holds these rows with their claim texts", rc == 0 and 0 < n <= 8 and got["rows"] == Z08[-n:] and {r for r, t in claims(z).items() if t == "241-s08-1"} == set(Z08[-n:])
     and s08_run.rows_of(f.read_bytes(), CFG["move_rows"]) == Z08[-n:], said)

# ---- a row another host has
w, z, f, conf = world("taken", claimed=("order 07 139", "order 08 133", "zero 08 5250 5858 133", "zero 08 4500 5250 139"))
before = claims(z)
rc, said = call(w, conf, "rec")
d = json.loads(f.read_text())
case("two rows of 08 are with 133 and 139 already: not obtained, not in the list for 241, their claim files are unchanged", rc == 0 and not {"zero 08 5250 5858", "zero 08 4500 5250"} & set(d["rows"]) and d["rows"] and all(claims(z)[r] == t for r, t in before.items()), said)
for what, hold in (("one", Z08[-1:]), ("all", Z08)):
    w, z, f, conf = world("race_" + what)
    # between the reading of 139 and the reservation the other host takes rows: done at the moment the reserving program arrives
    plain = V.Mover.reserve

    def reserve(self, *a):
        for r in hold:
            assert claim_row.put(z / "claims" / r.replace(" ", "__"), "133-9 133 " + stamp(time.time()))
        return plain(self, *a)
    V.Mover.reserve = reserve
    rc, said = call(w, conf, "rec")
    V.Mover.reserve = plain
    d = json.loads(f.read_text())
    ok = rc == 0 and "PASSED_OVER" in said and not set(hold) & set(d["rows"]) and all(claims(z)[r] == "133-9" for r in hold)
    if what == "one":
        case("133 takes the last row between the count and the reservation: passed over, 241 gets other free rows only", ok and len(d["rows"]) == d["count"], said)
    else:
        class Stub(s08_run.Q.Queue):      # the run on 241 with this very row list: s08_run.main() itself, the check and the rows replaced by marks
            marks = []

            def host_check(self, seed, packing, folder):
                p = folder / "HOST_CHECK_formal_241.json"
                p.write_text("{}")
                return p

            def zero_row(self, *a):
                self.marks.append(a)
        c = dict(CFG, home=str(w / "run/pkg"), work=str(w / "run"), order={"08": str(w / "run/check")}, rows_file=str(f))
        (w / "run/pkg").mkdir(parents=True)
        with contextlib.redirect_stdout(io.StringIO()) as run:
            rc2 = s08_run.main(c, Stub)
        case("133 takes every free row of 08 first: 241 obtains none, the run on 241 ends and starts nothing", ok and d["rows"] == [] and rc2 == 0 and not Stub.marks and "S08_NO_ROWS" in run.getvalue() and "ZQ_CLAIMED" not in run.getvalue(), said + run.getvalue())
for k in range(20):      # 133 and 139 claim as fast as they can while 241 reserves
    home = ROOT / ("threads/%02d" % k)
    home.mkdir(parents=True)
    (home / "TABLE.txt").write_bytes(TABLE)
    had, out = {"133": [], "139": []}, []

    def host(h):
        i = 1
        while True:
            a = claim_row.take("%s-%d" % (h, i), h, SHA, home)
            if not a.startswith("CLAIMED"):
                return
            had[h].append(a[8:])
            i += 1
    ts = [threading.Thread(target=host, args=(h,)) for h in had] + [threading.Thread(target=lambda: R.main(home, SHA, "take", "241-s08-1", 5, lambda *a: out.append(a)))]
    [t.start() for t in ts]
    [t.join() for t in ts]
    ours = [a[1] for a in out if a[0] == "RESERVED"]
    good = sorted(had["133"] + had["139"] + ours) == sorted(ALL) and len(ours) <= 5
    if not good:
        break
case("20 times: 133, 139 and 241 at the same table at the same moment: every one of the 18 rows has exactly one owner", good, (len(had["133"]), len(had["139"]), ours))

# ---- answers that get lost
w, z, f, conf = world("lost139")
(w / "DOWN_133").write_text("1")
keep = V.Mover.reserve
V.Mover.reserve = lambda self, *a: ((w / "LOST_139").write_text("2"), keep(self, *a))[1]
rc, said = call(w, conf, "rec")
V.Mover.reserve = keep
d = json.loads(f.read_text())
case("133 does not answer once; the answer of the reservation is lost twice: asked again with the same token, the same rows, no row too many", rc == 0 and len(d["rows"]) == d["count"] == sum(t == "241-s08-1" for t in claims(z).values()) and len(list((w / "rec").glob("*_139_take.txt"))) == 3, said)
w, z, f, conf = world("lost241")
keep = V.Mover.reserve
V.Mover.reserve = lambda self, *a: (keep(self, *a), (w / "DOWN_241").write_text("4"))[0]
rc, said = call(w, conf, "rec")
V.Mover.reserve = keep
held = sorted(r for r, t in claims(z).items() if t == "241-s08-1")
rc2, said2 = call(w, conf, "rec2")
d = json.loads(f.read_text())
case("241 cannot be reached after the reservation: exit 6, nothing is given back; called again: the same rows, nothing counted again", rc == 6 and held and rc2 == 0 and sorted(d["rows"]) == held and "reserved by an earlier call" in said2 and len(claims(z)) == 2 + len(held), said2)

# ---- moments at which no row may be taken
for name, run, want in (("check_failed", ("FAIL", "END"), 4), ("no_run", (), 3), ("too_late", ("OLD", "WAITS"), 3), ("over", ("PASS", "WAITS", "LIMIT", "END"), 3)):
    w, z, f, conf = world(name, run08=run)
    before = claims(z)
    rc, said = call(w, conf, "rec")
    case("241 is not ready (%s): no row is reserved, no list is sent" % name, rc == want and claims(z) == before and not f.exists() and not list((w / "rec").glob("*139*")), said)
w, z, f, conf = world("stop_all")
(z / "STOP_ALL").write_text("139 x a property check failed\n")
rc, said = call(w, conf, "rec")
case("STOP_ALL is written on 139: count 0, no row is reserved", rc == 0 and "STOP_ALL is written" in said and len(claims(z)) == 2, said)
out = []
rc = R.main(z, SHA, "take", "241-s08-1", 3, lambda *a: out.append(a))
case("the reserving program itself refuses with STOP_ALL, another table digest and a token of another host", rc == 3 and len(claims(z)) == 2 and all(R.main(z, *a, lambda *b: None) == 3 for a in ((SHA[:-1] + "x", "take", "241-s08-1", 3), (SHA, "take", "133-9", 3))), out)

# ---- giving back
w, z, f, conf = world("back", run08=("PASS", "WAITS", "LIMIT", "END"))
(z / "claims/zero__08__5250__5858").write_text("241-s08-1 241 x\n")
(z / "claims/zero__08__4500__5250").write_text("133-4 133 x\n")
rc, said = call(w, conf, "rec", back=True)
again = claim_row.take("139-7", "139", SHA, z)
case("the wait on 241 ran out: the reserved row is given back (renamed, kept), a row of 133 is not touched, the table gives rows again", rc == 0 and "zero 08 5250 5858" not in claims(z) and claims(z)["zero 08 4500 5250"] == "133-4" and len(list((z / "claims_given_back").iterdir())) == 1 and again.startswith("CLAIMED"), said)
w, z, f, conf = world("back_running")
(z / "claims/zero__08__5250__5858").write_text("241-s08-1 241 x\n")
rc, said = call(w, conf, "rec", back=True)
case("the run on 241 is not over: nothing is given back", rc == 3 and claims(z)["zero 08 5250 5858"] == "241-s08-1", said)
print("TEST_MOVE_PC", "ALL_PASS" if all(RES) else "FAIL", "%d of %d" % (sum(RES), len(RES)), flush=True)
sys.exit(0 if all(RES) else 1)
