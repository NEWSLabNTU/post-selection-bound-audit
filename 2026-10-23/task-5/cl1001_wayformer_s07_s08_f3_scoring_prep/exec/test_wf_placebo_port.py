"""CL1001 supplement 01, P7 port test: cl240_core.py itself and wf_placebo.py on the same constructed windows; J0, H, Hdel,
H', Hdel', the identity check and the donor-scale deviation must be equal bit for bit (float.hex), pools equal.
Refused (each must make the same check report a difference): a donor from the same vehicle-day admitted; the donor
scaling left out; a pool of 19.
usage: python -B test_wf_placebo_port.py CORE_DIR     (CORE_DIR holds cl240_core.py; its SHA-256 must be 00ddbf73...)
Prints CHECK lines and 'RESULT port PASS|FAIL'. Writes nothing."""
import hashlib
import sys
from pathlib import Path

import numpy as np

CORE_SHA = '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'
core_dir = Path(sys.argv[1])
assert hashlib.sha256((core_dir / 'cl240_core.py').read_bytes()).hexdigest() == CORE_SHA, 'core digest differs'
sys.path.insert(0, str(core_dir))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cl240_core as core  # noqa: E402
import wf_placebo as wf  # noqa: E402

FIELDS = ('J0', 'H', 'Hdel', 'Hp_donor', 'Hdelp_donor', 'id_maxabs_D', 'donor_scale_max_rel_dev')
SEED = 20261007
ok = True


def check(name, good):
    global ok
    ok &= good
    print('CHECK', name, 'PASS' if good else 'FAIL', flush=True)


def hx(v):
    return None if v is None else float(v).hex()


