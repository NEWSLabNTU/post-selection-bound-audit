import hashlib
import json
from pathlib import Path
import numpy as np

MODEL = 'skillformer_seed_20261003'
SEED = 20261005
ARMS = ('history', 'cv', 'skill')
PROTOCOL = dict(version=2, implementation_revision='ego_body_velocity_fix_v1_1', model=MODEL, seed=SEED, neighbors=18,
    outer_folds=5, inner_motion_folds=4, motion_epochs=100, selector_epochs=100,
    motion_lr=0.001, selector_lr=0.001, weight_decay=0.0001,
    gain_scale_m=0.02, ranking_weight=0.1, threshold_m=0.0,
    trajectory_weight=2.0, selector_widths=[184, 32, 16, 1],
    motion_widths=[146, 64, 32, 8], future_seconds=3.0,
    forecast_times_s=[0.5, 1., 1.5, 2., 2.5, 3.], bootstrap_draws=2000,
    interpretation='Exploratory grouped cross-validation on already observed Val100; no fresh confirmation',
    fallback='Nonvehicle or unavailable present state: CV; never use future visibility to select/fallback')

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def ego_body_velocity_to_forward_y(velocity):
    """nuPlan ego velocity is body-frame +x forward; our frame is +y forward."""
    velocity = np.asarray(velocity, dtype=np.float64)
    require(velocity.shape == (2,) and np.isfinite(velocity).all(), 'Invalid ego body velocity')
    return np.asarray([-velocity[1], velocity[0]], dtype=np.float32)

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=True).encode()).hexdigest()

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''):
            h.update(b)
    return h.hexdigest()

def write(path, value):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + '.partial')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
    temp.replace(path)

def save_npz(path, **arrays):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.partial')
    with temp.open('wb') as f:
        np.savez_compressed(f, **arrays)
    temp.replace(path)

def load_npz(path):
    with np.load(path, allow_pickle=False) as z:
        return {k: z[k].copy() for k in z.files}

def code_hashes():
    return {p.name: sha(p) for p in sorted(Path(__file__).parent.glob('*.py'))}

def folds(entries, count, salt):
    groups = sorted({x['group'] for x in entries}, key=lambda g: digest([SEED, salt, g]))
    require(len(groups) >= count, 'Too few independent groups')
    assignment = {g: j % count for j, g in enumerate(groups)}
    return {x['scene_id']: assignment[x['group']] for x in entries}

def valid_rows(a):
    t = a[:, 5:8]
    return np.all((t == 0) | (t == 1), axis=1) & (t.sum(axis=1) == 1)

def history_features(pool, ego):
    rows = []
    for agent in pool:
        valid = valid_rows(agent); a = agent[valid]
        require(len(a) >= 2 and np.all(np.diff(a[:, 8]) > 0), 'Invalid candidate history')
        xy = a[:, :2]; d = np.linalg.norm(xy, axis=1)
        v = (xy[-1]-xy[0]) / (a[-1, 8]-a[0, 8])
        rows.append([*xy[-1], *v, d[-1], d.min(), d.mean(), *a[-1, 5:8],
                     a[-1, 3], a[:, 3].mean(), np.sin(a[-1, 2]), np.cos(a[-1, 2]),
                     valid.mean(), a[-1, 8]-a[0, 8]])
    af = np.asarray(rows)
    o, i = action_axes(len(pool))
    rank = np.column_stack([(o+1)/18, (i+1)/len(pool), (i-o)/len(pool),
                           np.full(len(o), len(pool)/100), np.full(len(o), (len(pool)-18)/100)])
    ctx = np.r_[af[:18].mean(0), ego[-1, 3], ego[-1, 4], ego[-1, 6]]
    return np.column_stack([rank, pairs(af), np.tile(ctx, (len(o), 1))])

def action_axes(n):
    o, i = np.meshgrid(np.arange(18), np.arange(18, n), indexing='ij')
    return o.ravel(), i.ravel()

