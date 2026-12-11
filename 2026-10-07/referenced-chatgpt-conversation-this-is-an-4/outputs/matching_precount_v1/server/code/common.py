"""matching_precount_v1: shared constants, guarded readers, window loader and the Appendix-B functions.
CPU only. Reads existing directories read-only; writes only under /root/autodl-tmp/matching_precount_v1/.
Never opens gains.npz, features*.npz, evaluation/, h_run_v1, h_precount_v2, sealed or quality data.
native.npz: only pool, ego, matrix, baseline_agents, history_times, dist2, original_indices are loaded
(never labels, present, ego_present, skill_eligible). complete.json: only 'tokens'. SF pools/<sid>.json: only
'agent_tokens'. SF pools/<sid>.npz (only when dist2/original_indices are absent from native.npz): only those two."""
import os, sys
sys.dont_write_bytecode = True
if os.environ.get('CUDA_VISIBLE_DEVICES', None) != '':
    raise SystemExit('CUDA_VISIBLE_DEVICES must be set to the empty string')
import io, json, csv, gzip, hashlib, zipfile, time
from pathlib import Path
import numpy as np

BASE = Path('/root/autodl-tmp')
OUT = BASE / 'matching_precount_v1'
WORK = OUT / 'work'
TAB = OUT / 'tables'
LOGD = OUT / 'logs'
SRC = BASE / 'data_size_learning_curve_v1'
CL2 = BASE / 'column_list_v2'
CMV = BASE / 'composition_meta_v1'
MODELS = ['SF', 'WF']
KEXP = {'SF': 18, 'WF': 19}
CITIES = ['las_vegas', 'sg-one-north', 'us-ma-boston', 'us-pa-pittsburgh-hazelwood']
TYPES = ['vehicle', 'pedestrian', 'bicycle']
TYPE_OF_COL = {5: 'pedestrian', 6: 'vehicle', 7: 'bicycle'}
COMP = ['sqrt_key', 'r', 'cos_beta', 'sin_beta', 'vbar', 'cos_h', 'sin_h', 'cos_dh', 'sin_dh']
PLAN_SHA = 'abb5e9d21ac8cf6f4074452f2c3261a5855dcd5e7729dcbe97fdf25263b4bda4'
CL_JSON_SHA = 'ba7be9a5174cf7864f8b99a7a010746933b53bfca46002d09f9a130182e68eea'
CL_MD_SHA = '8c794e3723d4096cda44aec3908526d0bb55ab4b3682aab1a651d575dd35d0a4'
ALLOWED_MEMBERS = {'pool', 'ego', 'matrix', 'baseline_agents', 'history_times', 'dist2', 'original_indices'}
KNOWN_NOT_LOADED = {'labels', 'present', 'ego_present', 'skill_eligible'}

class Stop(Exception):
    pass

def check(c, m):
    if not c:
        raise Stop('CHECK FAILED: ' + m)

def guard(p):
    s = str(p); low = s.lower()
    tail = s.split('data_size_learning_curve_v1', 1)[-1]
    bad = ('sealed' in low or 'quality' in low or 'h_run_v1' in s or 'h_precount_v2' in s or s.endswith('gains.npz')
           or '/features' in tail or '/evaluation' in tail)
    if bad:
        raise Stop('forbidden path ' + s)

READ = {}

def rd(p, fields):
    guard(p); b = Path(p).read_bytes(); h = hashlib.sha256(b).hexdigest()
    r = READ.setdefault(str(p), dict(sha256=h, fields=[]))
    check(r['sha256'] == h, 'file changed during run ' + str(p))
    for f in fields:
        if f not in r['fields']:
            r['fields'].append(f)
    return b

def only(p, field):
    d = json.loads(rd(p, [field]).decode('utf-8')); v = d[field]; del d
    return v

def only_fields(p, fields):
    d = json.loads(rd(p, fields).decode('utf-8')); v = {f: d[f] for f in fields}; del d
    return v

def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def sha_text(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def dump_read(name):
    WORK.mkdir(exist_ok=True)
    (WORK / f'read_{name}.json').write_text(json.dumps(READ, indent=0), encoding='utf-8')

def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)

def write_json(p, x):
    Path(p).write_text(json.dumps(x, ensure_ascii=False, indent=1, allow_nan=True), encoding='utf-8')

def write_csv(p, rows, fields, gz=False):
    p = Path(p)
    f = gzip.open(p, 'wt', encoding='utf-8', newline='') if gz else p.open('w', encoding='utf-8', newline='')
    with f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='raise'); w.writeheader()
        for r in rows:
            w.writerow(r)

def disk_guard():
    st = os.statvfs(str(BASE)); free = st.f_bavail * st.f_frsize
    check(free >= 1 << 30, f'free space below 1 GB: {free}')
    return free

