"""MTR nuPlan section 5. CPU only. Use the original blind fit's in-memory
FitData, then a separate label-free apply, then the unchanged r2 join.

In the approved development process, one call per seed:
    fit_sha = freeze_fit(fd, b, bsha, private_fit_path)
Or use the original cl449 Python environment for all three together:
    job = SharedDevelopment(bindings, destinations, material=material,
                            saved_errors=saved_errors, saved_xy=saved_xy)
    if job.pending_windows:
        # The authorized host owns the single dev reader and its access log.
        # With its already approved and opened handle, inside its try/finally:
        for wid in job.pending_windows:
            job.add_target(wid, *tr.get(wid))
        # The host closes tr and checks its count before fitting.
    fit_shas = job.freeze()
No reader is provided for development labels. The fitted donor distribution
belongs in the development private domain. Only the action package goes to r2.

Separate -IB processes, with absolute paths (06, 07, 08 in that order):
  s5.py apply R4_CODE R4_CFG CFG_SHA PACKAGE_DIR PACKAGE_SHA FIT06 SHA06 FIT07 SHA07 FIT08 SHA08 NEW_POLICY
  s5.py rehearsal R2_CODE POLICY POLICY_SHA JOIN_CFG JOIN_SHA NEW_PRIVATE_ROOT
  s5.py main      R2_CODE POLICY POLICY_SHA JOIN_CFG JOIN_SHA NEW_PRIVATE_ROOT
The original release, reader and approval checks still govern main.
"""
import hashlib
import io
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parent
SEEDS = (20261006, 20261007, 20261008)
TAGS = ("pick/201", "correct/201", "pick/101", "correct/101")
# Each block contains only the receivers, not a cap on the donor or action sets.
BLOCK = 16
FIELDS = ("alpha", "lam", "kappa", "grid", "tau", "U", "rate", "acted", "S_size")


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def finite(*items):
    need(all(np.isfinite(x).all() for x in items), "nonfinite required quantity")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, expected):
    data = Path(path).read_bytes()
    need(digest(data) == expected, "input digest mismatch")
    return data


def load_arrays(path, expected, skip=()):
    with np.load(io.BytesIO(checked(path, expected)), allow_pickle=False) as archive:
        return {name: archive[name] for name in archive.files if name not in skip}


def freeze(path, arrays):
    # No overwrite. Write only a complete fit or a complete three-seed policy.
    buf = io.BytesIO()
    np.savez(buf, **arrays)
    data = buf.getbuffer()
    sha = digest(data)
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as f:
        f.write(data)
        f.flush()
        os.fchmod(f.fileno(), 0o400)
        os.fsync(f.fileno())
    return sha


def engine():
    # Load the unchanged 31H2 binding beside this module, outside r2/r4.
    from importlib.util import module_from_spec, spec_from_file_location
    spec = spec_from_file_location("s5_paired_cpu", HERE / "paired_cpu.py")
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Engine()


def nearest(speed, ids, query):
    # IDs are already in increasing UTF-8 order, the secondary sort key.
    need(len(speed) == len(ids) and len(ids) >= 201, "insufficient donor support")
    finite(speed, query)
    return np.argsort(np.abs(query[:, None] - speed[None, :]),
                      kind="stable", axis=1)[:, :201]


def clouds(eng, menus, prior, error_bank, ranks):
    # Only own replacements. Leave the kernel's borrowed-menu segment empty.
    lengths = np.array([len(m) for m in menus], dtype=np.int64)
    need((lengths > 0).all(), "empty active menu")
    cuts = np.repeat(np.cumsum(lengths), 2)
    pack = (np.r_[0, cuts], np.concatenate(menus))
    unique, inv = np.unique(ranks, axis=0, return_inverse=True)
    eps = error_bank[:, unique]
    finite(pack[1], prior, eps)
    # Both arms and both sizes use the same ordered bank in one kernel call.
    # Channels 0/1 = scores, 3 = replacement ordinal, 6:66 = displacement.
    out = eng.score(pack, prior, eps, inv.reshape(-1), both=True)
    finite(out[..., :2], out[..., 3], out[..., 6:])
    j = out[..., 3]
    need(((j >= 0) & (j < lengths[:, None, None]) & (j == np.floor(j))).all(),
         "invalid local ordinal")
    return out


