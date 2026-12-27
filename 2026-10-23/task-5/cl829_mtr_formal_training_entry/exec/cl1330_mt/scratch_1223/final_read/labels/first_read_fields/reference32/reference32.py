# -*- coding: utf-8 -*-
"""Independent reference for the MTR WOMD projection/sign section and item 12b (evaluation side).

Written from the registered text only.  Short names of the texts used in the comments:
  SUPP02  SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md
  PLAN    MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md (lines 63-68, 293)
  V010    ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
  SPEC    IMPLEMENTATION_SPEC_v1.md
  ADD04   WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md (lines 316-330, 403-409)
  K4/K5   WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md lines 74/75

Plain slow code on purpose: Python loops, math.fsum, math.hypot, fractions.
numpy is used only for the registered random generator and to hold the 1000 x 5 replicate table.

Input `windows`: list of dicts (ledger order) with id, L, traj (1+m,64,30,2), probs (1+m,64), kept (1+m,6),
y (30,2), cv (30,2) or None, speed, hist_xy (21,2), mask (21,).  See the task text.
"""
import math
from fractions import Fraction

import numpy as np

FRAMES = 30
QUERIES = 64
DRAWS = 20
REPLICATES = 1000
EPS = 2.0 ** -52
STATS = ("L", "K", "p", "TV_own", "TV_donor")


# ---------------------------------------------------------------- small tools

def _quantile(sorted_values, num, den):
    """Linear-interpolation quantile num/den of an ascending, non-empty list."""
    n = len(sorted_values)
    pos = Fraction((n - 1) * num, den)
    lo = pos.numerator // pos.denominator
    frac = float(pos - lo)
    if lo + 1 >= n:
        return float(sorted_values[-1])
    a, b = sorted_values[lo], sorted_values[lo + 1]
    return float(a + frac * (b - a))


def _summary(values):
    """n, min, q05, q25, median, mean, q75, q95, max (SPEC:15).  Undefined entries are None."""
    names = ("min", "q05", "q25", "median", "mean", "q75", "q95", "max")
    if not values:
        out = {"n": 0}
        out.update({k: None for k in names})
        return out
    s = sorted(values)
    return {"n": len(s), "min": s[0], "q05": _quantile(s, 5, 100), "q25": _quantile(s, 25, 100),
            "median": _quantile(s, 50, 100), "mean": math.fsum(s) / len(s),
            "q75": _quantile(s, 75, 100), "q95": _quantile(s, 95, 100), "max": s[-1]}


def _sign(x):
    return (x > 0) - (x < 0)


def _check_window(w):
    traj, probs, kept = w["traj"], w["probs"], w["kept"]
    rows = traj.shape[0]
    assert traj.shape == (rows, QUERIES, FRAMES, 2) and traj.dtype == np.float64
    assert probs.shape == (rows, QUERIES) and kept.shape == (rows, 6) and w["y"].shape == (FRAMES, 2)
    for r in range(rows):
        six = [int(q) for q in kept[r]]
        assert len(set(six)) == 6 and min(six) >= 0 and max(six) < QUERIES, "kept must be six distinct raw IDs"


# ---------------------------------------------------------------- choice of the path, per input

def _ade(path, y):
    """Mean over the 30 frames of the Euclidean distance to the truth, metres."""
    return math.fsum(math.hypot(path[t][0] - y[t][0], path[t][1] - y[t][1]) for t in range(FRAMES)) / FRAMES


def _pick_min6(traj_row, kept_row, y):
    """PLAN:65, SUPP02:24 - smallest true ADE among the retained six, exact tie -> lowest raw ID.
    Raw IDs are visited in ascending order and only a strictly smaller ADE replaces the current one."""
    best_id, best_ade = None, None
    for q in sorted(int(v) for v in kept_row):
        ade = _ade(traj_row[q].tolist(), y)
        if best_id is None or ade < best_ade:
            best_id, best_ade = q, ade
    return best_id


def _pick_top1(prob_row):
    """PLAN:66, SUPP02:26 - probability winner over all 64, tie -> lowest raw ID, retained or not."""
    best = 0
    for q in range(1, QUERIES):
        if float(prob_row[q]) > float(prob_row[best]):
            best = q
    return best


