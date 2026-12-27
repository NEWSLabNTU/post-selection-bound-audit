"""Registration v0.10, sections 0–3. Inputs are supplied in memory by the site."""
import cl474_core as ref

np = ref.np
METHODS = ("top1", "min6", "fixed6")
GROUPS = ("replace", "delete", "legal_delete")
BOOT_REPS = 1000
METRICS = ("L", "K", "p", "TV_own", "TV_donor")


def ratio(n, d):
    return int(n) / int(d) if d else None


def tier(n, d):
    if not d:
        return None
    if 5 * n >= 4 * d:
        return "L>=0.80"
    return "0.50<=L<0.80" if 2 * n >= d else "L<0.50"


def equal_seed_tier(pairs):
    if not pairs or any(not d for n, d in pairs):
        return None
    num, den = 0, 1
    for n, d in pairs:
        num, den = num * int(d) + int(n) * den, den * int(d)
    return tier(num, den * len(pairs))


def remainder(error, delta):
    """Action-wise B in mm. Branch before division, including at zero error."""
    r = np.linalg.norm(error, axis=-1)
    step = np.linalg.norm(delta, axis=-1)
    # Evaluate the quadratic only where it wins the minimum (step <= 4*r).
    take = (r > 0) & (step <= 4.0*r)
    factor = np.divide(step, r, out=np.zeros_like(step), where=take)
    return 1000.0 * np.mean(np.where(take, (0.5 * factor) * step, 2.0 * step), axis=-1)


def distribution(values):
    if not len(values):
        return dict(n=0, **dict.fromkeys(("min", "q05", "q25", "median", "mean", "q75", "q95", "max")))
    quantiles = np.quantile(values, [0, .05, .25, .5, .75, .95, 1], method="linear")
    return dict(n=len(values), mean=float(values.mean()),
                **dict(zip(("min","q05","q25","median","q75","q95","max"), map(float, quantiles))))


def cell_counts(d, g, b):
    loss = d < -1
    keep = np.abs(d) > 1
    return np.array([np.sum(loss & (g < 0)), loss.sum(), np.sum(keep & ((g < 0) | (g > b))),
                     keep.sum(), np.sum(keep & (np.sign(g) == np.sign(d)))], dtype=np.int64)


def cell(row):
    h, loss, cert, n, agree = map(int, row[:5])
    return dict(L=ratio(h,loss), K=ratio(cert,n), p=ratio(agree,n), loss_hits=h, losses=loss,
                certified=cert, actions=n, agreement_hits=agree)


def sign_counts(d, g, alt):
    # direction (own, donor), class (gain, loss), projection sign (-, 0, +).
    hist = np.zeros((2,2,3), dtype=np.int64)
    if alt.shape[1]:
        for i, mask in enumerate((d > 1, d < -1)):
            for j, proj in enumerate((g, alt)):
                signs = np.sign(proj[mask]).astype(np.int8).ravel()
                hist[j,i] = np.bincount(signs + 1, minlength=3)
    return hist.ravel()


def donor_table(hist):
    table = {}
    for name, h in zip(("own", "donor"), hist.reshape(2,2,3)):
        n = h.sum(axis=1)
        delta = h[0]/n[0] - h[1]/n[1] if np.all(n) else None
        table[name] = dict(gain_sign_counts=h[0].tolist(), loss_sign_counts=h[1].tolist(),
                           delta=delta.tolist() if delta is not None else [None]*3,
                           TV=float(np.abs(delta).sum()/2) if delta is not None else None)
    return table


class Companion:
    """Keep CL474's full-support fields; donor rates use only supported windows."""
    def __init__(self):
        self.full = ref.Group()
        self.support = {(c,p): ref.SignStats() for c,p in self.full.sign}
        self.empty = False

    def add(self, d, g, m, sw, alt):
        self.full.add(d, g, m, sw, alt)
        if not alt.shape[1]:
            self.empty = True
            return
        for (c,p), stat in self.support.items():
            mask = np.abs(d) > int(c)
            if p != "all":
                mask &= sw if p == "switch" else ~sw
            stat.add(d, g, alt, mask)

    def finish(self):
        out = self.full.finish()
        if self.empty:
            for (c,p), stat in self.support.items():
                valid = stat.finish()
                for weight in ("action", "window"):
                    out["sign"][c][p][weight]["donor"] = valid[weight]["donor"]
        return out