def folds(fd):
    dev = fd.dev
    cities = {}
    for d, day in enumerate(dev.day_names):
        token = digest(("selector-fold-v1|" + day).encode("utf-8"))
        cities.setdefault(dev.day_city[d], []).append((token, d))
    expected = np.empty(len(dev.day_names), dtype=np.int64)
    for days in cities.values():
        for rank, (_, d) in enumerate(sorted(days)):
            expected[d] = rank % 5
    need(np.array_equal(expected[dev.day], fd.fold) and set(fd.fold) == set(range(5)),
         "whole-day fold assignment")
    need(np.array_equal(fd.r_idx, np.flatnonzero(dev.repl)) and fd.keep_all.all(),
         "development denominators")
    ids = [dev.window_id[i] for i in fd.r_idx]
    need(ids == sorted(set(ids), key=lambda x: x.encode("utf-8")), "donor key order")
    need(fd.F0.shape == (len(ids), 36) and
         np.array_equal(fd.F0[:, 20], fd.v0[fd.r_idx]), "development F0 axis")
    # Only replaceable rows enter cl449.Calib and FitData.residuals. A retained
    # replaceable-only array has no observations outside this index.
    finite(fd.F0, fd.v0, fd.E[fd.r_idx])
    return np.asarray(ids), fd.fold[fd.r_idx]


class Training:
    """Reuses cl449's exact calibration, target, standardization and ridge."""
    def __init__(self, fd, fc):
        self.fd, self.fc = fd, fc
        self.ids, self.fr = folds(fd)
        self.speed = fd.v0[fd.r_idx]
        self.residual, self.models = {}, {}

    def residuals(self, omit):
        if omit not in self.residual:
            # R[K,j] uses calibration excluding K union the row's own fold.
            self.residual[omit] = self.fd.residuals(omit)
        return self.residual[omit]

    def train(self, omit):
        return np.flatnonzero(~np.isin(self.fr, sorted(omit)))

    def model(self, omit, alpha):
        key = (omit, alpha)
        if key not in self.models:
            use = self.train(omit)
            need(len(use) > 0, "empty ridge training support")
            self.models[key] = self.fc.ridge(self.fd.F0[use], self.residuals(omit)[use], alpha)
        return self.models[key]

    def distribution(self, omit, params):
        tr = self.train(omit)
        need(len(tr) >= 201, "fewer than 201 training donors")
        r = self.residuals(omit)[tr]
        bank = np.empty((len(params), len(tr), 30, 2))
        for alpha in dict.fromkeys(a for a, _ in params):
            pred = np.empty_like(r)
            for f in np.unique(self.fr[tr]):
                pos = np.flatnonzero(self.fr[tr] == f)
                # The donor's prior never trains on its fold or the validation fold.
                m = self.model(omit | {int(f)}, alpha)
                pred[pos] = m.predict(self.fd.F0[tr[pos]]).reshape(-1, 30, 2)
            for h, (a, lam) in enumerate(params):
                if a == alpha:
                    bank[h] = -r + lam * pred
        finite(bank)
        return tr, bank

    def score_folds(self, eng, params):
        fc, fd = self.fc, self.fd
        # Tables are point mass, 201, odd-rank 101. Axis 1 is pick/correct.
        shape = (3, 2, len(params), len(self.fr))
        scores, gains = np.full(shape, np.nan), np.full(shape, np.nan)
        for k in range(5):
            te = np.flatnonzero(self.fr == k)
            if not len(te):
                continue
            omit = frozenset([k])
            tr, bank = self.distribution(omit, params)
            rev = self.residuals(omit)[te]
            by_alpha = {a: self.model(omit, a).predict(fd.F0[te]).reshape(-1, 30, 2)
                        for a in fc.ALPHAS}
            correction = np.stack([lam * by_alpha[a] for a, lam in params], axis=1)
            finite(correction)
            # kappa=0 uses the native S and CG(F0) arithmetic.
            scores[0, 1][:, te] = fc.K9.W.gate_score(correction).T
            gains[0, 1][:, te] = fc.Q.corr_gain(rev[:, None], correction).T
            for start in range(0, len(te), BLOCK):
                sl = slice(start, start + BLOCK)
                ix, menus = te[sl], []
                for t, pos in enumerate(ix, start):
                    i = int(fd.r_idx[pos])
                    y, kind = fd.YALL[i], fd.KIND[i]
                    sw = kind == fc.C.A_REP
                    need(kind[0] == fc.C.A_S0 and sw.any(), "development action rows")
                    menus.append(y[sw] - y[0])
                    sc, j = fc.K9.pick_dhat(y, 0, sw, correction[t])[0]
                    scores[0, 0, :, pos] = sc
                    gains[0, 0, :, pos] = fc.K9.window_realized(y, 0, sw, rev[t:t+1])[0, j]
                rank = nearest(self.speed[tr], self.ids[tr], self.speed[ix])
                out = clouds(eng, menus, -correction[sl], bank, rank)
                for side in (0, 1):
                    tab = out[:, :, side]
                    scores[side+1][:, :, ix] = tab[:, :, :2].transpose(2, 1, 0)
                    center = tab[:, :, 6:].reshape(len(ix), len(params), 30, 2)
                    gains[side+1, 1][:, ix] = fc.Q.corr_gain(rev[sl, None], -center).T
                    for t, pos in enumerate(ix):
                        d = menus[t][tab[t, :, 3].astype(np.int64)]
                        gains[side+1, 0, :, pos] = fc.Q.corr_gain(rev[start+t], -d)
        finite(scores, gains)
        return scores, gains


