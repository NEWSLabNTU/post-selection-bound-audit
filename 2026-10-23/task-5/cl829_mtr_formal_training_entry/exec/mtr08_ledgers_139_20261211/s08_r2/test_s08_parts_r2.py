"""CPU test of s08_r2/s08_parts.py (CL1017 seed-08 certificate parts A/B), r2 of test_s08_parts_r1.py; stand-ins only: fake windows, fake shards, a fake
clock-free forward (sleep per action), scaled hours. Run on the PC: python -B test_s08_parts_r1.py OUT_DIR
Prints CASE <name> PASS|FAIL lines and TEST_RESULT PASS|FAIL. Writes only under OUT_DIR (must not exist)."""
import hashlib
import json
import random
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s08_parts as P  # noqa: E402

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True)
random.seed(20261212)
N = 120
ACTS = [random.randint(20, 120) for _ in range(N)]
IDS = ["win-%04d" % i for i in range(N)]
TOTAL = sum(ACTS)
results = []


def case(name, ok, detail=""):
    results.append(ok)
    print("CASE %s %s %s" % (name, "PASS" if ok else "FAIL", detail), flush=True)


def make_compute(part, per_action_s, crash_at=None, seen=None, slow_after=None):
    (Path(part) / "w").mkdir(parents=True, exist_ok=True)
    count = [0]

    def compute(i):
        if crash_at is not None and i == crash_at:
            raise RuntimeError("simulated crash at %d" % i)
        count[0] += 1
        f = 4.0 if slow_after is not None and count[0] > slow_after else 1.0
        time.sleep(ACTS[i] * per_action_s * f)
        data = hashlib.sha256(("shard-%d" % i).encode()).digest() * 8
        rel = "w/%s.npz" % IDS[i]
        (Path(part) / rel).write_bytes(data)
        if seen is not None:
            seen.append(i)
        return {"window_id": IDS[i], "file": rel, "sha256": hashlib.sha256(data).hexdigest(), "n_actions": ACTS[i]}
    return compute


def quiet(_):
    pass


class FakeCorun(P.Corun):
    def __init__(self, *a, dense_after=None, start=None, **k):
        super().__init__(*a, **k)
        self.dense_after = dense_after
        self.start = start

    def dense_alive(self):
        return self.dense_after is not None and time.time() - self.start >= self.dense_after


def run_pair(tag, b_rate, a_rate, a_delay, first_hour, stop_b_after=None, corun_kw=None, rate1h=None, rebalance=1e9,
             slow_after=None):
    root = OUT / tag
    coord, pa, pb = root / "coord", root / "A", root / "B"
    for d in (coord, pa, pb):
        d.mkdir(parents=True)
    stop_b = root / "STOP_B"
    stop_a = root / "STOP_A"
    seen_a, seen_b = [], []
    res = {}
    corun = None
    t_start = time.time()
    if corun_kw is not None:
        corun = FakeCorun(pb, "unused", rate1h or (root / "RATE_1H.json"), time.time, start=t_start, **corun_kw)

    def b():
        res["b"] = P.run_b(pb, coord, ACTS, make_compute(pb, 1.0 / b_rate, seen=seen_b, slow_after=slow_after), stop_b,
                           t_start + a_delay, rate_a=a_rate, first_hour_s=first_hour, rebalance_s=rebalance,
                           corun=corun, log=quiet)

    def a():
        time.sleep(a_delay)
        res["a"] = P.run_a(pa, coord, ACTS, make_compute(pa, 1.0 / a_rate, seen=seen_a), stop_a, poll_s=0.02,
                           wait_limit_s=30, log=quiet)

    tb, ta = threading.Thread(target=b), threading.Thread(target=a)
    tb.start(); ta.start()
    if stop_b_after is not None:
        time.sleep(stop_b_after)
        stop_b.write_text("stop")
    tb.join(); ta.join()
    rows, src, info = P.merge_rows(IDS, ACTS, pa, pb, TOTAL)
    overlap = set(seen_a) & set(seen_b)
    st = P.coord_state(coord)
    return res, info, overlap, st, time.time() - t_start, root


# 1 normal: B finishes at its floor, A runs up to the floor
res, info, overlap, st, wall, root = run_pair("normal", b_rate=4000.0, a_rate=4000.0, a_delay=0.3, first_hour=0.4)
case("normal_cover", res["b"][0] == "done" and res["a"][0] == "done" and not overlap
     and info["a_windows"] + info["b_windows"] == N and st["floor"] is not None,
     "b %s a %s floor %s info %s wall %.2f" % (res["b"], res["a"], st["floor"], info, wall))