# ---------------------------------------------------------------- one action

def _directions(base, y):
    """Unit vectors of the baseline error (prediction - truth) per frame; (0,0) where the error is zero (V010:20-25)."""
    out = []
    for t in range(FRAMES):
        ex, ey = base[t][0] - y[t][0], base[t][1] - y[t][1]
        r = math.hypot(ex, ey)
        out.append((ex / r, ey / r) if r > 0 else (0.0, 0.0))
    return out


def _project(directions, base, act):
    """-1000 * mean_t direction_t . delta_t in mm (V010:23); also used with donor directions (V010:110)."""
    terms = []
    for t in range(FRAMES):
        dx, dy = act[t][0] - base[t][0], act[t][1] - base[t][1]
        terms.append(directions[t][0] * dx)
        terms.append(directions[t][1] * dy)
    return -1000.0 * (math.fsum(terms) / FRAMES)


def _action(base, act, y, directions):
    """D, g, B in mm of one deletion (V010 section 0) with g - B <= D <= g checked (tolerance of SPEC:13)."""
    gain, bound, r_all, u_all = [], [], [], []
    for t in range(FRAMES):
        r = math.hypot(base[t][0] - y[t][0], base[t][1] - y[t][1])      # |e_t|
        a = math.hypot(act[t][0] - y[t][0], act[t][1] - y[t][1])        # |e_t + delta_t|
        u = math.hypot(act[t][0] - base[t][0], act[t][1] - base[t][1])  # |delta_t|
        gain.append(r - a)
        bound.append(min(u * u / (2.0 * r), 2.0 * u) if r > 0 else 2.0 * u)
        r_all.append(r)
        u_all.append(u)
    D = 1000.0 * (math.fsum(gain) / FRAMES)
    B = 1000.0 * (math.fsum(bound) / FRAMES)
    g = _project(directions, base, act)
    scale = 1000.0 * (math.fsum(r_all) / FRAMES) + 1000.0 * (math.fsum(u_all) / FRAMES)
    tol = 128.0 * EPS * max(1.0, scale)
    assert g - B - tol <= D <= g + tol, "bound violated: D=%r g=%r B=%r" % (D, g, B)
    if D > 1.0:
        assert g > 0.0, "gain with g <= 0"
    return D, g, B


def _method(windows, method):
    """Per window: S0's raw ID, S0's error directions, zero-error frames, and one dict per deletion."""
    out = []
    for w in windows:
        y = w["y"].tolist()
        rows = w["traj"].shape[0]
        ids = []
        for r in range(rows):
            if method == "min6":
                ids.append(_pick_min6(w["traj"][r], w["kept"][r], y))
            else:
                ids.append(_pick_top1(w["probs"][r]))
        base = w["traj"][0, ids[0]].tolist()
        dirs = _directions(base, y)
        zero = sum(1 for t in range(FRAMES) if base[t][0] - y[t][0] == 0.0 and base[t][1] - y[t][1] == 0.0)
        actions = []
        for r in range(1, rows):
            act = w["traj"][r, ids[r]].tolist()
            D, g, B = _action(base, act, y, dirs)
            actions.append({"row": r, "raw_id": ids[r], "D": D, "g": g, "B": B, "path": act})
        out.append({"id": w["id"], "S0_raw_id": ids[0], "S0_path": base, "directions": dirs,
                    "zero_frames": zero, "actions": actions})
    return out


# ---------------------------------------------------------------- counting

def _new_counts():
    return {"loss_hits": 0, "losses": 0, "certified": 0, "actions": 0, "agreement_hits": 0}


def _count(c, a):
    D, g, B = a["D"], a["g"], a["B"]
    if abs(D) > 1.0:                                     # K, p (V010:42, 100, 106)
        c["actions"] += 1
        c["certified"] += int(g < 0 or g > B)
        c["agreement_hits"] += int(_sign(D) == _sign(g))
    if D < -1.0:                                         # L (V010:76)
        c["losses"] += 1
        c["loss_hits"] += int(g < 0)


def _ratio(num, den):
    return num / den if den else None


