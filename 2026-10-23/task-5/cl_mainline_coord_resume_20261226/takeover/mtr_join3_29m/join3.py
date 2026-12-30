"""MTR nuPlan 7b join revision 3. Local synthetic engineering candidate.
No I/O entry for configurations, predictions, labels, or receipts.
Keep the original six r2 scalar fields and original formal arms separate.
"""
import sys
REAL = None

def run(*args, **kwargs):
    raise PermissionError("no real or file-backed entry in this revision")

if __name__ == "__main__":
    sys.exit(2)

import hashlib
import json
from math import fsum, isfinite, isqrt
from fractions import Fraction
from pathlib import Path
from collections import defaultdict
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
V2 = ROOT / "cl1332_mtr_nuplan_118/exec/heldout_chain/join_r2/code"
PINS = {
    "join_mtr.py": "f95ae347b719480fb94897030a7b4099864e3919fe457c85409745017ddfea75",
    "wfledger/__init__.py": "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782",
    "wfledger/scoring.py": "e0ebe722bf1861dc9e1d5b383eb99248f703571f7384df78f393dabba40b84ac",
    "wfledger/radii.py": "d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc",
    "wfledger/ledger.py": "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567",
    "wfledger/history.py": "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f",
    "wfledger/storage.py": "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65",
    "day_bands.py": "6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4",
    "postlabel_analysis_mtr.py": "b74fd111929755a4e8b1aa2160e3f26a13900d728273002e82a30518bd020c1a",
    "stat_inference.py": "f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df",
}
def digest(raw):
    return hashlib.sha256(raw).hexdigest()

for rel, want in PINS.items():
    if digest((V2 / rel).read_bytes()) != want:
        raise RuntimeError("r2 dependency changed: " + rel)
sys.path.insert(0, str(V2))
try:
    import join_mtr as j2
    from wfledger import scoring, ledger, radii, storage
    import day_bands as day
    import postlabel_analysis_mtr as pa
    import stat_inference as stat
finally:
    sys.path.pop(0)
for rel in PINS:
    name = rel[:-3].replace("/", ".").removesuffix(".__init__")
    if Path(sys.modules[name].__file__).resolve() != (V2 / rel).resolve():
        raise RuntimeError("unexpected module: " + name)

NOTE = "补充分析，非登记终点"
SYSTEMS = j2.SYSTEMS
PACKINGS = ("formal", "certificate")
N = 20

def require(ok, what):
    if not ok:
        raise ValueError(what)

def encoded(x):
    return json.dumps(j2.strict(x), sort_keys=True, allow_nan=False, separators=(",", ":")).encode()

def mean(xs):
    return fsum(xs) / len(xs)

def action_key(a):
    return (a["slot"], a["object_id"], a["candidate_id"])

def replacements(meta):
    return tuple(i for i, a in enumerate(meta["actions"]) if a["kind"] == "R")

class SyntheticLedger:
    """In-memory fixture in r2 row and Prediction format. No path or real reader."""
    def __init__(self, seed, packing, windows, predictions):
        self.seed, self.packing = seed, packing
        self.windows, self.predictions = windows, predictions
        self.calls = [0] * len(windows)

    def check(self, seed, packing, windows):
        require((self.seed, self.packing) == (seed, packing), "ledger identity")
        require(len(self.windows) == len(windows) == len(self.predictions), "ledger length")
        for i, (m, w, pred) in enumerate(zip(self.windows, windows, self.predictions)):
            require(m["window_id"] == w["window_id"] == storage.digest(storage.canonical(m["key"])), "window")
            require(m["vehicle_day"] == w["vehicle_day"], "day")
            require(m["actions"] == ledger.action_rows(m["slot_ids"], m["candidate_ids"]), "action order")
            n = len(m["actions"])
            require(len(m["input_sha256"]) == n and m["batches"] ==
                    [list(x) for x in ledger.batch_slices(n, packing)], "action count or batch")
            require(m["pos"] == i, "row index")
            t, p, top = pred
            ledger.validate_prediction(dict(traj=t, probs=p, top1=top, kept_ids=pred.kept,
                                           kept_traj=pred.synthetic_kept_traj), n)
            for z in (t, p, top, pred.kept, pred.synthetic_kept_traj):
                z.flags.writeable = False

    def read_predictions(self, meta):
        i = meta["pos"]
        require(meta is self.windows[i], "window alias")
        self.calls[i] += 1
        require(self.calls[i] <= 2, "extra ledger pass")
        return self.predictions[i]