def select(fd, fc, params, scores, gains):
    # CL449 pooled_table passes the original r_idx and the all-window mask to
    # grid_candidates, hence zeros on nonreplaceable windows and PC.agg3.
    def grid(table, arm):
        fields = {p: (scores[table, arm, h], gains[table, arm, h])
                  for h, p in enumerate(params)}
        rows = fc.pooled_table(fd, {"S": fields}, "S")
        return [dict(r, kappa=int(table != 0)) for r in rows]

    point = [grid(0, arm) for arm in (0, 1)]
    tables, wins, positions = [], [], []
    for side in (1, 2):
        for arm in (0, 1):
            rows = point[arm] + grid(side, arm)
            need(len(rows) == 960, "incomplete joint grid")
            high = max(r["U"] for r in rows)
            tied = [r for r in rows if high - r["U"] <= fc.SEL_TOL_MM]
            kappa = min(r["kappa"] for r in tied)
            win = fc.K9.select_s([r for r in tied if r["kappa"] == kappa], fc.SEL_TOL_MM)
            positions.append(next(i for i, row in enumerate(rows) if row is win))
            tables.append([[r[f] for f in FIELDS] for r in rows])
            wins.append(win)
    return wins, np.asarray(tables, dtype=np.float64), np.asarray(positions, dtype=np.int64)


def retained_rows(dev, ids, array):
    """Accept exactly the original full or replaceable axis, never a subset of donors."""
    ids = tuple(ids)
    rows = np.arange(dev.n) if len(ids) == dev.n else np.flatnonzero(dev.repl)
    need(ids == tuple(dev.window_id[i] for i in rows)
         and array.shape == (len(rows), 30, 2), "retained row axis")
    finite(array)
    return rows