# ---------------------------------------------------------------- inputs
def load_plan():
    b = rd(SRC / 'plan.json', ['queue', 'K', 'models', 'groups'])
    check(hashlib.sha256(b).hexdigest() == PLAN_SHA, 'plan.json SHA256 differs')
    p = json.loads(b.decode('utf-8'))
    return dict(queue=p['queue'], K=p['K'], models=p['models'], groups=p['groups'])

def npz_members(b):
    """Member names, shapes and dtypes from the .npy headers only (no array data is read)."""
    out = {}
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        for n in z.namelist():
            with z.open(n) as f:
                ver = np.lib.format.read_magic(f)
                shape, fortran, dtype = (np.lib.format.read_array_header_1_0(f) if ver == (1, 0)
                                         else np.lib.format.read_array_header_2_0(f))
            out[n[:-4] if n.endswith('.npy') else n] = dict(shape=list(shape), dtype=str(dtype))
    return out

def load_window(model, q, want_matrix=True):
    sid = q['scene_id']; d = SRC / 'data' / model / sid
    fi = only_fields(SRC / 'feature_index' / model / (sid + '.json'), ['scene_id', 'group', 'N', 'K'])
    check(fi['scene_id'] == sid and fi['group'] == q['group'], 'feature_index identity ' + sid)
    N, K = int(fi['N']), int(fi['K'])
    b = rd(d / 'native.npz', [])
    mem = npz_members(b)
    unknown = set(mem) - ALLOWED_MEMBERS - KNOWN_NOT_LOADED
    check(not unknown, f'unknown native.npz members {sorted(unknown)} in {model} {sid}')
    want = ['pool', 'ego', 'baseline_agents'] + (['matrix'] if want_matrix else [])
    want += [m for m in ['history_times', 'dist2', 'original_indices'] if m in mem]
    rd(d / 'native.npz', want)
    with np.load(io.BytesIO(b), allow_pickle=False) as z:
        A = {m: z[m] for m in want}
    w = dict(model=model, sid=sid, rec=q['group'], N=N, K=K, timestamp_us=int(q['timestamp_us']), members=mem,
             pool=A['pool'], ego=A['ego'], base=A['baseline_agents'], matrix=A.get('matrix'),
             ht=A.get('history_times'), dist2=A.get('dist2'), orig=A.get('original_indices'), dist2_src='native.npz' if 'dist2' in A else None)
    check(w['pool'].shape == (N, 20, 9) and w['pool'].dtype == np.float32, f'pool shape {model} {sid}')
    tokens = only(d / 'complete.json', 'tokens')
    check(isinstance(tokens, list) and len(tokens) == N and len(set(tokens)) == N, 'tokens ' + sid)
    w['tokens'] = [str(t) for t in tokens]
    if model == 'SF':
        at = only(d / 'pools' / (sid + '.json'), 'agent_tokens')
        check([str(t) for t in at] == w['tokens'], 'SF pools agent_tokens != complete tokens ' + sid)
        if w['dist2'] is None:
            pb = rd(d / 'pools' / (sid + '.npz'), ['dist2', 'original_indices'])
            with np.load(io.BytesIO(pb), allow_pickle=False) as z:
                w['dist2'] = z['dist2']; w['orig'] = z['original_indices']
            w['dist2_src'] = 'pools/<sid>.npz'
    return w

def load_all(model, want_matrix=True, verbose=True):
    plan = load_plan(); out = []
    for i, q in enumerate(plan['queue']):
        out.append(load_window(model, q, want_matrix))
        if verbose and (i + 1) % 200 == 0:
            log('loaded', model, i + 1)
    return plan, out

def load_groups():
    """Complete dependency groups from column_list_v2 dependencies.json; group ids recomputed and checked."""
    dep = json.loads(rd(CL2 / 'dependencies.json', ['models.*.components', 'models.*.edges', 'models.*.groups', 'models.*.donors.instances']).decode('utf-8'))
    G = {}
    for m in MODELS:
        M = dep['models'][m]; comps = M['components']; rec2g = {}
        for c in comps:
            gid = sha_text('\n'.join(sorted(c['recordings'])))
            check(gid == c['group_id'], f'group id recomputation differs {m} {c["group_id"]}')
            for r in c['recordings']:
                rec2g[r] = c['group_id']
        G[m] = dict(components=comps, rec2group=rec2g, city={c['group_id']: c['city'] for c in comps},
                    edges=M['edges'], n_groups=M['groups'], donors=M['donors'])
    return G

# ---------------------------------------------------------------- rows
def frame_valid(rows):
    """rows (...,20,9): a frame is missing iff all 9 columns are 1."""
    return ~np.all(rows == 1, axis=-1)

