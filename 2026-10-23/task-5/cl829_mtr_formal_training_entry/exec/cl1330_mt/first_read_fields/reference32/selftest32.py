# -*- coding: utf-8 -*-
"""Self-test of reference32.py on made-up data.  Part A: hand-computed cases.  Part B: 12 random windows checked
against a second, differently written calculation (numpy).  Prints observed and expected; copies the output to
selftest32.txt beside this file.  Run: python -B selftest32.py"""
import copy
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reference32 as ref                                                                         # noqa: E402

LINES, FAILS, CHECKS = [], [], [0]


def say(text):
    LINES.append(text)
    print(text)


def same(a, b, tol):
    if a is None or b is None or isinstance(a, (str, bool)) or isinstance(b, (str, bool)):
        return a is b or a == b
    if isinstance(a, dict):
        return isinstance(b, dict) and set(a) == set(b) and all(same(a[k], b[k], tol) for k in a)
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(same(x, y, tol) for x, y in zip(a, b))
    return abs(float(a) - float(b)) <= tol


def check(name, observed, expected, tol=1e-9):
    ok = same(observed, expected, tol)
    CHECKS[0] += 1
    if not ok:
        FAILS.append(name)
    say("%s | %s\n     observed %r\n     expected %r" % ("PASS" if ok else "FAIL", name, observed, expected))


def refused(name, call):
    CHECKS[0] += 1
    try:
        call()
    except AssertionError as exc:
        say("PASS | %s\n     observed refused: %s\n     expected refused" % (name, exc))
        return
    FAILS.append(name)
    say("FAIL | %s\n     observed accepted\n     expected refused" % name)


# ================================================================ Part A: hand cases
T = np.arange(1, 31, dtype=np.float64)
TRUTH = np.stack([T, np.zeros(30)], axis=1)                 # truth: 1 m per frame along x


def window(wid, rows, speed=6.0, accel=0.0, cv_off=2.0, mask_gap=None):
    """rows: list of (kept six in returned order, {raw id: constant offset (dx,dy)}, {raw id: probability}).
    Paths without an offset sit 200+q metres to the side."""
    m = len(rows)
    traj = np.zeros((m, 64, 30, 2))
    probs = np.zeros((m, 64))
    kept = np.zeros((m, 6), dtype=int)
    for r, (six, off, p) in enumerate(rows):
        for q in range(64):
            traj[r, q] = TRUTH + np.array(off.get(q, (0.0, 200.0 + q)))
        rest = (1.0 - sum(p.values())) / (64 - len(p))
        probs[r] = rest
        for q, v in p.items():
            probs[r, q] = v
        kept[r] = six
    th = (np.arange(21) - 20) / 10.0
    hist = np.stack([speed * th + 0.5 * accel * th * th, np.zeros(21)], axis=1)
    mask = np.ones(21, dtype=bool)
    if mask_gap is not None:
        mask[mask_gap] = False
        hist[mask_gap] = np.nan
    cv = None if cv_off is None else TRUTH + np.array([cv_off, 0.0])
    return {"id": wid, "L": m - 1, "traj": traj, "probs": probs, "kept": kept, "y": TRUTH.copy(), "cv": cv,
            "speed": speed, "hist_xy": hist, "mask": mask}