# 2 B stopped by its stop file after the floor: A extends to B's lowest window
res, info, overlap, st, wall, root = run_pair("stop_after_floor", b_rate=3000.0, a_rate=1500.0, a_delay=0.3,
                                              first_hour=0.3, stop_b_after=1.2)
case("stop_after_floor", res["b"][0] == "stopped" and res["a"][0] == "done" and not overlap
     and res["a"][1] == res["b"][1] and info["a_windows"] + info["b_windows"] == N,
     "b %s a %s floor %s info %s" % (res["b"], res["a"], st["floor"], info))

# 3 B stopped before its floor was written: A waits for the stop event and covers [0, L)
res, info, overlap, st, wall, root = run_pair("stop_before_floor", b_rate=3000.0, a_rate=3000.0, a_delay=0.2,
                                              first_hour=50.0, stop_b_after=0.5)
case("stop_before_floor", res["b"][0] == "stopped" and st["floor"] is None and res["a"][0] == "done" and not overlap
     and info["a_windows"] + info["b_windows"] == N, "b %s a %s info %s" % (res["b"], res["a"], info))

# 4 co-run rule: DenseTNT seen after B ran a full (scaled) hour alone; RATE_1H ratio 0.5 -> B stops, A takes the rest
tmp = OUT / "rate_low.json"; tmp.write_text(json.dumps({"rows_per_s": 1, "solo_rows_per_s": 2, "ratio": 0.5, "time": "t", "gpu_processes": []}))
res, info, overlap, st, wall, root = run_pair("corun_low", b_rate=2000.0, a_rate=2000.0, a_delay=0.2, first_hour=50.0,
                                              corun_kw={"dense_after": 0.5, "hour_s": 0.4}, rate1h=tmp)
cr = json.loads((root / "B" / "CORUN.json").read_text())
case("corun_low_stops", res["b"][0] == "stopped" and cr.get("decision") == "stop" and cr.get("b_solo_rate")
     and not overlap and info["a_windows"] + info["b_windows"] == N, "b %s decision %s reason %s" % (res["b"], cr.get("decision"), cr.get("reason")))

# 5 co-run rule: ratio 0.9 and B unchanged -> continue
tmp = OUT / "rate_ok.json"; tmp.write_text(json.dumps({"rows_per_s": 9, "solo_rows_per_s": 10, "ratio": 0.9, "time": "t", "gpu_processes": []}))
res, info, overlap, st, wall, root = run_pair("corun_ok", b_rate=3000.0, a_rate=3000.0, a_delay=0.2, first_hour=0.9,
                                              corun_kw={"dense_after": 0.45, "hour_s": 0.3}, rate1h=tmp)
cr = json.loads((root / "B" / "CORUN.json").read_text())
case("corun_ok_continues", res["b"][0] == "done" and cr.get("decision") == "continue" and not overlap
     and info["a_windows"] + info["b_windows"] == N, "b %s decision %s ratio_b %s" % (res["b"], cr.get("decision"), cr.get("ratio_b")))

# 6 co-run rule: RATE_1H missing -> stop after 1.5 (scaled) hours
res, info, overlap, st, wall, root = run_pair("corun_missing", b_rate=2000.0, a_rate=2000.0, a_delay=0.2, first_hour=50.0,
                                              corun_kw={"dense_after": 0.4, "hour_s": 0.3}, rate1h=OUT / "absent.json")
cr = json.loads((root / "B" / "CORUN.json").read_text())
case("corun_missing_stops", res["b"][0] == "stopped" and "missing" in cr.get("reason", "") and not overlap
     and info["a_windows"] + info["b_windows"] == N, "reason %s" % cr.get("reason"))

# 7 co-run with less than an hour alone: solo rate None, judged on the DenseTNT ratio only (0.9 -> continue)
res, info, overlap, st, wall, root = run_pair("corun_no_solo", b_rate=3000.0, a_rate=3000.0, a_delay=0.2, first_hour=0.9,
                                              corun_kw={"dense_after": 0.05, "hour_s": 0.3}, rate1h=OUT / "rate_ok.json")
cr = json.loads((root / "B" / "CORUN.json").read_text())
case("corun_no_solo", cr.get("b_solo_rate") is None and cr.get("decision") == "continue" and cr.get("ratio_b") is None
     and not overlap, "basis %s" % cr.get("b_solo_basis", "")[:60])

