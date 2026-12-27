"""CL1114 H-2 policy adapter. Arrays supplied in memory, no data readers.
The caller has initialized reader_r2.dependencies(). run uses the source training budgets.
smoke explicitly changes step counts on synthetic fixtures and adds separate H examples.
"""
import hashlib
import importlib.util
from pathlib import Path
from types import SimpleNamespace
import numpy as np


_ROOT = Path(__file__).resolve().parents[4]
_LIB = _ROOT / "cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162"


def _source(name):
    spec = importlib.util.spec_from_file_location("cl1114_local_" + name, _LIB / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


core, fx = _source("core"), _source("features_v1")
K = 31


def check(test, why):
    if not test:
        raise ValueError(why)


def avg(v):
    v = np.asarray(v, float)
    check(v.ndim == 1 and np.isfinite(v).all(), "nonfinite cell")
    return float(v.mean()) if len(v) > 4 else None


def report(v):
    return {"n": len(v), "mean_mm": avg(v)}


def action_map(scene):
    l = len(scene["outside"])
    n = len(scene["slots"]) - 1
    check(0 <= n <= K and (not l or n == K), "occupancy")
    expect = ([("S0", -1, -1)] + [("D", i, -1) for i in range(1, n + 1)] +
              [("R", i, j) for i in range(1, n + 1) for j in range(l)] +
              [("O", i, -1) for i in range(1, n + 1)])
    ade = np.asarray(scene["action_ade"], float)
    check(list(map(tuple, scene["actions"])) == expect and ade.shape == (len(expect),)
          and np.isfinite(ade).all(), "physical order")
    return ade, n, l


def features(s, h):
    l = len(s["outside"])
    check(list(h["cand_ids"]) == list(s["outside"]) and list(h["slot_ids"]) == list(s["slots"]),
          "history identity")
    t, m, c, q = [np.asarray(h[k]) for k in
                  ("s0_obj_trajs", "s0_obj_trajs_mask", "cand_obj_trajs", "cand_obj_trajs_mask")]
    for a, b, n in ((t, m, K+1), (c, q, l)):
        check(a.ndim == 3 and a.shape[:2] == b.shape == (n, 21) and a.shape[2] >= 35 and
              b.dtype == bool and b.any(axis=1).all() and np.isfinite(a[b]).all(), "history")
    fx.ego_precheck(m)
    # CL162 supplies the h16/c6 and context. Do not run its candidate_ranks re-sort.
    ho, hi = [np.stack([fx.h_vec(x, valid) for x, valid in zip(a, b)])
              for a, b in ((t[1:], m[1:]), (c, q))]
    co, ci = [np.stack([fx.c_vec(x, valid) for x, valid in zip(a, b)])
              for a, b in ((t[1:], m[1:]), (c, q))]
    ctx = fx.ctx_vec(t, m)
    n = K + l
    o, j = np.repeat(np.arange(1, K+1), l), np.tile(np.arange(l), K)
    rank = np.column_stack([o/K, (K+j+1)/n, (K+j+1-o)/n, np.full(len(o), n/100), np.full(len(o), l/100)])
    a, b = ho[o-1], hi[j]
    d, e = co[o-1], ci[j]
    x = np.column_stack([rank, a, b, b-a, abs(b-a), np.tile(ctx, (len(o), 1)), d, e, e-d, abs(e-d)])
    xd = np.column_stack([np.arange(1, K+1)/K, np.full(K, n/100), np.full(K, l/100),
                          ho, np.tile(ctx, (K, 1)), co])
    check(x.shape == (K*l, 111) and xd.shape == (K, 43)
          and np.isfinite(x).all() and np.isfinite(xd).all(), "feature axes")
    cv = fx.hcv_window(t, m, c, q)
    cv_row = None if cv["s_w"] is None else (cv["o_star"]-1)*l + cv["i_star"]
    # CL152 boundary rule: last slot must be valid. First minimum over valid outsiders.
    valid = np.flatnonzero(q[:, -1])
    boundary = None
    if m[K, -1] and len(valid):
        dist = np.linalg.norm(c[valid, -1, :2].astype(float) - t[0, -1, :2], axis=1)
        boundary = (K-1)*l + int(valid[np.argmin(dist)])
    return x, xd, cv["s_w"], cv_row, boundary


def tables(scenes, history, seed):
    # Each scenario is both a singleton recording and a singleton day, giving equal weights.
    n = len(scenes)
    check(n == len(history) and n > 4 and seed in core.SYSTEMS and core.K == fx.K == K, "source")
    ids = [s["id"] for s in scenes]
    folds = np.array([s["fold"] for s in scenes])
    check(len(set(ids)) == n and np.array_equal(folds, [int(hashlib.sha256(
          ("womd-fold-v1|" + a).encode()).hexdigest(), 16) % 5 for a in ids]), "fold identity")
    mask = np.array([bool(s["outside"]) for s in scenes])
    check(set(folds[mask]) == set(range(5)), "missing eligible fold")
    ii = np.arange(n)
    eligible = np.array(sorted(ii[mask], key=lambda i: ids[i].encode()))
    widx = np.full(n, -1)
    widx[eligible] = np.arange(len(eligible))
    counts = np.array([K*len(scenes[i]["outside"]) for i in eligible])
    d = SimpleNamespace(n=n, day=ii, rec=ii, repl=mask, fold=folds, widx=widx, repl_eval=eligible,
                        win_share=np.ones(n), day_names=ids, day_recs=[[i] for i in ii],
                        rec_members=[[i] for i in ii], n_rows=counts,
                        row_off=counts.cumsum()-counts, n_oi=int(counts.sum()),
                        days_mask=lambda days: np.isin(ii, sorted(days)),
                        fold_days=lambda a: set(ii[folds == a]))
    d.hcv_s = np.full(len(eligible), np.nan)
    d.hcv_row = np.full(len(eligible), -1)
    d.x_oi = np.empty((d.n_oi, 111))
    d.x_o = np.empty((K*len(eligible), 43))
    d.row_o = np.empty(d.n_oi, int)
    rg, dg = np.empty(d.n_oi), np.empty(len(d.x_o))
    boundary, uniform = [], np.zeros(n)
    for w, i in enumerate(eligible):
        ade, _, l = action_map(scenes[i])
        x, xd, score, row, b = features(scenes[i], history[i])
        start = d.row_off[w]
        a, z = slice(start, start+K*l), slice(w*K, (w+1)*K)
        d.x_oi[a], d.x_o[z], d.row_o[a] = x, xd, np.repeat(np.arange(1, K+1), l)
        if row is not None:
            d.hcv_s[w], d.hcv_row[w] = score, start + row
        dg[z], rg[a] = ade[0]-ade[1:K+1], ade[0]-ade[1+K:1+K+K*l]
        uniform[i] = rg[a].mean()
        if b is not None:
            boundary.append(rg[start+b])
    # The engine indexes labels by system and metric. Expose only this seed's Top-1.
    class Bound:
        def __init__(self, data):
            self.data = data

        def __getitem__(self, key):
            check(key[0] == core.SYSTEMS.index(seed) and key[1] == 0, "unbound label")
            return self.data[key[2:]]
    return d, {"D": Bound(rg), "Gdel": Bound(dg)}, uniform, boundary


def first(d, lab, seed, cfg, uniform):
    si = core.SYSTEMS.index(seed)
    out = {"S0": dict(report(np.zeros(d.n)), acted=0, rate=0.0),
           "R_swap": dict(report(uniform), acted=int(d.repl.sum()), rate=avg(d.repl))}
    def add(name, acts):
        cells = core.components(d, lab, si, acts)
        check(not (acts.g & ~d.repl).any(), "ineligible action")
        out[name] = dict(report(cells["U"]), acted=int(acts.g.sum()), rate=avg(acts.g),
                         selected_mean_mm=avg(cells["U"][acts.g]),
                         components_mm={k: avg(v) for k, v in cells.items() if k != "U"})
    add("H_cv_zero", core.apply_threshold(d, "swap", d.hcv_s, d.hcv_row, 0., d.repl_eval))
    for name in ("H_cv", "G_direct", "P_del", "G_rank"):
        fits = []
        x = core.nested(d, lab, si, name, cfg, fits)
        add(name, x["oof"])
        out[name]["fits"] = len(fits)
        out[name]["outer_folds"] = len(x["selections"])
        out[name]["exploratory"] = name == "G_rank"
        if name == "G_direct":
            add("G_direct_forced", x["forced"])
    return out

def second(scenes, result):
    check(len(result.s_choice) == len(scenes), "round-two support")
    for i, s in enumerate(scenes):
        v = s["F0-29"]
        j = int(result.s_choice[i])
        l = len(s["outside"])
        check(-1 <= j < K*l and bool(result.acted["S|F0"][i]) == (j >= 0), "S gate")
        expected = ("R", j//l+1, j % l) if j >= 0 else ()
        check(tuple(v["S_action"] or ()) == expected, "S identity")
        check(v["C_eval"] == result.baseline[i] and v["N6"] == result.totals["N6|F0"][i]
              and v["S"] == result.totals["S|F0"][i], "round-two totals")
        check((j >= 0 or v["S"] == v["C_eval"]) and (l or v["N6"] == v["C_eval"]),
              "round-two abstention")
    return dict(arms={k: report(v) for k, v in result.totals.items()},
                acted={k: int(v.sum()) for k, v in result.acted.items()},
                original_input=True, retest="requires identical-input repeat product")


def paired(scenes, boundary):
    # K7 uses the raw J values of the chosen actions, including when S gained after calibration.
    parts = {"hindsight": [], "S": []}
    orders = []
    for s in scenes:
        v, n, l = action_map(s)
        if n:
            o = v[0]-v[-n:]
            orders.append([o.mean(), abs(o).mean(), o.max()])
        gains = v[0]-v[1+n:1+n+n*l]
        best = None
        if l and gains.max() > 0:
            a = min(np.flatnonzero(gains == gains.max()),
                    key=lambda t: (t//l, str(s["outside"][t % l]).encode()))
            best = [int(a//l+1), int(a % l)]
        check(s["winner"] == best, "hindsight identity")
        for name, pair in (("hindsight", best), ("S", (s["F0-29"]["S_action"] or [])[1:])):
            if not pair:
                parts[name].append([0., 0., 0., 0., 0., 0.])
                continue
            i, j = pair
            check(1 <= i <= n and 0 <= j < l, "K7 identity")
            jd, jo, jr = v[i], v[-n+i-1], v[1+n+(i-1)*l+j]
            parts[name].append([1., v[0]-jr, v[0]-jo, jo-jr, jd-jr, jd-jo])
    controls = {"boundary": report(boundary), "boundary_abs": report(np.abs(boundary))}
    for col, name in enumerate(("order_mean", "order_absolute_mean", "order_max")):
        controls[name] = report([o[col] for o in orders])
    k7 = {}
    names = ("J0-JR", "J0-JO", "JO-JR", "JD-JR", "JD-JO")
    for name, rows in parts.items():
        a = np.array(rows)
        on = a[:, 0].astype(bool)
        k7[name] = dict(n=len(a), selected=int(on.sum()),
                        all_mm={k:avg(a[:, j]) for j,k in enumerate(names,1)},
                        selected_mm={k:avg(a[on, j]) for j,k in enumerate(names,1)})
    return controls, k7


def x_summary(scenes, actions):
    x = np.zeros((len(scenes), 120))
    for i, (s, a) in enumerate(zip(scenes, actions)):
        check(len(a["kind"]) == len(a["Y"]) and a["kind"][0] == 0, "summary axis")
        offsets = a["Y"][a["kind"] == 2] - a["Y"][0]
        check(offsets.shape == (K*len(s["outside"]), 30, 2), "summary coverage")
        if len(offsets):
            x[i] = np.r_[offsets.mean(0).ravel(), offsets.std(0).ravel()]
    return x


def matched_s(d, actions, targets, design, r):
    """Hypothesis example only. Recreate N6's chosen ridge per outer fold under identical
    exclusion sets. S reuses those predictions and tunes only its own lambda and gate."""
    import cl298_core as C
    error = np.stack([a["Y"][0] for a in actions])-np.stack(targets)
    keys = C.Z.all_keys(3)
    elig = {k:d.repl & ~np.isin(d.fold, sorted(k)) for k in keys}
    tables_ = C.AC.correction_tables(d, error, keys, elig, True)
    resid = {k:np.stack([error[i]-tables_[C.Z.resid_key(k, g)][i] for i,g in enumerate(d.fold)])
             for k in keys if len(k)<=2}
    out = r.baseline.copy()
    params = []
    for selected in r.per_fold["N6|F0"]:
        a = selected["outer_fold"]
        alpha = selected["chosen"]["alpha"]
        scores = np.zeros((d.n, len(C.K9.LAM8)))
        realized = np.zeros_like(scores)
        for g in range(5):
            k = C.Z.model_key(a, g)
            m = elig[k]
            idx = np.flatnonzero(d.repl & (d.fold == g))
            q = C.Q.Ridge(design[m], resid[k][m].reshape(-1, 60), alpha)
            rh = q.predict(design[idx]).reshape(-1, 30, 2)
            for i, prior in zip(idx, rh):
                y, sw = actions[i]["Y"], actions[i]["kind"] == 2
                pri = C.K9.prior_stack(prior[None], C.K9.LAM8)
                sc, jj = C.score_menu(y, 0, sw, pri)
                scores[i] = sc
                realized[i] = C.K9.window_realized(y, 0, sw, resid[k][i:i+1])[0, jj]
        keep = d.fold != a
        tr = np.flatnonzero(keep & d.repl)
        opts = []
        for j, lam in enumerate(C.K9.LAM8):
            for row in C.Z.grid_candidates(core, d, scores[tr, j], realized[tr, j], tr, keep):
                opts.append(dict(row, alpha=alpha, lam=lam, j=j))
        best = C.K5.select_joint3(opts, core.SEL_TOL_MM)
        j = best["j"]
        on = (~keep) & d.repl & (scores[:, j] > best["tau"])
        out[on] += realized[on, j]
        params.append(a)
    check(sorted(params) == list(range(5)), "hypothesis folds")
    return out


def hypothetical(d, scenes, actions, targets, speeds, design, fit, r):
    x = np.column_stack([design, x_summary(scenes, actions)])
    rx = fit(scenes, actions, targets, speeds, x, None)
    s, sx = [matched_s(d, actions, targets, view, result) for view,result in ((design,r), (x,rx))]
    n, nx = r.totals["N6|F0"], rx.totals["N6|F0"]
    check(np.array_equal(r.baseline, rx.baseline) and not ((nx-n)[~d.repl]).any(), "matched support")
    queries = int(d.n_oi)
    return {"Next-A": report(nx-n), "Next-B": {"N6": report(n), "S": report(s), "N6_X": report(nx),
             "S_X": report(sx), "interaction": report((sx-nx)-(s-n)),
             "shared": "N6 alpha within view. S retunes lambda and gate.",
             "queries": {"N6":0, "S":queries, "N6_X":queries, "S_X":queries}}}


def _run(scenes, actions, targets, speeds, design, fit, history, seed, geometry_result, short):
    check(len(scenes) == len(actions) == len(targets) == len(speeds) == len(history) and
          np.shape(design) == (len(scenes), 29), "policy inputs")
    d, lab, uniform, b = tables(scenes, history, seed)
    d.v0 = np.asarray(speeds)
    r = geometry_result if geometry_result is not None else fit(scenes, actions, targets, speeds, design, None)
    k1 = second(scenes, r)
    k2, k7 = paired(scenes, b)
    cfg = core.Config(budgets=(1, 2, 3), threads=1) if short else core.Config()
    result = dict(scope="PC synthetic step smoke" if short else "candidate full budgets",
                  seed=int(seed), n=d.n, n_eligible=int(d.repl.sum()), training=cfg.as_dict(),
                  first=first(d, lab, seed, cfg, uniform), K1=k1, K2=k2, K7=k7)
    if short:
        result["hypothetical_only"] = hypothetical(d, scenes, actions, targets, speeds, design, fit, r)
    return result


def run(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
    return _run(scenes, actions, targets, speeds, design, fit, history, seed, geometry_result, False)


def smoke(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
    return _run(scenes, actions, targets, speeds, design, fit, history, seed, geometry_result, True)