K0 = [7, 3, 20, 21, 22, 23]
H = [
    # 0: errors of raw 7 (3,4); r1 -> (3,0); r2 same path, six reordered; r3 raw 9 enters with (0,4), 7 leaves
    window("w10", [(K0, {7: (3, 4)}, {7: .5}), (K0, {7: (3, 0)}, {7: .5}),
                   ([23, 22, 7, 21, 20, 3], {7: (3, 4)}, {7: .5}),
                   ([9, 3, 20, 21, 22, 23], {9: (0, 4), 7: (6, 8)}, {7: .5})]),
    # 1: raw 5 (3,0); r1 -> (0,4) loss in the band; r2 raw 6 (5,0) takes over; r3 dead zone
    window("w2", [([5, 6, 30, 31, 32, 33], {5: (3, 0)}, {5: .5}), ([5, 6, 30, 31, 32, 33], {5: (0, 4)}, {5: .5}),
                  ([5, 6, 30, 31, 32, 33], {5: (9, 0), 6: (5, 0)}, {5: .5}),
                  ([5, 6, 30, 31, 32, 33], {5: (3.0005, 0)}, {5: .5})]),
    # 2: raw 0 exactly on the truth; r1 -> (0,3); r2 unchanged; r3 raw 1 enters with (.5,0), raw 0 at (8,0)
    window("w1", [([0, 10, 11, 12, 13, 14], {0: (0, 0)}, {0: .5}), ([0, 10, 11, 12, 13, 14], {0: (0, 3)}, {0: .5}),
                  ([0, 10, 11, 12, 13, 14], {0: (0, 0)}, {0: .5}),
                  ([0, 1, 11, 12, 13, 14], {0: (8, 0), 1: (.5, 0)}, {0: .5})]),
    # 3: exact tie of 40 and 12, 40 first in the list and Top-1; the lowest raw ID 12 must win
    window("w30", [([40, 12, 50, 51, 52, 53], {40: (0, 2), 12: (0, -2)}, {40: .5}),
                   ([40, 12, 50, 51, 52, 53], {40: (0, 2), 12: (0, -2)}, {40: .5}),
                   ([40, 12, 50, 51, 52, 53], {40: (0, 2), 12: (0, -1)}, {40: .5}),
                   ([40, 13, 50, 51, 52, 53], {40: (0, 2), 12: (0, -1)}, {40: .5})]),
    # 4: empty pool; Top-1 (raw 60) outside the six; r2 has a probability tie 60/61
    window("w4", [([2, 33, 34, 35, 36, 37], {2: (0, -5), 60: (0, 10)}, {60: .5}),
                  ([2, 33, 34, 35, 36, 37], {2: (0, -4), 60: (0, 9)}, {60: .5}),
                  ([2, 33, 34, 35, 36, 37], {2: (0, -7), 60: (0, 10), 61: (0, 1)}, {60: .4, 61: .4}),
                  ([2, 33, 34, 35, 36, 37], {2: (0, -5), 60: (0, 12)}, {60: .5})], cv_off=None),
]
HD = [(3,) * 20, (4,) * 10 + (0,) * 10, (1,) * 20, (2,) * 20, ()]
MH = np.array([[0, 1, 2, 3, 4], [4, 4, 4, 4, 4], [0, 0, 1, 1, 2]])

say("PART A - hand cases (5 windows, 15 deletions)")
R = ref.projection(H, HD)
act = R["per_action"]["min6"]
trip = [[[a["raw_id"], a["D"], a["g"], a["B"]] for a in w["actions"]] for w in act]
check("S0 selected raw IDs (tie in window 3 -> 12, not the Top-1 40)", [w["S0_raw_id"] for w in act], [7, 5, 0, 12, 2])
check("window 0: raw id, D, g, B", trip[0], [[7, 2000, 3200, 1600], [7, 0, 0, 0], [9, 1000, 1800, 900]])
check("window 1", trip[1], [[5, -1000, 3000, 1000 * 25 / 6], [6, -2000, -2000, 1000 * 4 / 6],
                            [5, -.5, -.5, 1000 * 25e-8 / 6]])
check("window 2 (zero baseline error)", trip[2], [[0, -3000, 0, 6000], [0, 0, 0, 0], [1, -500, 0, 1000]])
check("window 3 (tie)", trip[3], [[12, 0, 0, 0], [12, 1000, 1000, 250], [40, 0, 4000, 4000]])
check("window 4", trip[4], [[2, 1000, 1000, 100], [2, -2000, -2000, 400], [2, 0, 0, 0]])


def cell(h, l, c, a, p):
    return {"L": h / l, "K": c / a, "p": p / a, "loss_hits": h, "losses": l, "certified": c, "actions": a,
            "agreement_hits": p}