def _cell(per_window_counts):
    c = _new_counts()
    for one in per_window_counts:
        for k in c:
            c[k] += one[k]
    out = {"L": _ratio(c["loss_hits"], c["losses"]), "K": _ratio(c["certified"], c["actions"]),
           "p": _ratio(c["agreement_hits"], c["actions"])}
    out.update(c)
    return out


def _tv(gains, losses):
    """gains, losses: [negative, zero, positive] counts.  Three differences rate(gains)-rate(losses) and TV
    (V010:111); all None when one class is absent (SPEC:19)."""
    ng, nl = sum(gains), sum(losses)
    if ng == 0 or nl == 0:
        return None, None
    d = [Fraction(gains[s], ng) - Fraction(losses[s], nl) for s in range(3)]
    return [float(x) for x in d], float(sum(abs(x) for x in d) / 2)


def _donor_window(rec, index, donors, all_rec):
    """Sign counts of one window: {'own': {'gains': [n,0,p], 'losses': [n,0,p]}, 'donor': ...}; zero for an empty pool."""
    out = {side: {"gains": [0, 0, 0], "losses": [0, 0, 0]} for side in ("own", "donor")}
    pool = [int(j) for j in donors[index]]
    if not pool:
        return out
    for a in rec["actions"]:
        if not abs(a["D"]) > 1.0:
            continue
        cls = "gains" if a["D"] > 1.0 else "losses"
        out["own"][cls][_sign(a["g"]) + 1] += 1
        for j in pool:
            out["donor"][cls][_sign(_project(all_rec[j]["directions"], rec["S0_path"], a["path"])) + 1] += 1
    return out


def _add_signs(list_of_counts, side):
    gains, losses = [0, 0, 0], [0, 0, 0]
    for c in list_of_counts:
        for s in range(3):
            gains[s] += c[side]["gains"][s]
            losses[s] += c[side]["losses"][s]
    return gains, losses


def _donor_cell(per_window):
    out = {}
    for side in ("own", "donor"):
        gains, losses = _add_signs(per_window, side)
        diff, tv = _tv(gains, losses)
        out[side] = {"gains": gains, "losses": losses, "differences": diff, "TV": tv}
    return out


# ---------------------------------------------------------------- 1. projection and sign