# ---------------------------------------------------------------- constructed windows (Wayformer ledger shape)
rng = np.random.default_rng(1001)
windows = []
n = 160
for w in range(n):
    occ = int(rng.integers(0, 4))
    L = int(rng.integers(0, 5)) if occ else 0
    actions = [dict(kind='S0', slot=-1, candidate=-1)] + [dict(kind='D', slot=o, candidate=-1) for o in range(1, occ + 1)] \
        + [dict(kind='R', slot=o, candidate=i) for o in range(1, occ + 1) for i in range(L)]
    na = len(actions)
    traj = rng.normal(0, 3, size=(na, 6, 60, 4)).cumsum(axis=2).astype(np.float32)
    prob = rng.dirichlet(np.ones(6), size=na).astype(np.float32)
    top1 = np.argmax(prob.astype(np.float64), axis=1)
    if w < 40:
        speed = float(rng.uniform(0, 0.49))        # tier 0, many days
        day = 'day%02d' % (w % 8)
    elif w < 150:
        speed = float(rng.uniform(0.5, 4.99))     # tier 1, > 21 eligible donors, several per day
        day = 'day%02d' % (w % 9)
    else:
        speed = 9.0                               # tier 2: one vehicle-day only -> empty pools
        day = 'lonely'
    y = traj[0, top1[0], :30, :2].astype(np.float64) + rng.normal(0, 1.5, size=(30, 2))
    if w == 7:
        y = traj[0, top1[0], :30, :2].astype(np.float64)   # J0 = 0 (not scalable as a donor)
    windows.append(dict(window_no=w, window_id='%064x' % (w * 7919 + 13), vehicle_day=day, recording_id='rec%d' % (w // 5),
                        speed=speed, actions=actions, traj=traj, prob=prob, top1=top1, y=y))

# ---------------------------------------------------------------- the core itself
Yc, kinds, Ls = [], [], []
for w in windows:
    kind = np.array([{'S0': 0, 'D': 1, 'R': 2}[a['kind']] for a in w['actions']])
    Y, k = core.top1_xy(w['traj'], w['prob'])
    Yc.append(Y)
    kinds.append(kind)
    Ls.append(int(np.sum(kind == 2) // max(1, np.sum(kind == 1))) if np.sum(kind == 2) else 0)
J0c = np.array([float(core.ade_mm(Y[0], w['y'])) for Y, w in zip(Yc, windows)])
Ec = np.stack([Y[0] - w['y'] for Y, w in zip(Yc, windows)])
tiers = [core.speed_tier(w['speed']) for w in windows]
pools_c = core.donor_pools(tiers, [w['vehicle_day'] for w in windows], J0c, [w['window_id'] for w in windows])
core_rows = []
for i, w in enumerate(windows):
    a = w['actions']
    out, _, _, _ = core.analyze_window(kinds[i], np.array([x['slot'] for x in a]), np.array([x['candidate'] for x in a]),
                                       Yc[i], 0, w['y'], Ls[i], SEED, w['window_no'], lambda idx: Ec[idx], J0c, pools_c[i])
    core_rows.append({f: out['Hp_donor'] if f == 'Hp_donor' else out[f] for f in FIELDS})


# ---------------------------------------------------------------- the module
def module_rows(pool_fn=None, quantities=None):
    ws = []
    for w in windows:
        Y, differs = wf.window_top1(w['traj'], w['prob'], w['top1'])
        kind, L = wf.window_kinds(w['actions'])
        ws.append(dict(w, Y=Y, kind=kind, L_w=L, differs=differs))
    J0 = np.array([wf.native(x['Y'], x['y'])[0] for x in ws])
    E = np.stack([wf.native(x['Y'], x['y'])[1] for x in ws])
    pl = (pool_fn or (lambda: wf.pools([x['speed'] for x in ws], [x['vehicle_day'] for x in ws], J0,
                                       [x['window_id'] for x in ws])[0]))()
    q = quantities or wf.window_quantities
    rows = [q(x['Y'], x['kind'], x['L_w'], x['y'], SEED, x['window_no'], pl[i], lambda idx: E[idx]) for i, x in enumerate(ws)]
    return [{f: r[f] for f in FIELDS} for r in rows], pl, J0, ws


def same(a_rows, b_rows):
    return all(hx(a[f]) == hx(b[f]) for a, b in zip(a_rows, b_rows) for f in FIELDS) and len(a_rows) == len(b_rows)


m_rows, m_pools, m_J0, ws = module_rows()
check('stored_top1_equals_argmax_in_constructed_windows', sum(x['differs'] for x in ws) == 0)
check('pools_equal', all(np.array_equal(a, b) for a, b in zip(pools_c, m_pools)))
check('J0_equal_bitwise', [x.hex() for x in J0c] == [float(x).hex() for x in m_J0])
check('window_quantities_equal_bitwise', same(core_rows, m_rows))
sizes = sorted({len(p) for p in pools_c})
print('INFO pool sizes', sizes, 'empty pools', sum(len(p) == 0 for p in pools_c), 'J0=0 windows', int(np.sum(J0c == 0)),
      'windows with deletions counted', sum(1 for L in Ls if L >= 1), flush=True)
check('constructed_cases_cover_empty_pool_full_pool_and_J0_zero', 0 in sizes and 20 in sizes and np.sum(J0c == 0) >= 1)


# ---------------------------------------------------------------- refused variants
def pools_same_day():
    out = [None] * n
    for t in sorted(set(tiers)):
        members = [w for w in range(n) if tiers[w] == t]
        for w in members:
            elig = [c for c in members if c != w and m_J0[c] > 0]          # vehicle-day condition removed
            seq = sorted(elig + [w], key=lambda c: (m_J0[c], windows[c]['window_id'].encode('utf-8')))
            r_w = seq.index(w)
            ranked = sorted(((abs(r - r_w), r, c) for r, c in enumerate(seq) if c != w))
            out[w] = np.array([c for _, _, c in ranked[:20]], dtype=np.int64)
    return out


def unscaled(Y, kind, L_w, y, seed_no, window_no, pool, donor_e):
    saved = core.scaled_donor_fields
    core.scaled_donor_fields = lambda e_donors, J0_target: e_donors          # scaling left out
    try:
        return wf.window_quantities(Y, kind, L_w, y, seed_no, window_no, pool, donor_e)
    finally:
        core.scaled_donor_fields = saved


def pool19():
    return wf.pools([x['speed'] for x in ws], [x['vehicle_day'] for x in ws], m_J0, [x['window_id'] for x in ws],
                    n_nearest=19)[0]


for name, kw in (('same_vehicle_day_donor', dict(pool_fn=pools_same_day)), ('scaling_left_out', dict(quantities=unscaled)),
                 ('pool_of_19', dict(pool_fn=pool19))):
    v_rows = module_rows(**kw)[0]
    refused = not same(core_rows, v_rows)
    print('REFUSAL', name, 'difference found' if refused else 'NOT REFUSED', flush=True)
    check('refused_' + name, refused)
print('RESULT port', 'PASS' if ok else 'FAIL')