check("cell primary", R["cells"]["primary"], cell(2, 5, 6, 9, 6))
check("cell switch", R["cells"]["switch"], cell(1, 2, 2, 3, 2))
check("cell stay", R["cells"]["stay"], cell(1, 3, 4, 6, 4))
check("Top-1 ids per window (S0 then deletions; tie 60/61 -> 60)",
      [[w["S0_raw_id"]] + [a["raw_id"] for a in w["actions"]] for w in R["per_action"]["top1"]],
      [[7] * 4, [5] * 4, [0] * 4, [40] * 4, [60] * 4])
check("cell top1", R["cells"]["top1"], cell(3, 6, 5, 8, 5))
check("donor own", R["donor"]["own"], {"gains": [0, 0, 3], "losses": [1, 2, 1], "differences": [-.25, -.5, .75],
                                       "TV": .75})
check("donor donor", R["donor"]["donor"],
      {"gains": [20, 40, 0], "losses": [40, 30, 10], "differences": [1 / 3 - .5, 2 / 3 - .375, -.125],
       "TV": (.5 - 1 / 3 + 2 / 3 - .375 + .125) / 2})
check("windows, empty pools, contributing, g=0, zero pairs",
      [R[k] for k in ("windows", "empty_pool_windows", "contributing_windows", "g_zero", "zero_error_time_pairs")],
      [5, 1, 5, 2, 30])
check("band 0<=g<=B: D of -3000, -1000, -500", R["band"],
      {"actions": 3, "D": {"n": 3, "min": -3000, "q05": -2800, "q25": -2000, "median": -1000, "mean": -1500,
                           "q75": -750, "q95": -550, "max": -500}})
bs = [100, 250, 400, 2000 / 3, 900, 1000, 1600, 12500 / 3, 6000]
check("B over |D|>1", R["B_summary"], {"n": 9, "min": 100, "q05": 160, "q25": 400, "median": 900, "mean": sum(bs) / 9,
                                       "q75": 1600, "q95": .6 * 6000 + .4 * 12500 / 3, "max": 6000})
two = lambda a, w: {"actions": a, "windows": w}                                                   # noqa: E731
check("identity", R["identity"], {"switched": two(4, 4), "entered": two(2, 2), "left": two(2, 2), "either": two(3, 3),
                                  "deletion_top1_outside": two(4, 2), "S0_top1_outside_windows": 1})

# first replicates by expansion: ids sorted by bytes are w1, w10, w2, w30, w4 = ledger positions 2, 0, 1, 3, 4
g7 = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122, 35, 7])))
hand = {0: (0, 0, 2, 2, 2), 1: (1, 2, 1, 2, 1), 2: (0, 2, 0, 2, 0), 3: (0, 0, 1, 1, 1), 4: (1, 1, 2, 2, 2)}
exp, obs = [], []
for r in range(1000):
    pick = [[2, 0, 1, 3, 4][int(k)] for k in g7.integers(0, 5, size=5, dtype=np.int64)]
    h, l, c, a, p = [sum(hand[i][k] for i in pick) for k in range(5)]
    exp.append([h / l if l else None, c / a, p / a])
    obs.append([None if math.isnan(v) else float(v) for v in R["replicates"][r, :3]])
CHECKS[0] += 1
bad = [r for r in range(1000) if not same(obs[r], exp[r], 1e-15)]
FAILS.extend(["replicates by hand counts"] if bad else [])
say("%s | 1000 replicates of L, K, p from hand counts, windows sorted w1 w10 w2 w30 w4\n     observed %d different, first %r"
    "\n     expected 0 different, first %r" % ("FAIL" if bad else "PASS", len(bad), obs[0], exp[0]))
check("L interval is None because some replicate has no loss", [R["intervals"]["L"] is None,
      R["replicates_undefined"]["L"]], [True, sum(1 for e in exp if e[0] is None)])
check("K, p always defined", [R["replicates_undefined"]["K"], R["intervals"]["K"] is not None], [0, True])

changed = copy.deepcopy(H)
for w in changed:
    w["kept"] = w["kept"][:, ::-1].copy()
R2 = ref.projection(changed, HD)
check("reversing the returned order changes nothing", [R2["cells"], R2["identity"], R2["donor"]],
      [R["cells"], R["identity"], R["donor"]], 0)