def onehot_legal(rows):
    t = rows[..., 5:8]
    return np.all((t == 0) | (t == 1), axis=-1) & (t.sum(-1) == 1)

def agent_type(rows):
    """type from the first valid frame (one-hot columns 5:8)."""
    v = frame_valid(rows); out = []
    for r, vv in zip(rows, v):
        f = r[np.argmax(vv)]
        out.append(TYPE_OF_COL[5 + int(np.argmax(f[5:8]))])
    return np.array(out, dtype=object)

def legal20(rows):
    return frame_valid(rows).all(-1) & onehot_legal(rows).all(-1)

def native_key(rows):
    """Appendix B.2: min_t (x^2 + y^2) in float32, frames with x == y == 0 set to 1e8 (source formula)."""
    x = rows[..., 0].astype(np.float32); y = rows[..., 1].astype(np.float32)
    d = (x * x + y * y).astype(np.float32)
    d[(x == 0) & (y == 0)] = np.float32(1e8)
    return d.min(-1).astype(np.float32)

# ---------------------------------------------------------------- Appendix B functions
TWO_PI = 2.0 * np.pi

def wrap(a):
    """B.3: map to (-pi, pi]."""
    a = np.asarray(a, dtype=np.float64)
    return np.pi - np.mod(np.pi - a, TWO_PI)

def cd(a, b):
    return np.abs(wrap(np.asarray(a, np.float64) - np.asarray(b, np.float64)))

def features(rows, key):
    """B.4 for rows (n,20,9) float32 and key (n,) float32. Returns dict of float64 arrays."""
    r64 = rows.astype(np.float64)
    sk = np.sqrt(key.astype(np.float64))
    x20, y20 = r64[:, 19, 0], r64[:, 19, 1]
    r = np.sqrt(x20 * x20 + y20 * y20)
    beta = np.arctan2(y20, x20)
    vbar = r64[:, :, 3].mean(1)
    h = r64[:, 19, 2]
    dh = wrap(r64[:, 19, 2] - r64[:, 0, 2])
    return dict(sqrt_key=sk, r=r, beta=beta, vbar=vbar, h=h, dh=dh)

def comps(f):
    """the 9 components (n,9) in COMP order."""
    return np.stack([f['sqrt_key'], f['r'], np.cos(f['beta']), np.sin(f['beta']), f['vbar'],
                     np.cos(f['h']), np.sin(f['h']), np.cos(f['dh']), np.sin(f['dh'])], 1)

def seg_table(matrix):
    """B.7: centreline segments. P0 = (ch -1, ch -2) (previous point), P1 = (ch -3, ch -4) (current point);
    segments shorter than 1e-3 m are dropped; order (line, segment) preserved."""
    m = matrix.astype(np.float64); L = m.shape[0]
    P0 = np.stack([m[:, :, -1], m[:, :, -2]], -1).reshape(-1, 2)
    P1 = np.stack([m[:, :, -3], m[:, :, -4]], -1).reshape(-1, 2)
    line = np.repeat(np.arange(L), m.shape[1]); seg = np.tile(np.arange(m.shape[1]), L)
    v = P1 - P0; l2 = (v * v).sum(1); ok = np.sqrt(l2) >= 1e-3
    return dict(P0=P0[ok], v=v[ok], l2=l2[ok], alpha=np.arctan2(v[ok, 1], v[ok, 0]), line=line[ok], seg=seg[ok],
                n=int(ok.sum()), n_total=int(L * m.shape[1]))

def pt_seg_dist(p, S):
    """p (...,2) float64 -> (..., nseg) distances (B.7)."""
    d = p[..., None, :] - S['P0']
    u = np.clip((d * S['v']).sum(-1) / S['l2'], 0.0, 1.0)
    q = d - u[..., None] * S['v']
    return np.sqrt((q * q).sum(-1))

def nearest(p, S):
    """p (...,2): (distance, index into S) of the nearest segment; ties -> first in (line, segment) order."""
    D = pt_seg_dist(p, S); idx = D.argmin(-1)
    return np.take_along_axis(D, idx[..., None], -1)[..., 0], idx

def undirected_angle_deg(theta, alpha):
    return np.degrees(np.arccos(np.minimum(1.0, np.abs(np.cos(np.asarray(theta, np.float64) - alpha)))))