def pairs(features):
    o, i = action_axes(len(features))
    return np.column_stack([features[o], features[i], features[i]-features[o],
                            np.abs(features[i]-features[o])])

def rotate(xy, angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.asarray(xy) @ np.array([[c, s], [-s, c]])

def motion_inputs(pool, present, history_times):
    # present: x,y,heading,vx,vy,available,vehicle (all observable at t0).
    answer = []
    for a, p in zip(pool, present):
        valid = valid_rows(a)
        q = np.zeros((20, 7), dtype=np.float32)
        q[valid, :2] = rotate(a[valid, :2]-p[:2], np.pi/2-p[2])/20
        h = a[valid, 2]-p[2]
        q[valid, 2] = np.sin(h); q[valid, 3] = np.cos(h)
        q[valid, 4] = a[valid, 3]/20
        q[:, 5] = history_times/2; q[:, 6] = valid
        context = np.r_[p[:2]/20, p[3:5]/20, np.sin(p[2]), np.cos(p[2])]
        answer.append(np.r_[q.ravel(), context])
    answer = np.asarray(answer, dtype=np.float32)
    require(answer.shape == (len(pool), 146) and np.isfinite(answer).all(), 'Bad motion features')
    return answer

def shared_features(pool, ego, present):
    # All arms see identical current measurements and availability/type flags.
    q = np.column_stack([present[:, :2], present[:, 3:5], np.sin(present[:, 2]),
                         np.cos(present[:, 2]), present[:, 5:7]])
    x = np.column_stack([history_features(pool, ego), pairs(q)])
    require(x.shape[1] == 120 and np.isfinite(x).all(), 'Bad shared features')
    return x.astype(np.float32)

def cv_predictions(inputs):
    p = inputs['present']; t = np.arange(1, 31, dtype=float)/10
    return p[:, None, :2] + p[:, None, 3:5]*t[None, :, None]

def skill_to_world(local, present):
    return np.stack([rotate(y, p[2]-np.pi/2)+p[:2] for y, p in zip(local, present)])

def future_features(inputs, trajectories, static=False):
    p = inputs['present']; t = np.asarray(PROTOCOL['forecast_times_s'])
    ego = inputs['ego_present']; d0 = np.linalg.norm(p[:, :2]-ego[:2], axis=1)
    if static:
        d = np.tile(d0[:, None], (1, 6)); lateral = p[:, 0]-ego[0]
        when = np.zeros(len(p)); change = np.zeros_like(d)
    else:
        rel = trajectories[:, [4, 9, 14, 19, 24, 29]] - (ego[None, None, :2] +
                        t[None, :, None]*ego[None, None, 3:5])
        d = np.linalg.norm(rel, axis=-1); lateral = rel[:, -1, 0]
        when = t[d.argmin(1)]; change = d0[:, None]-d
    result = np.column_stack([d, change, d.min(1), when, change.max(1), lateral])
    return result.astype(np.float32)

def selection_features(inputs, trajectories, static=False):
    x = np.column_stack([inputs['shared'], pairs(future_features(inputs, trajectories, static))])
    require(x.shape[1] == 184 and np.isfinite(x).all(), 'Bad selector features')
    return x.astype(np.float32)

def action(pred, n):
    pred = np.asarray(pred).reshape(-1)
    require(pred.size == 18*(n-18) and np.isfinite(pred).all(), 'Invalid action scores')
    j = int(pred.argmax())
    if pred[j] <= 0:
        return None, tuple(range(18))
    out, col = divmod(j, n-18)
    subset = tuple(sorted(set(range(18)) - {out} | {18+col}))
    require(len(subset) == len(set(subset)) == 18, 'Budget violation')
    return j, subset

def interval(values, draws):
    x = np.asarray(values, dtype=float)
    require(np.isfinite(x).all(), 'Nonfinite statistic')
    q = np.quantile(x[draws].mean(1), [.025, .975])
    return dict(mean=float(x.mean()), descriptive_ci95=q.tolist(), n=len(x))