# 8 B crash, resume, refuse after done
root = OUT / "resume"; coord, pb = root / "coord", root / "B"; coord.mkdir(parents=True); pb.mkdir()
try:
    P.run_b(pb, coord, ACTS, make_compute(pb, 1e-5, crash_at=100), root / "STOP", time.time(), first_hour_s=0.01, log=quiet)
    crashed = False
except RuntimeError:
    crashed = True
r1 = P.load_progress(pb)
out = P.run_b(pb, coord, ACTS, make_compute(pb, 1e-5), root / "STOP", time.time(), first_hour_s=0.01, log=quiet)
r2 = P.load_progress(pb)
try:
    P.run_b(pb, coord, ACTS, make_compute(pb, 1e-5), root / "STOP", time.time(), log=quiet)
    refused = False
except P.PartRefused:
    refused = True
case("resume_b", crashed and len(r1) == N - 101 and out[0] == "done" and sorted(r["ordinal"] for r in r2) == list(range(out[1], N))
     and refused, "rows before %d after %d lowest %d" % (len(r1), len(r2), out[1]))

# 9 tampered shard is refused on load
f = pb / r2[0]["file"]; data = bytearray(f.read_bytes()); data[0] ^= 1; f.write_bytes(bytes(data))
try:
    P.load_progress(pb); tamper = False
except P.PartRefused:
    tamper = True
case("tampered_shard_refused", tamper)

# 10 merge refuses overlap and gaps
root = OUT / "merge_bad"; a, b = root / "A", root / "B"
for d in (a, b):
    d.mkdir(parents=True)
ca, cb = make_compute(a, 0), make_compute(b, 0)
for i in range(0, 61):
    r = ca(i); r.update(ordinal=i, t_start=0, t_end=0, cum_actions=0); P.append_line(a / P.PROGRESS, r)
for i in range(60, N):
    r = cb(i); r.update(ordinal=i, t_start=0, t_end=0, cum_actions=0); P.append_line(b / P.PROGRESS, r)
try:
    P.merge_rows(IDS, ACTS, a, b, TOTAL); ov = False
except P.PartRefused as e:
    ov = "overlap" in str(e)
root2 = OUT / "merge_gap"; a2, b2 = root2 / "A", root2 / "B"
for d in (a2, b2):
    d.mkdir(parents=True)
ca, cb = make_compute(a2, 0), make_compute(b2, 0)
for i in range(0, 59):
    r = ca(i); r.update(ordinal=i, t_start=0, t_end=0, cum_actions=0); P.append_line(a2 / P.PROGRESS, r)
for i in range(60, N):
    r = cb(i); r.update(ordinal=i, t_start=0, t_end=0, cum_actions=0); P.append_line(b2 / P.PROGRESS, r)
try:
    P.merge_rows(IDS, ACTS, a2, b2, TOTAL); gap = False
except P.PartRefused as e:
    gap = "uncovered" in str(e)
case("merge_refuses_overlap_and_gap", ov and gap)

# 11 balanced floor: equal rates, no delay -> about half the actions each side
fl = P.balanced_floor([10] * 100, 100, 5.0, 5.0, 0.0)
fl2 = P.balanced_floor([10] * 100, 100, 5.0, 5.0, 100.0)
case("balanced_floor", fl["floor"] == 50 and fl2["floor"] == 25, "%s %s" % (fl, fl2))

# 12 partial trailing line in the event file is ignored; a lower later floor does not lower the floor
cdir = OUT / "partial"; cdir.mkdir()
(cdir / P.EVENTS).write_bytes(b'{"kind": "floor", "floor": 7}\n{"kind": "floor", "floor": 5}\n{"kind": "done", "lowe')
st = P.coord_state(cdir)
case("partial_event_line_ignored_floor_never_falls", st["floor"] == 7 and st["done"] is None)

# 13 B slows to a quarter after its floor: the hourly re-balance raises the floor, A follows, no overlap, no hole
res, info, overlap, st, wall, root = run_pair("slowdown", b_rate=4000.0, a_rate=4000.0, a_delay=0.3, first_hour=0.4,
                                              rebalance=0.3, slow_after=25)
floors = [e["floor"] for e in P.read_lines(root / "coord" / P.EVENTS) if e["kind"] == "floor"]
case("slowdown_floor_rises", len(floors) >= 2 and floors == sorted(floors) and floors[-1] > floors[0] and not overlap
     and res["a"][1] == res["b"][1] and info["a_windows"] + info["b_windows"] == N,
     "floors %s b %s a %s" % (floors, res["b"], res["a"]))

print("TEST_RESULT %s cases %d failed %d" % ("PASS" if all(results) else "FAIL", len(results), results.count(False)))