def lane_stats(xy, th, S, chunk=64):
    """B.8 for xy (M,20,2), th (M,20) (float64). Returns dict of arrays (M,)."""
    M = xy.shape[0]
    out = dict(D_max=np.full(M, np.nan), Phi_max=np.full(M, np.nan), D_med=np.full(M, np.nan),
               n_counted=np.zeros(M, np.int64), line20=np.full(M, -1, np.int64), d20=np.full(M, np.nan))
    if S['n'] == 0 or M == 0:
        return out
    for a in range(0, M, chunk):
        b = min(M, a + chunk)
        dt, idx = nearest(xy[a:b], S)
        phi = undirected_angle_deg(th[a:b], S['alpha'][idx])
        cnt = dt <= 30.0
        n = cnt.sum(1); out['n_counted'][a:b] = n
        has = n > 0
        if has.any():
            out['D_max'][a:b][has] = np.where(cnt, dt, -np.inf).max(1)[has]
            out['Phi_max'][a:b][has] = np.where(cnt, phi, -np.inf).max(1)[has]
            for j in np.flatnonzero(has):
                out['D_med'][a + j] = float(np.median(dt[j][cnt[j]]))
        c20 = cnt[:, 19]
        out['line20'][a:b] = np.where(c20, S['line'][idx[:, 19]], -1)
        out['d20'][a:b] = dt[:, 19]
    return out

def overlap(xy, is_ped, ego_xy, s0_xy, s0_valid, s0_ped):
    """B.10. xy (M,20,2); is_ped (M,); ego_xy (20,2); s0_xy (K,20,2); s0_valid (K,20); s0_ped (K,).
    Returns (fail (M,), min distance (M,))."""
    de = np.sqrt(((xy - ego_xy[None]) ** 2).sum(-1))                      # (M,20) ego treated as vehicle
    fail = (de < 2.0).any(1); mind = de.min(1)
    if s0_xy.shape[0]:
        ds = np.sqrt(((xy[:, None] - s0_xy[None]) ** 2).sum(-1))         # (M,K,20)
        thr = np.where(is_ped[:, None] & s0_ped[None, :], 1.0, 2.0)       # (M,K)
        val = np.broadcast_to(s0_valid[None], ds.shape)
        fail |= ((ds < thr[:, :, None]) & val).any((1, 2))
        mind = np.minimum(mind, np.where(val, ds, np.inf).min((1, 2)))
    return fail, mind

def delta(e, sigma):
    """B.6: e (...,9) differences i - d; sigma (9,) with NaN for unavailable (omitted)."""
    ok = np.isfinite(sigma)
    return np.sqrt(((e[..., ok] / sigma[ok]) ** 2).sum(-1))

def time_diffs(g_i, a_i, g_d, a_d):
    """A.II.3: Delta t_grid = max_t |g_d - g_i|, Delta t_anchor = max_t |a_d - a_i| (float64 of float32 inputs)."""
    gi = np.asarray(g_i, np.float64); gd = np.asarray(g_d, np.float64)
    ai = np.asarray(a_i, np.float64); ad = np.asarray(a_d, np.float64)
    return np.abs(gd - gi).max(-1), np.abs(ad - ai).max(-1)

def window_weights(pair_window, pair_rec):
    """B.11(b): weight per matched candidate = 1/(R * |W_r| * c'_w)."""
    pw = np.asarray(pair_window); pr = np.asarray(pair_rec)
    wins, cw = np.unique(pw, return_counts=True); cmap = dict(zip(wins, cw))
    rec_of_w = {}
    for w_, r_ in zip(pw, pr):
        rec_of_w[w_] = r_
    Wr = {}
    for w_, r_ in rec_of_w.items():
        Wr[r_] = Wr.get(r_, 0) + 1
    R = len(Wr)
    return np.array([1.0 / (R * Wr[r_] * cmap[w_]) for w_, r_ in zip(pw, pr)])

def window_equal_weights(pair_window):
    pw = np.asarray(pair_window); wins, cw = np.unique(pw, return_counts=True); cmap = dict(zip(wins, cw)); Wp = len(wins)
    return np.array([1.0 / (Wp * cmap[w_]) for w_ in pw])

def balance_means(z, ptype, weights, sigma_ok):
    """z (P,9) standardized signed differences; ptype (P,) type strings; sigma_ok: {type: bool (9,)}.
    Weighted mean per component over pairs whose type has an available sigma for that component,
    weights renormalised over the included pairs. Returns (9,) means (NaN when no pair is included)."""
    out = np.full(9, np.nan)
    for k in range(9):
        inc = np.array([sigma_ok[t][k] for t in ptype], dtype=bool) if len(ptype) else np.zeros(0, bool)
        if inc.any():
            w = weights[inc]; out[k] = float((w * z[inc, k]).sum() / w.sum())
    return out

def choose_setting(passing):
    """F.5: passing = {(l, s_label, u): bool}. Smallest l (2,3,4); within it the largest s (2/3, 3/5, 1/2) that has a
    passing u; then the smallest passing u. Returns (l, s_label, u) or None."""
    for l in [2, 3, 4]:
        for s in ['2/3', '3/5', '1/2']:
            for u in [1, 2, 3]:
                if passing.get((l, s, u)):
                    return (l, s, u)
    return None