swapped = [HD[0], HD[1], (0,) * 20, HD[3], HD[4]]
check("another donor changes the donor table but not the own one",
      [ref.projection(H, swapped)["donor"]["donor"] == R["donor"]["donor"],
       ref.projection(H, swapped)["donor"]["own"] == R["donor"]["own"]], [False, True])
refused("a donor index outside the window list", lambda: ref.projection(H[:4], HD[:4]))
less = ref.projection(H[:4], [HD[0], (0,) * 20, HD[2], HD[3]])
check("dropping the window with the Top-1 outside the six is visible", [less["windows"], less["cells"]["primary"]["actions"]],
      [4, 7])
refused("a kept row with a repeated raw ID", lambda: ref.projection(
    [dict(H[0], kept=np.array([[7, 7, 3, 20, 21, 22]] * 4))], [()]))

# ---- 12b by hand: weights .75 on raw 3 (x error +4) and .25 on raw 10 (x error -8)
say("\nPART A - item 12b (6 windows)")
speeds, accels = [0.2, 0.5, 4.9, 5.0, 10.0, 12.0], [0.0, -1.0, 0.5, 0.75, -0.75, 0.25]
P = [window("p%d" % i, [([3, 10, 20, 21, 22, 23], {3: (4 + i, 7), 10: (-8 + i, 0)}, {3: .75, 10: .25})], speeds[i],
            accels[i], cv_off=None if i == 5 else float(i), mask_gap=15 if i == 4 else None) for i in range(6)]
P[2]["hist_xy"][10:, 0] = [4.9 * t + 0.2 * t * t for t in [(k - 20) / 10 for k in range(10, 21)]]   # a0 = 0.4
MP = np.array([[0, 1, 2, 3, 4, 5], [0, 0, 0, 0, 0, 0], [5, 5, 5, 5, 5, 4], [1, 1, 2, 2, 3, 3]])
Q = ref.profile(P, MP)
check("a0 values", [ref.initial_acceleration(w["hist_xy"], w["mask"]) for w in P], [0.0, -1.0, 0.4, 0.75, None, 0.25], 1e-9)
check("number of keys", len(Q), 117)
rowm = sorted([1 + 2.5, 1 + 0, 1 + 29 / 6, 1 + 2])
qq = lambda s, f: s[int(f * 3)] + (f * 3 - int(f * 3)) * (s[int(f * 3) + 1] - s[int(f * 3)])       # noqa: E731
check("mean64 all, 2 s: per window .75*4-.25*8 + i = 1+i", Q["mean64_20_all"],
      {"n": 6, "mean_m": 3.5, "median_m": 3.5, "A95": [qq(rowm, .025), qq(rowm, .975)], "undefined": 0})
check("top1 all, 3 s: 4+i", [Q["top1_30_all"]["mean_m"], Q["top1_30_all"]["median_m"]], [6.5, 6.5])
check("CV all, 1 s: five windows, one row (5,5,5,5,5,4) still defined",
      [Q["CV_10_all"]["n"], Q["CV_10_all"]["mean_m"], Q["CV_10_all"]["undefined"]], [5, 2.0, 0])
check("CV: a row with only the cv-None window makes the interval None",
      ref.profile(P, np.array([[5] * 6, [0] * 6]))["CV_10_all"],
      {"n": 5, "mean_m": 2.0, "median_m": 2.0, "A95": None, "undefined": 1})
check("cell sizes (window 4 has no a-tier; 0.5 -> p1, 5.0 -> p2)",
      {k: Q["mean64_10_" + k]["n"] for k in ("p0", "p1", "p2", "p0a1", "p1a0", "p1a1", "p2a0", "p2a1", "p2a2")},
      {"p0": 1, "p1": 2, "p2": 3, "p0a1": 1, "p1a0": 1, "p1a1": 1, "p2a0": 0, "p2a1": 1, "p2a2": 1})
check("n <= 4 gives n only", Q["mean64_10_p2"], {"n": 3})