class SharedDevelopment:
    """Fit all three seeds from existing material or ONE shared dev pass.

    The host supplies mappings keyed by integer seed. bindings[s] is the
    original verified (braw, bsha) from cl449.worker; destinations[s] is a
    new private path. material[s] can be the original FitData or LabelFree.
    Missing label-free material is restored with cl449.inputs.LabelFree.
    saved_errors[s] = (bsha, window_ids, E) for a retained signed Y0-y array.
    saved_xy = (h5_sha, groups_sha, window_ids, validated_xy) only for a
    previously mask-validated first-30 xy array from the same dev source.
    Both saved array forms may use the original full or replaceable order.
    The denominator and the recording/day tables always use the full axis.
    The original host verifies saved material and authorizes any dev read.
    Never open a reader when pending_windows is empty. No held-out input.
    """

    def __init__(self, bindings, destinations, *, material=None, saved_errors=None,
                 saved_xy=None):
        from cl449 import fitcore as fc, inputs
        from cl162 import core as PC

        material = {} if material is None else material
        saved_errors = {} if saved_errors is None else saved_errors
        need(set(bindings) == set(destinations) == set(SEEDS)
             and set(material) <= set(SEEDS) and set(saved_errors) <= set(SEEDS),
             "development seed roster")
        self.paths = {s: Path(destinations[s]) for s in SEEDS}
        need(len({p.resolve() for p in self.paths.values()}) == len(SEEDS)
             and all(p.is_absolute() and p.parent.is_dir() and not os.path.lexists(p)
                     for p in self.paths.values()), "new private fit paths required")
        self.bindings, self.data, self.missing = {}, {}, {}
        self.completed = 0
        self.source = None
        for s in SEEDS:
            raw, sha = bindings[s]
            need(digest(raw) == sha, "development binding digest")
            b = json.loads(raw)
            lab = b["labels"]
            need(b["system"] == s and b["mode"] == lab["kind"] == "real"
                 and b.get("fixture") is None, "shared development targets require real bindings")
            source = (lab["h5_sha256"], lab["groups_sha256"])
            need(all(isinstance(t, str) and len(t) == 64 for t in source)
                 and self.source in (None, source), "different development target sources")
            self.source = source
            self.bindings[s] = (b, sha)
        fc.check_grids(PC)
        self.eng = engine()  # load the production CPU library before any reader is needed
        for s in SEEDS:
            b, sha = self.bindings[s]
            item = material.get(s)
            if item is None:
                from cl162 import features_v1 as FV
                from wfledger import ledger as LG, history as HC
                item = inputs.LabelFree(PC, FV, LG, HC, b, s)
            dev = item.dev
            axis = tuple(dev.window_id)
            need(len(axis) == len(set(axis)) == dev.n, "development window keys")
            if s == SEEDS[0]:
                self.window_ids = axis
                ref = dev
            else:
                need(axis == self.window_ids and ref.day_city == dev.day_city and all(
                    np.array_equal(getattr(ref, k), getattr(dev, k))
                    for k in ("day_names", "rec_names", "day", "rec", "fold", "v0", "repl", "L")
                ), "three-seed development axis differs")
            if isinstance(item, fc.FitData):
                need(s not in saved_errors, "duplicate retained error sources")
                finite(item.E)
                fd = item
            else:
                need(item.cache_header["h5_sha256"] == self.source[0]
                     and int(item.ledger_header["model"]["seed"]) == s
                     and item.ledger_header["model"]["checkpoint_sha256"]
                     == b["inputs"]["checkpoint_sha256"]
                     and item.ledger_header["model"]["run_id"] == b["inputs"]["run_id"],
                     "development cache or ledger identity")
                if s in saved_errors:
                    retained_sha, ids, e = saved_errors[s]
                    retained = np.asarray(e)
                    need(retained_sha == sha and retained.dtype == np.float64, "saved error binding")
                    rows = retained_rows(dev, ids, retained)
                    e = np.full((dev.n, 30, 2), np.nan)
                    e[rows] = retained
                else:
                    y0 = np.asarray(item.Y0)
                    need(y0.shape == (dev.n, 30, 2) and y0.dtype == np.float64, "native array")
                    finite(y0)
                    self.missing[s] = y0
                    e = np.zeros_like(y0)
                fd = fc.FitData(PC, dev, e, item.F0, item.YALL, item.KIND)
            need(fd.E.shape == (dev.n, 30, 2) and fd.E.dtype == np.float64,
                 "signed native errors must be float64")
            _, fr = folds(fd)
            need(all(np.count_nonzero(fr != k) >= 201 for k in range(5)),
                 "insufficient development donors")
            self.data[s] = fd
        if not self.missing:
            self.completed = len(self.window_ids)
        elif saved_xy is not None:
            h5, groups, ids, xy = saved_xy
            xy = np.asarray(xy, dtype=np.float64)
            need((h5, groups) == self.source, "saved development target binding")
            rows = retained_rows(ref, ids, xy)
            for s, y0 in self.missing.items():
                self.data[s].E.fill(np.nan)
                self.data[s].E[rows] = y0[rows] - xy
            self.completed = len(self.window_ids)
            self.missing.clear()

    @property
    def pending_windows(self):
        return self.window_ids[self.completed:]

    def add_target(self, wid, gt, mask):
        # Exactly worker.truth_pass's scoring horizon, type and mask rule.
        # J0 and the P_diff fit are unrelated to these arms and are not run.
        k = self.completed
        need(k < len(self.window_ids) and wid == self.window_ids[k], "unexpected dev key")
        m, g = np.asarray(mask), np.asarray(gt)
        need(m.ndim == 1 and len(m) >= 30 and np.isin(m[:30], [0, 1]).all()
             and m[:30].astype(bool).all(), "scoring mask")
        need(g.ndim == 2 and g.shape[0] >= 30 and g.shape[1] >= 2, "target shape")
        y = g[:30, :2].astype(np.float64)
        finite(y)
        for s, y0 in self.missing.items():
            self.data[s].E[k] = y0[k] - y
        self.completed += 1
        if self.completed == len(self.window_ids):
            self.missing.clear()

    def freeze(self):
        """Only after the host has closed its reader. No target reads here."""
        need(not self.pending_windows and set(self.data) == set(SEEDS), "incomplete development")
        result = {}
        for s in SEEDS:
            fd = self.data.pop(s)
            result[s] = freeze_fit(fd, *self.bindings[s], self.paths[s], _eng=self.eng)
            del fd
        return result