class SyntheticLabels:
    def __init__(self, keys, y, valid):
        self.keys, self.y, self.valid, self.opens = keys, y, valid, 0

    def consume(self, keys):
        require(self.opens == 0 and keys == self.keys, "already spent or wrong key order")
        self.opens += 1
        require(self.y.shape == (len(keys), 30, 2) and self.valid.shape == (len(keys), 30), "label shape")
        return self.y.astype(np.float64), self.valid.all(axis=1) & np.isfinite(self.y).all(axis=(1,2))

class MemoryReceipt:
    def __init__(self):
        self.data = {}
    def commit(self, key, raw):
        require(key not in self.data, "duplicate receipt")
        self.data[key] = bytes(raw)
        return digest(self.data[key])

def checked_commit(sink, key, raw):
    h = sink.commit(key, raw)
    require(h == digest(raw) and sink.data.get(key) == raw, "unconfirmed receipt")
    return h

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

def arm_metrics(pred, a, i, y, name):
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
        shift = P - a[name.replace("-", "_")][i]
    if not np.isfinite(shift).all():
        return None
    moved = t[row].astype(np.float64) - shift
    q = int(top[row])
    # Reuse the frozen output for the formal probability winner: P-(P-X)
    # may differ from X by one ulp. Keep the same translation for all others.
    if name != "S0" and row == 0 and np.array_equal(t[0,q], P):
        if name == "S":
            moved[q] = C
        elif name == "n6u":
            moved[q] = C - a["N6_step"][i]
        else:
            moved[q] = a[name.replace("-", "_")][i]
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
    """Candidate WF-v2 matching over the sealed population, not a signed MTR stream."""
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

def reselect(pred, a, i, meta, y, draw, native, labels, ade):
    t, _, top = pred
    P, C = native[i], a["C_med"][i]
    raw = j2.top1(pred)
    R = [(action_key(meta["actions"][j]), raw[j]) for j in replacements(meta)]
    cal = [(key, v-(a["S0"][i]-C)) for key,v in R]
    modes = [(int(q),t[0,q].astype(np.float64)) for q in sorted(pred.kept[0])]
    acted = bool(a["S_acted"][i])
    ans = dict(H=choose(P,R,y)[0], H_nat=choose(P,modes,y)[0], H_C=choose(C,cal,y)[0],
               AM=choose(C,cal,y,True)[0] if acted else 0., outside=int(top[0]) not in pred.kept[0],
               draw=None, winners=None, H_prime=None, H_nat_prime=None, H_C_prime=None,
               AM_prime=None if acted else 0.)
    if draw is None:
        return ans
    require(len(draw) == N and all(d != i and ade[d] > 0 for d in draw), "donor draw")
    gains, keys = [], []
    for d in draw:
        e = native[d] - labels[d]
        yp = P-e*(ade[i]/ade[d])
        yc = C-e*(j2.ade(C,y)/ade[d])
        choices = (choose(P,R,yp), choose(P,modes,yp), choose(C,cal,yc),
                   choose(C,cal,yc,True) if acted else (0.,None))
        gains.append([v for v,k in choices])
        keys.append([k for v,k in choices])
    ans.update(draw=draw,winners=keys)
    for name,values in zip(("H_prime","H_nat_prime","H_C_prime","AM_prime"),zip(*gains)):
        ans[name] = mean(values)
    return ans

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