def projection(windows, donors, site=7):
    """Projection/sign section for one seed.  Returned dict:

    per_action     {'min6','top1'}: list per window (ledger order) of {id, S0_raw_id, zero_frames,
                   actions: [{row, raw_id, D, g, B}]}
    cells          {'primary','switch','stay','top1'}: L, K, p (None if undefined) and the five integer counts
    donor          {'own','donor'}: gains [neg,zero,pos], losses [neg,zero,pos], differences [neg,zero,pos], TV
                   (primary = min6; the sign is the sign of g, i.e. of -direction.delta)
    donor_top1     the same table for the Top-1 method (SUPP02:27)
    windows, empty_pool_windows, contributing_windows, g_zero, zero_error_time_pairs
    band           {actions, D: summary of D, over |D|>1 with 0<=g<=B}
    B_summary      summary of B over |D|>1
    identity       {switched, entered, left, either, deletion_top1_outside: {actions, windows}; S0_top1_outside_windows}
    replicates     float64 array 1000 x 5 (order L, K, p, TV_own, TV_donor), NaN = undefined
    replicates_undefined, intervals: per statistic; interval [2.5 %, 97.5 %] or None
    """
    n = len(windows)
    assert len(donors) == n and n > 0
    ids = [w["id"] for w in windows]
    assert len(set(ids)) == n, "window ids must be unique"
    for w in windows:
        _check_window(w)
    for pool in donors:
        assert len(pool) in (0, DRAWS) and all(0 <= int(j) < n for j in pool)

    rec = {m: _method(windows, m) for m in ("min6", "top1")}

    # --- counts per window
    counts = {k: [_new_counts() for _ in range(n)] for k in ("primary", "switch", "stay", "top1")}
    for i in range(n):
        for a in rec["min6"][i]["actions"]:
            _count(counts["primary"][i], a)
            split = "switch" if a["raw_id"] != rec["min6"][i]["S0_raw_id"] else "stay"   # raw ID (PLAN:65)
            _count(counts[split][i], a)
        for a in rec["top1"][i]["actions"]:
            _count(counts["top1"][i], a)
    signs = {m: [_donor_window(rec[m][i], i, donors, rec[m]) for i in range(n)] for m in ("min6", "top1")}

    # --- diagnostics on the support |D| > 1 mm of the primary population (SPEC:15)
    contributing, g_zero, zero_pairs, band_D, all_B = 0, 0, 0, [], []
    for i in range(n):
        qualified = [a for a in rec["min6"][i]["actions"] if abs(a["D"]) > 1.0]
        if qualified:
            contributing += 1
            zero_pairs += rec["min6"][i]["zero_frames"]
        for a in qualified:
            g_zero += int(a["g"] == 0.0)
            all_B.append(a["B"])
            if 0.0 <= a["g"] <= a["B"]:
                band_D.append(a["D"])

    # --- raw-ID book-keeping over ALL deletions (SUPP02:23, 25)
    names = ("switched", "entered", "left", "either", "deletion_top1_outside")
    identity = {k: {"actions": 0, "windows": 0} for k in names}
    s0_outside = 0
    for i in range(n):
        kept = [[int(q) for q in row] for row in windows[i]["kept"]]
        s0 = rec["min6"][i]["S0_raw_id"]
        s0_outside += int(rec["top1"][i]["S0_raw_id"] not in kept[0])
        here = {k: 0 for k in names}
        for a, t in zip(rec["min6"][i]["actions"], rec["top1"][i]["actions"]):
            six = kept[a["row"]]
            entered = a["raw_id"] not in kept[0]
            left = s0 not in six
            here["switched"] += int(a["raw_id"] != s0)
            here["entered"] += int(entered)
            here["left"] += int(left)
            here["either"] += int(entered or left)
            here["deletion_top1_outside"] += int(t["raw_id"] not in six)
        for k in names:
            identity[k]["actions"] += here[k]
            identity[k]["windows"] += int(here[k] > 0)
    identity["S0_top1_outside_windows"] = s0_outside

    # --- window bootstrap (SPEC:25-27; K5): windows ascending by the UTF-8 bytes of the id
    order = sorted(range(n), key=lambda i: ids[i].encode("utf-8"))
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122, 35, int(site)])))
    replicates = np.full((REPLICATES, 5), np.nan, dtype=np.float64)
    for r in range(REPLICATES):
        picks = [order[int(k)] for k in rng.integers(0, n, size=n, dtype=np.int64)]
        c = _cell([counts["primary"][i] for i in picks])
        chosen = [signs["min6"][i] for i in picks]
        values = [c["L"], c["K"], c["p"], _tv(*_add_signs(chosen, "own"))[1], _tv(*_add_signs(chosen, "donor"))[1]]
        for k, v in enumerate(values):
            if v is not None:
                replicates[r, k] = v

    cells = {k: _cell(counts[k]) for k in counts}
    donor = _donor_cell(signs["min6"])
    point = [cells["primary"]["L"], cells["primary"]["K"], cells["primary"]["p"],
             donor["own"]["TV"], donor["donor"]["TV"]]
    intervals, undefined = {}, {}
    for k, name in enumerate(STATS):
        column = [float(v) for v in replicates[:, k]]
        undefined[name] = sum(1 for v in column if math.isnan(v))
        if undefined[name] == 0 and point[k] is not None:
            s = sorted(column)
            intervals[name] = [_quantile(s, 25, 1000), _quantile(s, 975, 1000)]
        else:
            intervals[name] = None

    per_action = {}
    for m in rec:
        per_action[m] = [{"id": x["id"], "S0_raw_id": x["S0_raw_id"], "zero_frames": x["zero_frames"],
                          "actions": [{k: a[k] for k in ("row", "raw_id", "D", "g", "B")} for a in x["actions"]]}
                         for x in rec[m]]
    return {"site": int(site), "per_action": per_action, "cells": cells, "donor": donor,
            "donor_top1": _donor_cell(signs["top1"]), "windows": n,
            "empty_pool_windows": sum(1 for pool in donors if len(pool) == 0),
            "contributing_windows": contributing, "g_zero": g_zero, "zero_error_time_pairs": zero_pairs,
            "band": {"actions": len(band_D), "D": _summary(band_D)}, "B_summary": _summary(all_B),
            "identity": identity, "replicates": replicates, "replicates_undefined": undefined,
            "intervals": intervals}