def freeze_fit(fd, binding, binding_sha256, destination, *, _eng=None):
    """Call inside the authorized dev fit after truth_pass, with the existing
    cl449.fitcore.FitData and the original binding and digest. Never opens truth."""
    from cl449 import fitcore as fc

    seed = int(binding["system"])
    need(seed in SEEDS and len(binding_sha256) == 64, "blind fit identity")
    fc.check_grids(fd.PC)
    # Same input references, private calibration memo and fallback counters.
    # Do not alter the existing blind fit's state or its handoff.
    fd = fc.FitData(fd.PC, fd.dev, fd.E, fd.F0, fd.YALL, fd.KIND)
    train = Training(fd, fc)
    params = [(a, lam) for a in fc.ALPHAS for lam in fc.LAM8]
    with (engine() if _eng is None else _eng) as eng:
        scores, gains = train.score_folds(eng, params)
    wins, tables, positions = select(fd, fc, params, scores, gains)
    # Full-development refit. The empirical component is restricted to the
    # private development fit. Never put donor vectors into the join package.
    empty = frozenset()
    cal = fd.cal(empty)
    need(not cal.empty, "empty final calibration")
    model = dict(schema="mtr-s5-fit-1", seed=seed, binding=binding_sha256,
                 checkpoint=binding["inputs"]["checkpoint_sha256"],
                 run_id=binding["inputs"]["run_id"], mode=binding["mode"],
                 dev_ledger=binding["inputs"]["ledger_index_sha256"],
                 tags=np.asarray(TAGS), fields=np.asarray(FIELDS),
                 grid=tables, winner=positions, ids=train.ids, speed=train.speed,
                 deployed=tables[np.arange(len(TAGS)), positions, :5],
                 producer=digest(Path(__file__).read_bytes()))
    for name, count, cuts, source in (
            ("p10", 10, cal.p10["cuts"], cal.med10),
            ("p3", 3, fc.C.SPEED_CUTS, cal.med3)):
        values = np.zeros((count, 30, 2))
        occupied = np.zeros(count, dtype=np.int8)
        for s, median in source.items():
            occupied[s], values[s] = 1, median
        model[f"cmed.{name}_cuts"] = np.asarray(cuts, dtype=np.float64)
        model[f"cmed.{name}_median"] = values
        model[f"cmed.{name}_occupied"] = occupied
    active = []
    for h, win in enumerate(wins):
        a, lam = win["alpha"], win["lam"]
        ridge = train.model(empty, a)
        for name, arr in (("mu", ridge.mu), ("safe_sd", ridge.sd), ("keep", ridge.keep),
                          ("ybar", ridge.ybar), ("beta", ridge.beta)):
            model[f"r{h}.{name}"] = arr
        if win["kappa"] and (a, lam) not in active:
            active.append((a, lam))
    # Fixed storage size independent of which gates won. Only learned
    # empirical errors (not original E or future trajectories) are deployed.
    model["epsilon"] = np.zeros((len(TAGS), len(train.ids), 30, 2))
    if active:
        _, eps = train.distribution(empty, active)
        model["epsilon"][:len(active)] = eps
    model["bank_index"] = np.array([
        active.index((r["alpha"], r["lam"])) if r["kappa"] else -1 for r in wins
    ], dtype=np.int64)
    return freeze(destination, model)