def synthetic_join(windows, systems, books, labels, speeds, sink):
    """Only the in-memory, bounded stand-in case. No file-backed join in this build."""
    n = len(windows)
    require(type(labels) is SyntheticLabels and 0 < n <= 64 and not j2._JOB, "synthetic only")
    require(set(systems) == set(SYSTEMS) and set(books) == set(PACKINGS), "systems and packings")
    require(len({w["window_id"] for w in windows}) == len({w["label_key"] for w in windows}) == n,
            "key uniqueness")
    for w in windows:
        require(w["recording"].startswith("SYNTH-"), "mock key only")
    require(set(speeds) == {w["window_id"] for w in windows}, "synthetic speed binding")
    for p in PACKINGS:
        require(set(books[p]) == set(SYSTEMS), "packing incomplete")
        for s in SYSTEMS:
            led = books[p][s]
            require(type(led) is SyntheticLedger, "mock ledger only")
            led.check(s,p,windows)
            for i,meta in enumerate(led.windows):
                ref = books["formal"][SYSTEMS[0]].windows[i]
                require(meta["actions"] == ref["actions"] and meta["input_sha256"] == ref["input_sha256"],
                        "same physical actions and input identities")
    try:
        j2._JOB.update(windows=windows, systems=systems, ledgers=books["formal"], certificates=books["certificate"])
        rows = {}
        for s,a in systems.items():
            j2.check_system(a,n,[] if "N6_1se" in a else ["N6-1se"])
            rows[s] = [j2.prelabel_window((s,i)) for i in range(n)]
            for i in range(n):
                j2.certificate_window((s,i))
        y,valid = labels.consume([w["label_key"] for w in windows])
        j2._JOB.update(y=y,valid=valid)
        scored, main = {}, {}
        for p in PACKINGS:
            block = {}
            for s in SYSTEMS:
                parts = scored[p,s] = [j2.losses_window((s,i,p)) for i in range(n)]
                block[s] = [(z.tolist(),arms,ends) for z,arms,ends in parts]
            main[p] = checked_commit(sink,p,encoded(dict(schema=j2.SCALARS,rows=rows,scores=block)))
        seal = checked_commit(sink,"SCORES",encoded(main))
        missing, result = {}, {}
        def item(key, calc):
            try:
                rec = calc()
                checked_commit(sink,key,encoded(rec))
                result[key] = rec
            except (ArithmeticError,ValueError,OSError,MemoryError) as exc:
                missing[key] = type(exc).__name__
        for p in PACKINGS:
            for s in SYSTEMS:
                led, a, parts = books[p][s], systems[s], scored[p,s]
                native = [j2.top1(pred)[0] for pred in led.predictions]
                ade = [x[0][0,0] for x in parts]
                try:
                    draws = donor_draws(windows,[speeds[w["window_id"]] for w in windows],valid,ade,s)
                except (ArithmeticError,ValueError,MemoryError) as exc:
                    missing[f"{p}/{s}/draws"] = type(exc).__name__
                    draws = None
                for i,(meta,pred) in enumerate(zip(led.windows,led.predictions)):
                    key = f"{p}/{s}/{i}/"
                    if not valid[i]:
                        missing[key] = "invalid_label"
                        continue
                    z = parts[i][0]
                    item(key+"bounds",lambda: strict_radii(pred,y[i],z))
                    item(key+"sse_mm2",lambda: fsum(float(x)**2 for x in ((native[i]-y[i])*1000).flat))
                    for arm in (*j2.TRAJECTORY_ARMS,"S"):
                        if arm == "N6-1se" and "N6_1se" not in a:
                            missing[key+arm] = "unavailable"
                            continue
                        def metric():
                            rec = arm_metrics(pred,a,i,y[i],arm)
                            require(rec is not None, "nonfinite arm")
                            return rec
                        item(key+arm,metric)
                    item(key+"n6_start",lambda:n6_at(a,i,meta,j2.top1(pred),y[i],z[4]))
                    if draws is not None:
                        item(key+"donor",lambda:reselect(pred,a,i,meta,y[i],draws[i],native,y,ade))
                    else:
                        missing[key+"donor"] = "draws_failed"
            def summarize(kind):
                values = {}
                for s in SYSTEMS:
                    v = []
                    for i in range(n):
                        k = f"{p}/{s}/{i}/"
                        if kind in ("chosen_mm","best_mm"):
                            v.append(result.get(k+"n6_start",{}).get(kind))
                        else:
                            metric, base, new = kind
                            b = result.get(k+base,{}).get(metric)
                            t = result.get(k+new,{}).get(metric)
                            v.append(None if b is None or t is None else b-t)
                    values[s] = v
                return table(windows,values)
            for kind in ("chosen_mm","best_mm"):
                item(p+"/tables/"+kind,lambda:summarize(kind))
            for metric in ("weighted_ade_mm","minade_mm","top1_endpoint_3s_mm"):
                for base,new in (("C-med","N6"),("N6","S")):
                    item(f"{p}/tables/{metric}/{new}-{base}",lambda:summarize((metric,base,new)))
        return dict(label=NOTE,main=seal,missing=missing,items=result)
    finally:
        j2._JOB.clear()