w = P[0]
signed_first = math.fsum(float(w["probs"][0, q]) * float(w["traj"][0, q, 9, 0] - w["y"][9, 0]) for q in range(64))
abs_first = math.fsum(float(w["probs"][0, q]) * abs(float(w["traj"][0, q, 9, 0] - w["y"][9, 0])) for q in range(64))
mu_err = math.fsum(float(w["probs"][0, q]) * float(w["traj"][0, q, 9, 0]) for q in range(64)) - 10.0
check("order of averaging, signed x error: coordinates first = errors first", [mu_err, signed_first], [1.0, 1.0], 1e-12)
check("order of averaging, |x error|: |mean| = 1 but mean of | | = 5", [abs(mu_err), abs_first], [1.0, 5.0], 1e-12)
short = dict(w, probs=w["probs"] * 0.9)
short_first = math.fsum(float(short["probs"][0, q]) * float(w["traj"][0, q, 9, 0] - 10.0) for q in range(64))
short_mu = math.fsum(float(short["probs"][0, q]) * float(w["traj"][0, q, 9, 0]) for q in range(64)) - 10.0
check("weights summing to 0.9: the two orders differ by (sum-1)*true x = -1", short_mu - short_first, -1.0, 1e-12)

# ================================================================ Part B: random windows, second calculation
say("\nPART B - 12 random windows against a second calculation in numpy")
rng = np.random.default_rng(3232)
B = []
for i in range(12):
    m = 3 + i % 6
    y = np.cumsum(rng.normal([0.8, 0.0], 0.1, size=(30, 2)), axis=0)
    base = y + np.cumsum(rng.normal(0, 0.12, size=(64, 30, 2)), axis=1)
    traj = np.stack([base] + [base + np.cumsum(rng.normal(0, 0.03, size=(64, 30, 2)), axis=1) for _ in range(m)])
    logit = rng.normal(0, 1.5, size=(1 + m, 64))
    probs = np.exp(logit) / np.exp(logit).sum(axis=1, keepdims=True)
    kept = np.stack([rng.choice(12, 6, replace=False) for _ in range(1 + m)])
    if i == 3:                                             # exact ties: the same path under all kept IDs of S0 and row 1
        for r in (0, 1):
            traj[r, kept[r]] = traj[r, kept[r][0]]
    if i % 2 == 0:                                         # Top-1 inside the six for half of the windows
        for r in range(1 + m):
            a, b = int(np.argmax(probs[r])), int(kept[r][2])
            probs[r, [a, b]] = probs[r, [b, a]]
    speed = [0.1, 3.0, 9.0][0 if i < 2 else (1 if i < 6 else 2)]
    hist = np.stack([speed * np.arange(-2, 0.01, 0.1) + rng.normal(0, 0.02, 21), rng.normal(0, 0.02, 21)], axis=1)
    mask = np.ones(21, dtype=bool)
    mask[2] = False                                        # outside frames 10..20: must not matter
    if i == 7:
        mask[12] = False
    B.append({"id": "scene_%x" % (i * 7919 % 97), "L": m, "traj": traj, "probs": probs, "kept": kept, "y": y,
              "cv": None if i == 8 else y + rng.normal(0, 1, (30, 2)), "speed": speed, "hist_xy": hist, "mask": mask})
BD = [() if i == 5 else tuple(int(j) for j in rng.choice([j for j in range(12) if j != i], 20)) for i in range(12)]
RB = ref.projection(B, BD)


