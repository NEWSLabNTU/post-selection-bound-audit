"""Original-domain in-memory P12 interface for one Wayformer WOMD cell."""
from hashlib import sha256
import math

import numpy as np

from . import wire29h as w

Bound, Hold = w.Bound, w.Hold
COUNTS = (5867, 9, 5858, 148468, 2996460, 96660)
_H = ("last_x", "last_y", "vavg_x", "vavg_y", "dist_last", "dist_min", "dist_mean",
      "type_vehicle", "type_pedestrian", "type_cyclist", "speed_last2", "path_rate",
      "heading_sin", "heading_cos", "valid_frac", "time_span")
_NAMES = tuple("mean_h%02d_%s" % (i, k) for i, k in enumerate(_H, 1)) + (
    "ego_speed_last2", "ego_path_len", "N_w_div_100", "L_w_div_100", "v0",
    *("s0_prob_%d" % i for i in range(6)), "s0_prob_gap",
    *("s0_top1_%s_%ds" % (a, t) for t in (1, 2, 3) for a in ("x", "y")),
    "s0_endpoint_sd_x", "s0_endpoint_sd_y")
_UNITS = ("m", "m", "m/s", "m/s", "m", "m", "m", "1", "1", "1", "m/s", "m/s",
          "1", "1", "1", "s", "m/s", "m", "1", "1", "m/s") + ("1",)*7 + ("m",)*8
w.need(len(set(_NAMES)) == len(_NAMES) == len(_UNITS) == 36, "COLUMNS")
COLUMNS = tuple(zip(_NAMES, _UNITS))


def fold_of(sid):
    # Original readers39/features.scenario_fold and deep_sec4_01.fold_of.
    digest = sha256(("womd-fold-v1|" + sid).encode("utf-8")).hexdigest()
    return int(digest, 16) % 5


def _motion(traj, mask):
    v = np.flatnonzero(mask)
    w.need(len(v) > 0, "EMPTY_HISTORY")
    p = traj[:, :2].astype(np.float64)
    speed = 0.0
    if len(v) > 1:
        k, l = int(v[-1]), int(v[-2])
        speed = float(np.hypot(*((p[k]-p[l]) / (0.1*(k-l)))))
    path = math.fsum(float(np.hypot(*(p[b]-p[a]))) for a, b in zip(v, v[1:]))
    return p, v, speed, path


def _h(traj, mask):
    p, v, speed, path = _motion(traj, mask)
    start, end = int(v[0]), int(v[-1])
    span = 0.1*(end-start)
    ave = (p[end] - p[start])/span if span else np.zeros(2)
    d = np.hypot(p[v, 0], p[v, 1])
    return np.array([*p[end], *ave, d[-1], d.min(), d.mean(), *traj[end, 6:9],
                     speed, path/span if span else 0., *traj[end, 33:35], len(v)/21., span],
                    dtype=np.float64)


def _context(traj, masks, occupied, outside):
    # readers39/native.py:73-79, not the 20-column all-window side matrix.
    ctx = np.zeros(18)
    if outside:
        w.need(occupied == 31, "CONTEXT_SUPPORT")
        h = np.stack([_h(traj[j], masks[j]) for j in range(1,32)])
        _, _, speed, path = _motion(traj[0], masks[0])
        ctx = np.concatenate((h.mean(axis=0), [speed, path]))
    vx, vy = traj[0,20,35:37].astype(np.float64)
    return np.concatenate((ctx, [(occupied+outside)/100., outside/100., np.hypot(vx, vy)]))


def _select(z, n, context):
    t, p, a = (z[k] for k in w.PRED)
    w.need(t.shape == (n,6,60,5) and p.shape == (n,6) and a.shape == (n,) and
           t.dtype == p.dtype == np.float32 and a.dtype == np.int16, "TRAJECTORY_SHAPE")
    w.need(np.isfinite(t).all() and np.isfinite(p).all(), "TRAJECTORY_FINITE")
    w.need(not (np.any(p < 0) or np.any(p > 1) or
                np.any(np.abs(p.sum(axis=1, dtype=np.float64)-1.) > 1e-6)), "MODE_PROBABILITY")
    w.need(np.array_equal(np.argmax(p, axis=1), a), "FIRST_MAX")
    top = t[np.arange(n), a, :30, :2].astype(np.float64)
    native = p[0].astype(np.float64)
    gap = np.diff(np.sort(native)[-2:])[0]
    sd = t[0,:,29,:2].astype(np.float64).std(axis=0)
    x = np.concatenate((context, native, [gap], top[0,[9,19,29]].ravel(), sd))
    w.need(top.shape == (n,30,2) and x.shape == (36,) and np.isfinite(x).all(), "FEATURES")
    top.setflags(write=False)
    x.setflags(write=False)
    return top, x


def _cell(b, parent, lock, counts):
    io = w.Members(b, parent, lock)
    population = w.roster(b, counts)
    cache, axis, store = w.history_index(io, b, population, counts)
    cfg = w.configuration(io, b)
    compact = []
    for seed in w.SEEDS:
        compact.append(w.index_for(io, seed, cfg[seed], cache, compact[0] if compact else None))
    # A complete index per seed is discarded before the next one is decoded.
    result = [[], [], []]
    for sid, i in zip(axis, store):
        c = cache[i]
        w.need(sid == c["vehicle_day"], "STORE")
        tr, mask = w.history(io, c, compact[0][i][1][0])
        slots, outside = tuple(c["slot_ids"]), tuple(c["candidate_ids"])
        full = w.menu(c)
        actions = tuple((kind, outgoing, incoming) for kind, _, _, outgoing, incoming in full)
        ctx = _context(tr, mask, sum(x is not None for x in slots[1:]), len(outside))
        fold = fold_of(sid)
        for j, seed in enumerate(w.SEEDS):
            top, x = _select(io.arrays(seed, c["window_id"], compact[j][i][0]),
                             len(actions), ctx)
            result[j].append(dict(key=sid, fold=fold, slots=slots, outside=outside,
                                  actions=actions, top_m=top, x=x))
    w.need(len(io.used) == 8 + 4*len(axis), "MEMBER_COUNT")
    return dict(cell="Wayformer", axis=axis, columns=COLUMNS,
                seeds=tuple((s[-2:], tuple(rows)) for s, rows in zip(w.SEEDS, result)))


def assemble(binding, parent):
    """Caller supplies an authenticated Bound plus three restricted parent methods.

    attest_originals(binding): confirms identity, original source, order and exclusions.
    prove_member(role, logical_id, digest): approves a complete label-free member.
    read_once(role, logical_id, digest): consumes that exact member as immutable bytes.
    The caller must block network and arbitrary paths, preserve the first failure and
    keep all returned arrays and keys in the same authorized process.
    """
    try:
        return _cell(binding, parent, w.CODE_LOCK, COUNTS)
    except Hold:
        raise
    except Exception:
        raise Hold("SOURCE_OR_DECODER") from None