def frozen_winners(model):
    need(str(model["schema"]) == "mtr-s5-fit-1" and
         str(model["producer"]) == digest(Path(__file__).read_bytes()) and
         tuple(model["tags"]) == TAGS and tuple(model["fields"]) == FIELDS,
         "paired fit identity")
    return [dict(zip(FIELDS[:5], row)) for row in model["deployed"]]


def apply_seed(model, a, ledger, eng, core, actions):
    """No labels, no borrowed menu and no new grid. All indexing is formal."""
    wins = frozen_winners(model)
    ids = a["axis"].tolist()
    n = len(ids)
    native, cmed, x = a["S0"], a["C_med"], a["F0"]
    need(ids == [w["window_id"] for w in ledger.windows] and x.shape == (n, 36)
         and native.shape == cmed.shape == (n, 30, 2), "formal window axes")
    finite(native, cmed, x[:, 20])
    calibration, _, _, _ = actions.cmed(model, x[:, 20])
    need(np.array_equal(native - calibration, cmed), "different development calibration")
    replacements = [np.array([r for r, a0 in enumerate(w["actions"]) if a0["kind"] == "R"],
                             dtype=np.int64) for w in ledger.windows]
    receivers = np.flatnonzero([len(rows) > 0 for rows in replacements])
    features = x[receivers]
    finite(features)
    pos_prior = np.stack([w["lam"] * actions.ridge(model, f"r{h}", features)
                          for h, w in enumerate(wins)], axis=1)
    finite(pos_prior)
    bank_ix = model["bank_index"]
    need(len(wins) == 4 and all((b >= 0) == bool(win["kappa"])
                                for b, win in zip(bank_ix, wins)), "paired fit channels")
    active = [h for h in range(4) if bank_ix[h] >= 0]
    used = list(dict.fromkeys(int(bank_ix[h]) for h in active))
    representative = [next(h for h in active if bank_ix[h] == idx) for idx in used]
    if active:
        bank = model["epsilon"][used]
    # Abstention, including L=0, is a complete record with output C-med.
    chosen = np.zeros((4, n), dtype=np.int64)
    acted = np.zeros((4, n), dtype=np.bool_)
    value = np.repeat(cmed[None], 4, axis=0)
    shift = np.repeat((native - cmed)[None], 4, axis=0)
    keys = [[None] * n for _ in TAGS]
    for start in range(0, len(receivers), BLOCK):
        sl = slice(start, start + BLOCK)
        ix = receivers[sl]
        menus, top1 = [], []
        for i in ix:
            meta = ledger.windows[i]
            t, p, top = ledger.read_predictions(meta)
            y, best = core.C.top1_xy(t, p)
            need(meta["actions"][0]["kind"] == "S0" and np.array_equal(best, top)
                 and y[0].tobytes() == native[i].tobytes(), "formal native identity")
            top1.append(y)
            menus.append(y[replacements[i]] - y[0])
        if active:
            rank = nearest(model["speed"], model["ids"], x[ix, 20])
            out = clouds(eng, menus, -pos_prior[sl][:, representative], bank, rank)
        for j, ii in enumerate(ix):
            i = int(ii)
            y, rows = top1[j], replacements[i]
            swaps = np.zeros(len(y), dtype=bool)
            swaps[rows] = True
            for h, win in enumerate(wins):
                side, arm = divmod(h, 2)
                prior = pos_prior[start+j, h]
                if win["kappa"]:
                    item = out[j, used.index(int(bank_ix[h])), side]
                    score = item[arm]
                    if arm == 0:
                        row = int(rows[int(item[3])])
                    else:
                        move = item[6:].reshape(30, 2)
                elif arm == 0:
                    sc, pick = core.pick_dhat(y, 0, swaps, prior[None])[0]
                    score, row = sc[0], int(rows[int(pick[0])])
                else:
                    score, move = core.W.gate_score(prior), -prior
                finite(score)
                if not score > win["tau"]:
                    continue
                acted[h, i] = True
                if arm == 0:
                    chosen[h, i] = row
                    member = ledger.windows[i]["actions"][row]
                    keys[h][i] = [member[k] for k in ("slot", "object_id", "candidate_id")]
                    # Exactly V - (P - C), including operation order in cg_n.metric.
                    value[h, i] = y[row] - shift[h, i]
                else:
                    value[h, i] = cmed[i] + move
                    shift[h, i] = native[i] - value[h, i]
    finite(value, shift)
    return dict(row=chosen, acted=acted, shift=shift, value=value,
                keys=json.dumps(keys, ensure_ascii=False, separators=(",", ":")))