def second(method):
    rows = []
    unit = []
    for w in B:
        sel = []
        for r in range(w["traj"].shape[0]):
            if method == "min6":
                six = np.sort(w["kept"][r])
                e = np.sqrt(((w["traj"][r, six] - w["y"]) ** 2).sum(-1)).mean(-1)
                sel.append(int(six[int(np.argmin(e))]))
            else:
                sel.append(int(np.argmax(w["probs"][r])))
        e = w["traj"][0, sel[0]] - w["y"]
        unit.append(e / np.linalg.norm(e, axis=1, keepdims=True))
        rows.append((sel, e))
    acts = []
    for i, w in enumerate(B):
        sel, e = rows[i]
        for r in range(1, w["traj"].shape[0]):
            d = w["traj"][r, sel[r]] - w["traj"][0, sel[0]]
            ne, nd = np.linalg.norm(e, axis=1), np.linalg.norm(d, axis=1)
            acts.append((i, r, sel[0], sel[r], 1000 * (ne - np.linalg.norm(e + d, axis=1)).mean(),
                         -1000 * (unit[i] * d).sum(1).mean(), 1000 * np.minimum(nd ** 2 / (2 * ne), 2 * nd).mean(),
                         [int(np.sign(-(unit[j] * d).sum(1).mean())) for j in BD[i]]))
    return acts


for method in ("min6", "top1"):
    S = second(method)
    flat = [(i, a["row"], w["S0_raw_id"], a["raw_id"], a["D"], a["g"], a["B"])
            for i, w in enumerate(RB["per_action"][method]) for a in w["actions"]]
    check(method + ": number of actions and equal raw IDs", [len(flat), [f[:4] for f in flat] == [s[:4] for s in S]],
          [len(S), True])
    check(method + ": largest difference of D, g, B in mm (tolerance 1e-9)",
          max(abs(f[k] - s[k]) for f, s in zip(flat, S) for k in (4, 5, 6)), 0.0, 1e-9)
    big = [s for s in S if abs(s[4]) > 1]
    los = [s for s in big if s[4] < 0]
    c = RB["cells"]["primary" if method == "min6" else "top1"]
    check(method + ": counts", [c[k] for k in ("loss_hits", "losses", "certified", "actions", "agreement_hits")],
          [sum(s[5] < 0 for s in los), len(los), sum(s[5] < 0 or s[5] > s[6] for s in big), len(big),
           sum(np.sign(s[4]) == np.sign(s[5]) for s in big)])
    tab = RB["donor" if method == "min6" else "donor_top1"]
    exp_gain = [sum(x == v for s in big if s[4] > 0 for x in s[7]) for v in (-1, 0, 1)]
    exp_loss = [sum(x == v for s in big if s[4] < 0 for x in s[7]) for v in (-1, 0, 1)]
    check(method + ": donor counts and TV", [tab["donor"]["gains"], tab["donor"]["losses"], tab["donor"]["TV"]],
          [exp_gain, exp_loss, .5 * sum(abs(a / sum(exp_gain) - b / sum(exp_loss)) for a, b in zip(exp_gain, exp_loss))], 1e-12)
S = second("min6")
names = sorted(range(12), key=lambda i: B[i]["id"].encode())
gen = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122, 35, 7])))
table = []
for r in range(1000):
    times = np.bincount(gen.integers(0, 12, size=12, dtype=np.int64), minlength=12)
    wt = {names[k]: int(times[k]) for k in range(12)}
    big = [s for s in S if abs(s[4]) > 1]
    los = sum(wt[s[0]] for s in big if s[4] < 0)
    tot = sum(wt[s[0]] for s in big)
    row = [sum(wt[s[0]] for s in big if s[4] < 0 and s[5] < 0) / los,
           sum(wt[s[0]] for s in big if s[5] < 0 or s[5] > s[6]) / tot,
           sum(wt[s[0]] for s in big if s[4] * s[5] > 0) / tot]
    for own in (True, False):
        g3, l3 = np.zeros(3), np.zeros(3)
        for s in big:
            if BD[s[0]]:
                for v in ([int(np.sign(s[5]))] if own else s[7]):
                    (g3 if s[4] > 0 else l3)[v + 1] += wt[s[0]]
        row.append(.5 * np.abs(g3 / g3.sum() - l3 / l3.sum()).sum())
    table.append(row)
table = np.array(table)
check("1000 x 5 replicates: largest difference", float(np.abs(table - RB["replicates"]).max()), 0.0, 1e-12)
check("intervals", [RB["intervals"][k] for k in ref.STATS], np.percentile(table, [2.5, 97.5], axis=0).T.tolist(), 1e-12)
check("another site number gives another stream", bool((ref.projection(B, BD, site=6)["replicates"] == RB["replicates"]).all()),
      False)