# ---------------------------------------------------------------- 2. item 12b, evaluation side

def initial_acceleration(hist_xy, mask):
    """Twice the quadratic coefficient of the least-squares quadratic in time (seconds, 0 at frame 20) through x of
    frames 10..20, solved exactly in rational arithmetic.  None if any of those frames is not observed."""
    frames = list(range(10, 21))
    if not all(bool(mask[k]) for k in frames):
        return None
    ts = [Fraction(k - 20, 10) for k in frames]
    xs = [Fraction(float(hist_xy[k][0])) for k in frames]
    # normal equations for c0 + c1 t + c2 t^2
    A = [[sum(t ** (i + j) for t in ts) for j in range(3)] + [sum(x * t ** i for t, x in zip(ts, xs))]
         for i in range(3)]
    for col in range(3):                                 # Gauss-Jordan; the matrix is positive definite
        piv = A[col][col]
        A[col] = [v / piv for v in A[col]]
        for row in range(3):
            if row != col:
                f = A[row][col]
                A[row] = [a - f * b for a, b in zip(A[row], A[col])]
    return float(2 * A[2][3])


def _speed_tier(speed):
    speed = float(speed)
    assert math.isfinite(speed) and speed >= 0
    return "p0" if speed < 0.5 else ("p1" if speed < 5.0 else "p2")


def _accel_tier(a0):
    if a0 is None:
        return None
    return "a0" if a0 < -0.5 else ("a2" if a0 > 0.5 else "a1")


def profile(windows, M):
    """Item 12b, evaluation side, S0 only.  Signed longitudinal error = predicted x - true x, metres, at frames
    10, 20, 30 (1, 2, 3 s) for 'mean64', 'top1', 'CV'.  Rows of M hold positions in `windows` as passed.
    Returns {'<label>_<frame>_<cell>': {'n'} or {'n','mean_m','median_m','A95','undefined'}} (117 keys)."""
    n = len(windows)
    rows = [[int(j) for j in row] for row in M]
    assert rows and all(len(row) == n and min(row) >= 0 and max(row) < n for row in rows)

    cells_of = []                                        # the cells every window belongs to
    for w in windows:
        p = _speed_tier(w["speed"])
        a = _accel_tier(initial_acceleration(w["hist_xy"], w["mask"]))
        cells_of.append(["all", p] + ([p + a] if a is not None else []))
    cell_names = ["all", "p0", "p1", "p2"] + ["p%da%d" % (i, j) for i in range(3) for j in range(3)]

    out = {}
    for frame in (10, 20, 30):
        t = frame - 1
        errors = {"mean64": [], "top1": [], "CV": []}
        for w in windows:
            true_x = float(w["y"][t][0])
            # coordinates first, all 64 stored softmax weights, no renormalisation (PLAN:293)
            mu = math.fsum(float(w["probs"][0][q]) * float(w["traj"][0][q][t][0]) for q in range(QUERIES))
            errors["mean64"].append(mu - true_x)
            errors["top1"].append(float(w["traj"][0][_pick_top1(w["probs"][0])][t][0]) - true_x)
            errors["CV"].append(None if w["cv"] is None else float(w["cv"][t][0]) - true_x)
        for label, values in errors.items():
            for cell in cell_names:
                member = [cell in cells_of[i] and values[i] is not None and math.isfinite(values[i])
                          for i in range(n)]
                have = sorted(values[i] for i in range(n) if member[i])
                res = {"n": len(have)}
                if len(have) > 4:                        # ADD04:409
                    res["mean_m"] = math.fsum(have) / len(have)
                    half = len(have) // 2
                    res["median_m"] = have[half] if len(have) % 2 else (have[half - 1] + have[half]) / 2
                    means, undefined = [], 0
                    for row in rows:
                        picked = [values[j] for j in row if member[j]]
                        if picked:
                            means.append(math.fsum(picked) / len(picked))
                        else:
                            undefined += 1
                    means.sort()
                    res["A95"] = None if undefined else [_quantile(means, 25, 1000), _quantile(means, 975, 1000)]
                    res["undefined"] = undefined
                out["%s_%d_%s" % (label, frame, cell)] = res
    return out