def apply_package(r4, config, cfg_sha, package, package_sha, fits, destination):
    # The original r4 process is already finished. Never import the development
    # worker, join, fitcore or a reader for labels here.
    sys.path.insert(0, str(Path(r4).resolve()))
    import mtr_apply
    cfg = mtr_apply.load_config(config, cfg_sha)
    mtr_apply.check_code(cfg["code_sha256sums"])
    mtr_apply.only_code_on_path()
    import actions
    import cl259_core as core
    from wfledger.ledger import Ledger

    root = Path(package)
    man = json.loads(checked(root / "PACKAGE.json", package_sha))
    seeds = man["bindings"]["seeds"]
    need(man["schema"] == mtr_apply.SCHEMA and man["labels_read"] is False
         and man["bindings"]["config"] == cfg_sha and man["mode"] == cfg["mode"]
         and tuple(mtr_apply.SYSTEMS) == SEEDS and set(fits) == set(SEEDS), "apply identity")
    common = json.loads(checked(root / "common.json", man["files"]["common.json"]))
    ids = [r["window_id"] for r in common["windows"]]
    need(len(ids) == len(set(ids)) == man["windows"] > 0, "package keys")
    frozen = dict(schema="mtr-s5-actions-1", tags=np.asarray(TAGS), ids=np.asarray(ids),
                  package=package_sha, seeds=np.asarray(SEEDS), mode=man["mode"],
                  producer=digest(Path(__file__).read_bytes()))
    with engine() as eng:
        for s in SEEDS:
            key = str(s)
            path, fit_sha = fits[s]
            model = load_arrays(path, fit_sha, skip=("grid", "winner"))
            ref = cfg["systems"][key]["ledger"]
            link = seeds[key]
            need(int(model["seed"]) == s and str(model["binding"]) == link["fit_binding"]
                 and str(model["checkpoint"]) == link["checkpoint"]
                 and (str(model["mode"]) == "real") == (cfg["mode"] == "real")
                 and ref["index_sha256"] == link["ledger"] == man["ledgers"][key],
                 "seed, checkpoint, fit or formal ledger differs")
            ledger = Ledger(ref["index_dir"], ref["index_sha256"])
            identity = ledger.header["model"]
            need(ledger.header["packing"] == "formal" and int(identity["seed"]) == s
                 and identity["checkpoint_sha256"] == link["checkpoint"]
                 and str(identity["run_id"]) == str(model["run_id"]), "formal ledger identity")
            name = f"system_{s}.npz"
            fields = load_arrays(root / name, man["files"][name])
            need(fields["axis"].tolist() == ids, "package permutation")
            record = apply_seed(model, fields, ledger, eng, core, actions)
            frozen.update({f"{s}.{k}": v for k, v in record.items()})
            frozen[f"{s}.fit"] = fit_sha
            frozen[f"{s}.ledger"] = ref["index_sha256"]
    return freeze(destination, frozen)


