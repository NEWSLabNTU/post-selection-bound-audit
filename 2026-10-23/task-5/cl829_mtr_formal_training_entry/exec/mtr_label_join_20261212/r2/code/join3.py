"""MTR frozen arm measurements, donor draws and supplementary tables."""
from math import fsum, isfinite, isqrt
from fractions import Fraction
from collections import defaultdict
import numpy as np
import join_mtr as j2
from wfledger import scoring, radii
import day_bands as day
import postlabel_analysis_mtr as pa
import stat_inference as stat
NOTE = "补充分析，非登记终点"
SYSTEMS = j2.SYSTEMS
PACKINGS = ("formal", "certificate")
N = 20

def require(ok, what):
    if not ok:
        raise ValueError(what)

def mean(xs):
    return fsum(xs) / len(xs)

def action_key(a):
    return (a["slot"], a["object_id"], a["candidate_id"])

def replacements(meta):
    return tuple(i for i, a in enumerate(meta["actions"]) if a["kind"] == "R")

def strict_radii(pred, y, scalars):
    """Enclose original action losses only. Native mode uses this packing's q0.
    r2 uses 2^-149 alignment. For a finer binary64 label use exact rationals
    with the identical 2^-40 outward distance grid, no label rounding.
    """
    t, p, top = pred
    native = int(top[0])
    fine = all(float(x).as_integer_ratio()[1] <= (1 << radii.FINE) for x in y.flat)
    ans = []
    for i, xy in enumerate(t):
        loss = dict(zip(j2.SCALARS[:3], scalars[:3, i]))
        loss["top1"] = int(top[i])
        if top[i] != native:
            loss["native_winner_ade_mm"] = scalars[3, i]
        if fine:
            item = radii.action_radii(xy, p[i], y, loss, pred.kept[i], native)
        else:
            item = rational_radii(xy, p[i], y, loss, pred.kept[i], native)
        ans.append(item)
    return ans

def rational_radii(xy, prob, y, losses, kept, native):
    grid, frac = radii.GRID, radii.exact
    sums = []
    for query in xy:
        low = high = 0
        for point, ref in zip(query, y):
            sq = sum((frac(a) - frac(b)) ** 2 for a, b in zip(point, ref)) * grid ** 2
            lo = isqrt(sq.numerator // sq.denominator)
            low += lo
            high += lo + (lo * lo != sq)
        sums.append(tuple(k * Fraction(1000, grid * 30) for k in (low, high)))
    intervals = dict(top1_ade_mm=sums[losses["top1"]],
        minade_mm=tuple(min(sums[q][k] for q in kept) for k in (0,1)),
        weighted_ade_mm=tuple(sum(frac(w)*a[k] for w,a in zip(prob,sums)) for k in (0,1)))
    if "native_winner_ade_mm" in losses:
        intervals["native_winner_ade_mm"] = sums[native]
    return {name: radii.radius(losses[name], interval) for name,interval in intervals.items()}

def arm_metrics(pred, a, i, y, name, *, formal=None):
    """Same q, probabilities and NMS order as the selected action in each packing.
    Frozen formal displacement. Certificate uses its own modes, never refits."""
    t, p, top = pred
    P, C = a["S0"][i], a["C_med"][i]
    row = int(a["S_best"][i]) if name == "S" and a["S_acted"][i] else 0
    if name == "S0":
        shift = np.zeros_like(P)
    elif name == "S":
        shift = P - C
    elif name == "n6u":
        shift = P - (C - a["N6_step"][i])
    else:
        # C-aligned native modes plus output-C, in MTR's original operation order.
        output = a[j2.CG_KEYS.get(name,name.replace("-", "_"))][i]
        shift = P - output
    if not np.isfinite(shift).all():
        return None
    moved = t[row, :, :j2.FRAMES, :2].astype(np.float64) - shift
    q = int(top[row])
    # Reuse the frozen output for the formal probability winner: P-(P-X)
    # may differ from X by one ulp. Keep the same translation for all others.
    if formal is None:
        # Preserve the legacy five-argument call. The full join passes the packing.
        formal = row == 0 and np.array_equal(t[0,q], P)
    if name != "S0" and row == 0 and formal:
        if name == "S":
            moved[q] = C
        elif name == "n6u":
            moved[q] = C - a["N6_step"][i]
        else:
            moved[q] = output
    loss, _ = scoring.loss_row(moved, p[row], y, q, pred.kept[row])
    return dict(row=row, **loss, top1_endpoint_3s_mm=j2.endpoint(moved[q], y))

def n6_at(a, i, meta, raw, y, cal_errors):
    swaps = replacements(meta)
    P, start = a["S0"][i], a["N6"][i]
    base = j2.ade(start, y)
    gains = {j: base-j2.ade(raw[j]-(P-start), y) for j in swaps}
    if not a["N6_acted"][i]:
        require(all(float(gains[j]).hex() == float(base-cal_errors[j]).hex() for j in swaps),
                "inactive N6 differs from calibrated menu")
    chosen = gains[int(a["S_best"][i])] if a["S_acted"][i] else 0.
    return dict(gain_mm=gains, best_mm=max([0., *gains.values()]), chosen_mm=chosen)


def donor_draws(windows, speed, valid, ade, seed):
    """29O formal donor stream. Reuse these indices on certificate rows."""
    require(len(speed) == len(valid) == len(ade) == len(windows), "speed alignment")
    order = sorted(range(len(windows)), key=lambda i: windows[i]["window_id"].encode())
    strata = [None if not isfinite(v) or v < 0 else int(v >= .5)+int(v >= 5) for v in speed]
    rows = {}
    for full, i in enumerate(order):
        if not valid[i] or strata[i] is None:
            rows[i] = None
            continue
        pool = [d for d in order if valid[d] and strata[d] == strata[i] and ade[d] > 0
                and windows[d]["vehicle_day"] != windows[i]["vehicle_day"]]
        if not pool:
            rows[i] = None
            continue
        ranked = sorted(pool+[i], key=lambda d: (ade[d], windows[d]["window_id"].encode()))
        k = ranked.index(i)
        near = [ranked[j] for j in sorted(range(len(ranked)), key=lambda j: (abs(j-k), j)) if j != k][:N]
        stream = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261208,7,SYSTEMS.index(seed),full])))
        rows[i] = tuple(map(int,stream.choice(near,size=N,replace=True)))
    return rows

