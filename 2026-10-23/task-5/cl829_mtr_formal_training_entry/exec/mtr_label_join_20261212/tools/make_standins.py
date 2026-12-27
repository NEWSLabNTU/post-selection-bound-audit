"""Synthetic world for the MTR label join: ledgers, apply packages, labels, release files and one config per case.  Nothing real is read.
usage: python -B make_standins.py CODE_DIR ROOT          (ROOT must not exist; both absolute)
Truth kept for the independent check only: ROOT/oracle/truth.npz.  Prints counts."""
import copy
import hashlib
import json
import shutil
import sys
from pathlib import Path

CODE, ROOT = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(CODE))
import h5py  # noqa: E402
import numpy as np  # noqa: E402
from wfledger.ledger import Ledger, SCHEMA, action_rows, batch_slices  # noqa: E402
from wfledger.storage import canonical, digest, file_sha, json_new, npz_new  # noqa: E402

SYSTEMS = (20261006, 20261007, 20261008)
K, SLOTS, Q, F = 31, 32, 64, 30
PC_TIME = '2026-12-12 15:00:00 +0800'
CITIES = ('boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证')
rng = np.random.Generator(np.random.PCG64(20261212))
ROOT.mkdir(mode=0o700)
for d in ('oracle', 'log', 'configs', 'priv', 'cache', 'cache/w'):
    (ROOT / d).mkdir()


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ---- windows: 40 vehicle-days, one recording each except two days with two recordings; 1-3 windows per recording
windows = []
for d in range(40):
    city, vehicle, date = CITIES[d % 5], 'veh-%02d' % (d // 5 % 6 + 10 * (d % 5)), '2021.06.%02d' % (1 + d // 4)
    for r in range(2 if d in (7, 20) else 1):
        rec = 'rec_%02d_%d' % (d, r)
        for w in range(1 + (d + r) % 3):
            anchor = 1_600_000_000_000_000 + d * 10 ** 9 + r * 10 ** 8 + w * 10 ** 6
            key = dict(recording_id=rec, anchor_us=anchor, center_id='ego')
            full = rng.random() < 0.65
            occupied = SLOTS - 1 if full else int(rng.integers(3, 20))
            slots = ['ego'] + ['o%03d' % i for i in range(occupied)] + [None] * (SLOTS - 1 - occupied)
            cands = ['x%03d' % i for i in range(int(rng.integers(1, 4)))] if full else []
            windows.append(dict(key=key, window_id=digest(canonical(key)), label_key='%s|%d|ego' % (rec, anchor), city=city, recording=rec,
                                vehicle_day='%s_%s' % (date, vehicle), vehicle=vehicle, date=date, slots=slots, cands=cands))
n = len(windows)
actions = [action_rows(w['slots'], w['cands']) for w in windows]
t = (np.arange(1, F + 1) / 10.0)[:, None]
base = np.cumsum(rng.normal([0.9, 0.0], 0.15, size=(n, F, 2)), axis=1)
labels = base + rng.normal(0, 0.3, (n, 1, 2)) * t + rng.normal(0, 0.02, (n, F, 2))


def ledger(name, seed, packing, jitter, flags=None):
    """One ledger in the delivered shard format; the certificate repeats the formal numbers plus a small shift."""
    out = ROOT / name
    (out / 'w').mkdir(parents=True)
    g = np.random.Generator(np.random.PCG64([seed, 5]))
    rows = []
    for e, w in enumerate(windows):
        m = len(actions[e])
        centre = base[e] + g.normal(0, 0.25, (1, 2)) * t
        traj = (centre[None, None] + g.normal(0, 0.5, (1, Q, 1, 2)) * t + g.normal(0, 0.12, (m, Q, 1, 2)) * t).astype(np.float32)
        logit = g.normal(0, 1, (1, Q)) + g.normal(0, 0.25, (m, Q))
        logit[:, g.integers(0, Q)] += 2.0
        traj = traj + np.float32(jitter)
        p = np.exp(logit - logit.max(1, keepdims=True))
        p = (p / p.sum(1, keepdims=True)).astype(np.float32)
        top = np.argmax(p, axis=1).astype(np.int64)
        kept = np.argsort(-p, axis=1, kind='stable')[:, :6].astype(np.int64)
        kind = np.array([{'S0': 0, 'D': 1, 'R': 2}[a['kind']] for a in actions[e]], np.int64)
        rel = 'w/%s.npz' % w['window_id'][:24]
        npz_new(out / rel, dict(traj=traj, probs=p, top1=top, kept_ids=kept, kept_traj=traj[np.arange(m)[:, None], kept], a_type=kind,
                                o_slot=np.array([a['slot'] for a in actions[e]], np.int64), i_index=np.array([a['candidate'] for a in actions[e]], np.int64)))
        rows.append(dict(window_id=w['window_id'], key=w['key'], vehicle_day='day:' + w['vehicle_day'], slot_ids=w['slots'], candidate_ids=w['cands'], actions=actions[e],
                         input_sha256=[sha(('%s/%d' % (w['window_id'], i)).encode()) for i in range(m)], batches=[list(x) for x in batch_slices(m, packing)], file=rel,
                         shard_sha256=file_sha(out / rel)))
    (out / 'index').mkdir()
    json_new(out / 'index/HEADER.json', dict(schema=SCHEMA, packing=packing, batch_size=dict(formal=128, certificate=1)[packing], K=K, slots=SLOTS, queries=Q, store='full',
                                             model=dict(seed=seed, checkpoint_sha256=sha(b'ckpt%d' % seed)), scientific_ledger=True))
    json_new(out / 'index/INDEX.json', dict(header_sha256=file_sha(out / 'index/HEADER.json'), windows=rows))
    return dict(index_dir=str(out / 'index'), index_sha256=file_sha(out / 'index/INDEX.json'))


formal = {str(s): ledger('formal_%d' % s, s, 'formal', 0.0) for s in SYSTEMS}
certificate = {str(s): ledger('certificate_%d' % s, s, 'certificate', 1e-4) for s in SYSTEMS}


# ---- frozen actions, as an apply step would leave them
def frozen(seed):
    led = Ledger(formal[str(seed)]['index_dir'], formal[str(seed)]['index_sha256'])
    g = np.random.Generator(np.random.PCG64([seed, 9]))
    a = {k: np.zeros((n, F, 2)) for k in ('S0', 'C_med', 'N6', 'N6_step', 'S', 'M1', 'M2', 'N6_1se')}
    for k in ('N6_acted', 'S_acted', 'WN6_system', 'WN6_recording', 'WS_system', 'WS_recording'):
        a[k] = np.zeros(n, bool)
    for k in ('S_best', 'P_del', 'G_direct'):
        a[k] = np.full(n, -1, np.int64)
    menus = [[] for _ in range(n)]
    for e in range(n):
        tr, _, top = led.read_predictions(led.windows[e])
        Y = tr[np.arange(len(top)), top].astype(np.float64)
        swaps = [i for i, x in enumerate(actions[e]) if x['kind'] == 'R']
        dels = [i for i, x in enumerate(actions[e]) if x['kind'] == 'D']
        a['S0'][e] = Y[0]
        a['C_med'][e] = Y[0] - 0.1 * g.normal(1, 0.1) * t * np.array([1.0, 0.0])
        a['N6_step'][e] = g.normal(0, 0.08, 2) * t
        a['N6_acted'][e] = bool(swaps) and g.random() < 0.5
        a['N6'][e] = a['C_med'][e] - a['N6_step'][e] if a['N6_acted'][e] else a['C_med'][e]
        a['M1'][e] = a['C_med'][e] - (g.normal(0, 0.08, 2) * t if a['N6_acted'][e] else 0)
        a['M2'][e] = a['C_med'][e] - (g.normal(0, 0.08, 2) * t if swaps and g.random() < 0.4 else 0)
        a['N6_1se'][e] = a['C_med'][e] - 0.5 * a['N6_step'][e] * a['N6_acted'][e]
        a['S'][e] = a['C_med'][e]
        if swaps:
            a['S_best'][e] = best = int(g.choice(swaps))
            a['S_acted'][e] = g.random() < 0.5
            if a['S_acted'][e]:
                a['S'][e] = Y[best] - (a['S0'][e] - a['C_med'][e])
                menus[e] = sorted({best} | set(g.choice(swaps, size=min(5, len(swaps)), replace=False).tolist()))
            if g.random() < 0.4:
                a['P_del'][e] = int(g.choice(dels))
            if g.random() < 0.4:
                a['G_direct'][e] = int(g.choice(swaps))
    for pol, acted in (('WN6', 'N6_acted'), ('WS', 'S_acted')):
        pool = np.flatnonzero(a['S_best'] >= 0)
        for which in ('system', 'recording'):
            a['%s_%s' % (pol, which)][g.choice(pool, size=int(a[acted].sum()), replace=False)] = True
    a['menu_offsets'] = np.concatenate([[0], np.cumsum([len(m) for m in menus])]).astype(np.int64)
    a['menu_rows'] = np.array([x for m in menus for x in m], np.int64)
    return a


arrays = {s: frozen(s) for s in SYSTEMS}


def package(name, edit=None, ledgers=None, unavailable=None, windows_edit=None):
    root = ROOT / name
    root.mkdir()
    ws = [{k: w[k] for k in ('window_id', 'label_key', 'city', 'recording', 'vehicle_day', 'vehicle', 'date')} for w in windows]
    data = {s: {k: v.copy() for k, v in arrays[s].items()} for s in SYSTEMS}
    if windows_edit:
        windows_edit(ws)
    if edit:
        edit(data)
    json_new(root / 'common.json', dict(windows=ws))
    files = {'common.json': file_sha(root / 'common.json')}
    for s in SYSTEMS:
        npz_new(root / ('system_%d.npz' % s), data[s])
        files['system_%d.npz' % s] = file_sha(root / ('system_%d.npz' % s))
    json_new(root / 'PACKAGE.json', dict(schema='cl829-mtr-apply-v1', windows=len(ws), files=files, unavailable=unavailable or {str(s): [] for s in SYSTEMS},
                                         ledgers=ledgers or {k: v['index_sha256'] for k, v in formal.items()}))
    return root, file_sha(root / 'PACKAGE.json')


# ---- labels and cache
rows = []
for e, w in enumerate(windows):
    data = json.dumps({'window_id': w['label_key'], 'status': 'cached', 'h5_group': 'g_%05d' % e}).encode()
    (ROOT / 'cache/w' / ('%05d.json' % e)).write_bytes(data)
    rows.append({'window_id': w['label_key'], 'status': 'cached', 'meta_file': 'w/%05d.json' % e, 'meta_sha256': sha(data)})
(ROOT / 'cache/HEADER.json').write_text(json.dumps({'synthetic': True}))
(ROOT / 'cache/WINDOWS.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))


def h5(name, short=None, shift=0.0):
    with h5py.File(ROOT / name, 'w') as f:
        for e in range(n):
            g = f.create_group('g_%05d' % e)
            y = np.zeros((60, 4), np.float32)
            y[:F, :2] = labels[e] + shift
            y[F:, :2] = y[F - 1, :2]
            mask = np.ones(60, bool)
            mask[29] = e != short
            g['center_gt_trajs'], g['center_gt_trajs_mask'] = y, mask


h5('labels.h5')
h5('labels_short.h5', short=11)
np.savez(ROOT / 'oracle/truth.npz', y=labels.astype(np.float32))
(ROOT / 'approval.md').write_text('synthetic approval\n')

means = [2900.123456789 + i * 7.1 for i in range(3)]


def lock(name, seeds=None, value=None):
    mean = sum(means) / 3.0
    v = 0.01 * mean if value is None else value
    json_new(ROOT / name, dict(seeds=seeds or {str(s): dict(mean_mm=m) for s, m in zip(SYSTEMS, means)}, delta_mtr_mm=v, delta_mtr_mm_repr=repr(v)))
    return dict(path=str(ROOT / name), sha256=file_sha(ROOT / name))


delta = lock('delta.json')
code_sha = file_sha(CODE / 'SHA256SUMS')
cases = {}


def case(name, pkg, h5_file='labels.h5', cert=None, delta_ref=None, change=None, formal_refs=None):
    """Binding, release and config of one case."""
    root, manifest = pkg
    b = dict(approval_sha256=file_sha(ROOT / 'approval.md'), a1_manifest_sha256=manifest, heldout_h5_sha256=file_sha(ROOT / h5_file), dev_h5_path=str(ROOT / 'none.h5'),
             dev_h5_sha256='0' * 64, dev_cache_windows_sha256='0' * 64, standin_root=str(ROOT))
    release = 'synthetic release\nseal_manifest_sha256: %s\nheldout_h5_sha256: %s\n' % (manifest, b['heldout_h5_sha256'])
    cfg = dict(mode='rehearsal', code_sha256sums=code_sha, package=str(root), package_manifest_sha256=manifest, delta_lock=delta_ref or delta, formal=formal_refs or formal, certificate=cert,
               workers=8, standin_binding=str(ROOT / 'configs' / (name + '_binding.json')),
               reader=dict(h5=str(ROOT / h5_file), cache_dir=str(ROOT / 'cache'), cache_windows_sha256=file_sha(ROOT / 'cache/WINDOWS.jsonl'), approval_path=str(ROOT / 'approval.md'),
                           approval_sha256=file_sha(ROOT / 'approval.md'), release_path=str(ROOT / 'configs' / (name + '_release.md')), access_log=str(ROOT / 'log' / (name + '.md')), pc_time=PC_TIME))
    cfg = copy.deepcopy(cfg)
    if change:
        release = change(cfg, b, release) or release
    json_new(ROOT / 'configs' / (name + '_binding.json'), b)
    (ROOT / 'configs' / (name + '_release.md')).write_text(release)
    cfg['reader']['release_sha256'] = file_sha(ROOT / 'configs' / (name + '_release.md'))
    json_new(ROOT / 'configs' / (name + '.json'), cfg)
    cases[name] = dict(config=str(ROOT / 'configs' / (name + '.json')), sha256=file_sha(ROOT / 'configs' / (name + '.json')))


s7 = SYSTEMS[1]
good = package('pkg')


def one_ulp(d):
    d[s7]['S0'][3, 29, 0] = np.nextafter(d[s7]['S0'][3, 29, 0], np.inf)


def s_names_deletion(d):
    e = int(np.flatnonzero(d[s7]['S_acted'])[0])
    d[s7]['S_best'][e] = 1


def s_moved(d):
    e = int(np.flatnonzero(d[s7]['S_acted'])[0])
    d[s7]['S'][e, 5, 1] += 1e-9


def n6_moved(d):
    d[s7]['N6'][int(np.flatnonzero(d[s7]['N6_acted'])[0]), 0, 0] += 1e-9


def silent_n6(d):
    d[s7]['N6'][int(np.flatnonzero(~d[s7]['N6_acted'])[0]), 0, 0] += 1e-9


def p_del_swap(d):
    e = int(np.flatnonzero(d[s7]['P_del'] >= 0)[0])
    d[s7]['P_del'][e] = len(actions[e]) - 1


def bad_day(ws):
    ws[0]['vehicle_day'] = ws[-1]['vehicle_day']


def swapped_label_key(ws):
    ws[0]['label_key'], ws[1]['label_key'] = ws[1]['label_key'], ws[0]['label_key']


case('A_full', good, cert=certificate)
case('A_one_worker', good, change=lambda c, b, r: c.update(workers=1))
case('J5_short_mask', good, h5_file='labels_short.h5')
case('J1_s0_one_ulp', package('pkg_ulp', one_ulp))
case('J1_s_names_deletion', package('pkg_sdel', s_names_deletion))
case('J1_s_moved', package('pkg_smoved', s_moved))
case('J1_n6_moved', package('pkg_n6moved', n6_moved))
case('J1_n6_silent_moved', package('pkg_n6silent', silent_n6))
case('J1_p_del_is_a_swap', package('pkg_pdel', p_del_swap))
case('J1_day_grouping', package('pkg_day', windows_edit=bad_day))
case('J1_label_keys_swapped', package('pkg_keys', windows_edit=swapped_label_key))
case('J1_window_order', package('pkg_order', windows_edit=lambda ws: ws.reverse()))
case('J1_package_digest', good, change=lambda c, b, r: c.update(package_manifest_sha256='0' * 64))
case('J1_ledger_replaced', good, formal_refs={**formal, str(s7): certificate[str(s7)]})
case('J1_two_seeds_swapped', package('pkg_swapped', ledgers={str(SYSTEMS[0]): formal[str(SYSTEMS[0])]['index_sha256'], str(s7): formal[str(SYSTEMS[2])]['index_sha256'],
                                                           str(SYSTEMS[2]): formal[str(s7)]['index_sha256']}),
     formal_refs={str(SYSTEMS[0]): formal[str(SYSTEMS[0])], str(s7): formal[str(SYSTEMS[2])], str(SYSTEMS[2]): formal[str(s7)]})
case('J1_delta_digest', good, delta_ref=dict(delta, sha256='0' * 64))
case('J1_delta_two_seeds', good, delta_ref=lock('delta_two.json', seeds={str(s): dict(mean_mm=m) for s, m in zip(SYSTEMS[:2], means)}))
case('J1_delta_value', good, delta_ref=lock('delta_value.json', value=3.1852250056378315))
case('J1_release_seal', good, change=lambda c, b, r: r.replace(good[1], '1' * 64))
case('J1_approval', good, change=lambda c, b, r: b.update(approval_sha256='2' * 64))
case('J1_h5_digest', good, change=lambda c, b, r: (c['reader'].update(h5=str(ROOT / 'labels_short.h5')), None)[1])
case('J1_code_digest', good, change=lambda c, b, r: c.update(code_sha256sums='3' * 64))
case('J1_real_mode', good, change=lambda c, b, r: c.update(mode='real'))
case('J2_repeated_window', package('pkg_twice', windows_edit=lambda ws: ws.__setitem__(1, dict(ws[0]))))
case('J3_missing_1se', package('pkg_no1se', lambda d: [d[s].pop('N6_1se') for s in SYSTEMS], unavailable={str(s): ['N6-1se', 'W-S-recording'] for s in SYSTEMS}))
json_new(ROOT / 'standins.json', dict(cases=cases, windows=n, formal=formal, certificate=certificate, short=windows[11]['window_id'], delta=0.01 * (sum(means) / 3.0)))
shutil.copy(__file__, ROOT / 'oracle/make_standins.py')
print('STANDINS windows %d actions %d replaceable %d cases %d' % (n, sum(map(len, actions)), sum(any(x['kind'] == 'R' for x in a) for a in actions), len(cases)))