def load_policy(path, sha, cfg):
    """Return all four choices per key, including an explicit row for every abstention."""
    data = load_arrays(path, sha)
    need(str(data["schema"]) == "mtr-s5-actions-1" and tuple(data["tags"]) == TAGS
         and tuple(data["seeds"]) == SEEDS and str(data["package"]) == cfg["package_manifest_sha256"]
         and str(data["producer"]) == digest(Path(__file__).read_bytes()), "frozen policy binding")
    root = Path(cfg["package"])
    man = json.loads(checked(root / "PACKAGE.json", cfg["package_manifest_sha256"]))
    need(man["mode"] == str(data["mode"]) and man["labels_read"] is False, "apply mode")
    common = json.loads(checked(root / "common.json", man["files"]["common.json"]))
    ids = data["ids"].tolist()
    n = len(ids)
    need(ids == [w["window_id"] for w in common["windows"]] and len(set(ids)) == n,
         "incomplete policy axis")
    policy = {}
    for seed in SEEDS:
        s = str(seed)
        need(str(data[f"{s}.ledger"]) == cfg["formal"][s]["index_sha256"] == man["ledgers"][s],
             "formal ledger changed")
        rows, acted, shift, value = (data[f"{s}.{k}"] for k in ("row", "acted", "shift", "value"))
        keys = json.loads(str(data[f"{s}.keys"]))
        need(rows.shape == acted.shape == (4, n) and len(keys) == 4 and all(len(v) == n for v in keys)
             and shift.shape == value.shape == (4, n, 30, 2), "incomplete policy")
        finite(shift, value)
        for a in (rows, acted, shift, value):
            a.setflags(write=False)
        for i, wid in enumerate(ids):
            choices = {}
            for h, tag in enumerate(TAGS):
                kind = tag.split("/")[0]
                row, on, key = int(rows[h, i]), bool(acted[h, i]), keys[h][i]
                need(row >= 0 and (row > 0) == (kind == "pick" and on)
                     and (key is None) == (row == 0), "choice action")
                choices[tag] = SimpleNamespace(wid=wid, tag=kind, row=row, acted=on,
                    key=None if key is None else tuple(key), shift=shift[h, i], value=value[h, i])
            policy[seed, wid] = choices
    return policy


def join(mode, code, policy_path, policy_sha, config, cfg_sha, private_root):
    """One invocation of the existing entry, no independent label access."""
    cfg = json.loads(checked(config, cfg_sha))
    need((mode, cfg["mode"]) in (("rehearsal", "rehearsal"), ("main", "real")), "join mode")
    sys.path.insert(0, str(Path(code).resolve()))
    import join_mtr
    join_mtr.check_code(cfg["code_sha256sums"])
    need(tuple(join_mtr.SYSTEMS) == SEEDS, "join seed roster")
    if mode == "main":
        # r2 takes the real digest from its release, not the rehearsal config.
        # Bind the policy to exactly that package before invoking the reader.
        need(join_mtr.REAL is not None, "real mode is not released")
        released = join_mtr.REAL["package_manifest_sha256"]
        need(cfg.get("package_manifest_sha256", released) == released,
             "configured package differs from release")
        cfg = dict(cfg, package_manifest_sha256=released)
    policy = load_policy(policy_path, policy_sha, cfg)
    argv = [join_mtr.__file__, config, cfg_sha, private_root]
    if mode == "rehearsal":
        import join_o
        return join_o.rehearsal(argv, policy=policy)
    return join_mtr.main(argv, policy=policy)


def main(args):
    need(sys.flags.isolated and sys.flags.dont_write_bytecode, "use -IB")
    if len(args) == 13 and args[0] == "apply":
        fits = {seed: args[6+2*i:8+2*i] for i, seed in enumerate(SEEDS)}
        sha = apply_package(*args[1:6], fits, args[12])
        print("policy_sha256", sha, flush=True)
        return 0
    if len(args) == 7 and args[0] in ("rehearsal", "main"):
        return join(*args)
    raise ValueError("usage: see s5.py module header")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