class Seed:
    def __init__(self):
        self.companions = {m:{p:Companion() for p in GROUPS} for m in METHODS}
        self.rows = {}
        self.extra = {s:np.zeros(5,dtype=np.int64) for s in ("switch","stay","top1")}
        self.band_d, self.b_values = [], []
        self.g_zero = self.zero_pairs = self.empty = self.gains = self.contributing = 0
        self.max_violation = 0.0

    def add(self, wid, traj, probs, y, kind, lw, donor_directions):
        if wid in self.rows:
            raise ValueError("duplicate window")
        if not all(np.isfinite(v).all() for v in (traj, probs, y)):
            raise ValueError("non-finite trajectory, probability or target")
        kind = np.asarray(kind)
        s0, = np.flatnonzero(kind == 0)
        motion, fields = ref.window_fields(traj, probs, y, s0)
        masks = {"delete": kind == 1, "replace": kind == 2}
        if lw >= 1:
            masks["legal_delete"] = masks["delete"]
        base = np.asarray(traj[s0,:,:30,:2],dtype=np.float64)
        top = np.argmax(probs[s0])
        best = ref.best_mode(ref.C.ade_mm(base,y)[None], np.array([top]))[0]
        self.empty += int(len(donor_directions["min6"]) == 0)
        for name, (d, delta, switched, direction) in fields.items():
            donors = donor_directions["top1" if name == "top1" else "min6"]
            if donors.shape != (len(donor_directions["min6"]),30,2) or len(donors) not in (0,20) or not np.isfinite(donors).all():
                raise ValueError("expected zero or twenty aligned finite donor directions")
            g = ref.project(delta, direction)
            alt = -1000. * np.einsum("mtk,rtk->mr", delta, donors) / ref.C.SCORE_FRAMES
            for part, mask in masks.items():
                self.companions[name][part].add(d[mask], g[mask], motion[mask], switched[mask], alt[mask])
            if name == "fixed6":
                continue
            mask = masks["delete"]
            e = base[top if name == "top1" else best] - y
            dl, d, g = delta[mask], d[mask], g[mask]
            b = remainder(e, dl)
            if len(d):
                violation = np.maximum(g-b-d, d-g)
                scale = 1000. * (np.linalg.norm(e,axis=-1).mean() + np.linalg.norm(dl,axis=-1).mean(axis=1))
                tol = 128 * np.finfo(np.float64).eps * np.maximum(1., scale)
                self.max_violation = max(self.max_violation, float(violation.max()))
                if not np.isfinite(b).all() or np.any(violation > tol):
                    raise ArithmeticError("remainder bound failure")
            if np.any((d > 1) & (g <= 0)):
                raise ArithmeticError("gain-side 1 mm check failed")
            counts = cell_counts(d,g,b)
            if name == "top1":
                self.extra["top1"] += counts
                continue
            self.rows[wid] = np.r_[counts, sign_counts(d, g, alt[mask])]
            for label, subset in (("switch",switched[mask]), ("stay",~switched[mask])):
                self.extra[label] += cell_counts(d[subset], g[subset], b[subset])
            keep = np.abs(d) > 1
            self.gains += int(np.sum(d > 1))
            self.g_zero += int(np.sum(keep & (g == 0)))
            if keep.any():
                self.contributing += 1
                self.zero_pairs += int(np.sum(np.all(e == 0, axis=1)))
            self.b_values.append(b[keep])
            self.band_d.append(d[keep & (g >= 0) & (g <= b)])

    def finish(self):
        arr = np.array(list(self.rows.values()),dtype=np.int64).reshape(-1,17)
        total = arr.sum(axis=0)
        out = dict(primary=cell(total), variants={k:cell(v) for k,v in self.extra.items()},
                   donor=donor_table(total[5:]), empty_pool_windows=self.empty, windows=len(self.rows),
                   gain_side=dict(hits=self.gains, gains=self.gains), max_bound_violation_mm=self.max_violation,
                   band_D_mm=distribution(np.concatenate(self.band_d) if self.band_d else np.array([])),
                   B_mm=distribution(np.concatenate(self.b_values) if self.b_values else np.array([])),
                   g_zero=self.g_zero, zero_error_window_frames=self.zero_pairs, contributing_windows=self.contributing)
        tables = {m:{p:g.finish() for p,g in groups.items()} for m,groups in self.companions.items()}
        return out, tables


def bootstrap(rows, site_index):
    ids = sorted(rows, key=lambda x:x.encode("utf-8"))
    matrix = np.array([rows[w] for w in ids],dtype=np.int64).reshape(-1,17)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122, 35, site_index])))
    reps = np.full((BOOT_REPS,len(METRICS)),np.nan)
    for i in range(BOOT_REPS):
        if not ids:
            break
        pick = rng.integers(0,len(ids),size=len(ids),dtype=np.int64)
        total = matrix[pick].sum(axis=0)
        vals = cell(total)
        table = donor_table(total[5:])
        reps[i] = [vals["L"],vals["K"],vals["p"],table["own"]["TV"],table["donor"]["TV"]]
    return ids,reps


def intervals(reps):
    out = {}
    for name, col in zip(METRICS,reps.T):
        valid = int(np.isfinite(col).sum())
        out[name] = dict(valid=valid, na=len(col)-valid,
                         interval=np.quantile(col,[.025,.975],method="linear").tolist() if valid == len(col) else None)
    return out


def mean_tree(items):
    if not items or any(v is None for v in items):
        return None
    if isinstance(items[0],dict):
        return {k:mean_tree([v[k] for v in items]) for k in items[0]}
    if isinstance(items[0],list):
        return [mean_tree(list(v)) for v in zip(*items)]
    return sum(items) / len(items)


def site_summary(points, boots):
    """Caller supplies interpretable seeds only, in registered order."""
    if not points:
        return dict(mean=None,tier=None,seed_qualifier=None,intervals=None)
    if len(points) == 1:
        return dict(mean=None,tier=None,seed_qualifier=None,intervals=None)
    pairs = [(x["primary"]["loss_hits"],x["primary"]["losses"]) for x in points]
    line = equal_seed_tier(pairs)
    aligned = all(ids == boots[0][0] for ids,reps in boots)
    ci = intervals(np.mean([reps for ids,reps in boots],axis=0)) if aligned else None
    return dict(mean=mean_tree(points),tier=line,seed_qualifier=any(tier(*v)!=line for v in pairs) if line else None,
                intervals=ci,windows_aligned=aligned)