check("empty pools and windows", [RB["empty_pool_windows"], RB["windows"]], [1, 12])
top_out = [sum(int(np.argmax(w["probs"][r])) not in w["kept"][r] for r in range(1, len(w["probs"]))) for w in B]
sel = {i: [s[3] for s in S if s[0] == i] for i in range(12)}
b0 = {s[0]: s[2] for s in S}
ent = [sum(q not in B[i]["kept"][0] for q in sel[i]) for i in range(12)]
lef = [sum(b0[i] not in six for six in B[i]["kept"][1:]) for i in range(12)]
eit = [sum(q not in B[i]["kept"][0] or b0[i] not in six for q, six in zip(sel[i], B[i]["kept"][1:])) for i in range(12)]
swi = [sum(q != b0[i] for q in sel[i]) for i in range(12)]
check("identity", RB["identity"],
      {**{k: two(sum(v), sum(x > 0 for x in v)) for k, v in (("switched", swi), ("entered", ent), ("left", lef),
                                                             ("either", eit), ("deletion_top1_outside", top_out))},
       "S0_top1_outside_windows": sum(int(np.argmax(w["probs"][0])) not in w["kept"][0] for w in B)})

M = np.random.default_rng(5).integers(0, 12, size=(400, 12))
QB = ref.profile(B, M)
worst, cells, nones, small = 0.0, 0, 0, 0
for lab in ("mean64", "top1", "CV"):
    for f in (10, 20, 30):
        v = np.full(12, np.nan)
        for i, w in enumerate(B):
            if lab == "mean64":
                v[i] = (w["probs"][0] @ w["traj"][0, :, f - 1, 0]) - w["y"][f - 1, 0]
            elif lab == "top1":
                v[i] = w["traj"][0, int(np.argmax(w["probs"][0])), f - 1, 0] - w["y"][f - 1, 0]
            elif w["cv"] is not None:
                v[i] = w["cv"][f - 1, 0] - w["y"][f - 1, 0]
        sp = np.array([np.searchsorted([.5, 5.], w["speed"], side="right") for w in B])
        ac = np.full(12, -1)
        for i, w in enumerate(B):
            if w["mask"][10:].all():
                a = 2 * np.polyfit((np.arange(10, 21) - 20) * .1, w["hist_xy"][10:, 0], 2)[0]
                ac[i] = 0 if a < -.5 else (2 if a > .5 else 1)
        for name in ["all"] + ["p%d" % p for p in range(3)] + ["p%da%d" % (p, a) for p in range(3) for a in range(3)]:
            s = np.ones(12, bool) if name == "all" else sp == int(name[1])
            if len(name) == 4:
                s = s & (ac == int(name[3]))
            s = s & np.isfinite(v)
            got = QB["%s_%d_%s" % (lab, f, name)]
            cells += 1
            if s.sum() <= 4:
                small += 1
                worst = max(worst, 0.0 if got == {"n": int(s.sum())} else 9.0)
                continue
            rows = [v[row][s[row]] for row in M]
            und = sum(1 for x in rows if len(x) == 0)
            want = [v[s].mean(), np.median(v[s]), int(s.sum()), und]
            have = [got["mean_m"], got["median_m"], got["n"], got["undefined"]]
            if und:
                nones += 1
                worst = max(worst, 0.0 if got["A95"] is None else 9.0)
            else:
                want += np.percentile([x.mean() for x in rows], [2.5, 97.5]).tolist()
                have += got["A95"]
            worst = max(worst, max(abs(a - b) for a, b in zip(want, have)))
check("profile: 117 cells, largest difference", [cells, worst], [117, 0.0], 1e-12)
say("     (%d cells with n <= 4, %d cells with an undefined row)" % (small, nones))

say("\nRESULT: %d checks, %d failed %s" % (CHECKS[0], len(FAILS), FAILS))
with open(os.path.join(HERE, "selftest32.txt"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(LINES) + "\n")
sys.exit(1 if FAILS else 0)