def choose(start, choices, y, forced=False):
    base = j2.ade(start, y)
    best, key = (-np.inf if forced else 0.), None
    for ident, traj in choices:
        gain = base-j2.ade(traj, y)
        if gain > best:
            best, key = gain, ident
    require(isfinite(best), "no forced choice")
    return best, key

def table(windows, values):
    """Full support only. Grouping and two original band calls, separate stream."""
    require(set(values) == set(SYSTEMS), "three seeds required")
    rows = {}
    for s in SYSTEMS:
        require(len(values[s]) == len(windows), "short aggregation")
        if any(x is None for x in values[s]):
            rows[s] = None
            continue
        data, attrs, rec_day = defaultdict(lambda:defaultdict(list)), {}, {}
        for w,x in zip(windows, values[s]):
            require(x is not None and isfinite(x), "incomplete support")
            d = w["city"], w["vehicle_day"]
            attr = w["vehicle"], w["date"]
            require(attrs.setdefault(d,attr) == attr and rec_day.setdefault(w["recording"],d) == d, "day mismatch")
            data[d][w["recording"]].append(x)
        rows[s] = day.validated([day.Day(*d,*attrs[d],mean([mean(xs) for xs in recs.values()]))
                                 for d,recs in data.items()])
    rows["average"] = day.shared_mean([rows[s] for s in SYSTEMS])
    bundles = day.allocate(rows.values(),stat)
    out = {}
    for k,v in rows.items():
        if v is None:
            out[str(k)] = dict(point=None, reason="incomplete support")
            continue
        ans = out[str(k)] = dict(point=mean([r.value for r in v]))
        for name,calc in (("day",lambda:day.call(v,stat,bundles[day.signature(v)])),
                          ("cluster",lambda:pa.two_way(v))):
            try:
                ans[name] = calc()
            except (ArithmeticError,ValueError) as exc:
                ans[name] = dict(usable=False,reasons=[type(exc).__name__])
    return out
