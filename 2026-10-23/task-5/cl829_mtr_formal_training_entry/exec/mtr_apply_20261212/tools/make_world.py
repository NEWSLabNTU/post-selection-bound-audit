"""Synthetic world for the MTR apply step, then its configs.  Nothing real is read except my own stand-in runs (blind fit, policy pipeline).
usage: python -B make_world.py APPLY_CODE JOIN_CODE BLINDFIT_CODE POLICY_RUN POLICY_MANIFEST_SHA256 ROOT      (ROOT must not exist)
Windows: 40 vehicle-days in five cities, history.npz per window (32 slots), inputs in an order that is not the window_id order.
Handoffs: three launches of the blind-fit entry on its own stand-in labels (GPU 0, read-only elsewhere).  Policies: the finals of the policy rehearsal."""
import copy
import hashlib
import io
import json
import os
import stat
import subprocess
import sys
import time
from pathlib import Path

APPLY, JOIN, BF, POLICY, POLICY_SHA, ROOT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5], Path(sys.argv[6])
sys.path[:0] = [str(APPLY)]
import h5py  # noqa: E402
import numpy as np  # noqa: E402
import make_identity_index  # noqa: E402
import make_reference_record  # noqa: E402
from wfledger.ledger import SCHEMA, action_rows, batch_slices  # noqa: E402
from wfledger.storage import canonical, digest, file_sha, json_new, npz_new  # noqa: E402

PY = sys.executable
SYSTEMS = (20261006, 20261007, 20261008)
K, SLOTS, Q, F, PAST = 31, 32, 64, 30, 21
CITIES = ('boston', 'las_vegas', 'pittsburgh', 'singapore', 'uncertified')
PC_TIME = '2026-12-12 16:00:00 +0800'
rng = np.random.Generator(np.random.PCG64(2026121216))
ROOT.mkdir(mode=0o700)
for d in ('inputs', 'inputs/windows', 'fit', 'configs', 'runs', 'oracle', 'log', 'cache', 'cache/w', 'outside'):
    (ROOT / d).mkdir()
(ROOT / 'outside/probe.txt').write_text('a file no config declares\n')


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ---------------------------------------------------------------- windows and histories
def track(r, distance, gaps):
    """One object's 21 frames in the 39-column layout: positions, size, type, heading, velocity; the anchor frame lies at `distance`."""
    ang, speed, head = r.uniform(0, 2 * np.pi), abs(r.normal(0, 6)), r.uniform(-np.pi, np.pi)
    t = 0.1 * (np.arange(PAST) - 20)
    xy = distance * np.array([np.cos(ang), np.sin(ang)]) + speed * np.array([np.cos(head), np.sin(head)]) * t[:, None] + 0.02 * r.normal(size=(PAST, 2)) * (t[:, None] != 0)
    a = np.zeros((PAST, 39), np.float32)
    a[:, :2], a[:, 2], a[:, 3:6] = xy, 0.1 * r.normal(), abs(r.normal(2, 0.5, 3))
    a[:, 6 + int(r.integers(0, 3))] = 1.0
    a[:, 9:32], a[:, 32] = r.normal(size=23), t
    a[:, 33], a[:, 34], a[:, 35], a[:, 36] = np.sin(head), np.cos(head), speed * np.cos(head), speed * np.sin(head)
    mask = np.ones(PAST, bool)
    if gaps:
        mask[r.random(PAST) < 0.25] = False
        if r.random() < 0.15:
            mask[20] = False
        if not mask.any():
            mask[int(r.integers(0, PAST))] = True
        a[~mask] = 0.0
    return a, mask


windows = []
for d in range(40):
    city, vehicle, date = CITIES[d % 5], 'veh-%02d' % (10 + d // 5 % 6 + 10 * (d % 5)), '2021.06.%02d' % (1 + d // 4)
    for r in range(2 if d % 13 == 7 else 1):
        rec = '%s.%02d.15.00_%s' % (date, 8 + r, vehicle)
        for w in range(3 + (d + r) % 3):
            key = dict(recording_id=rec, anchor_us=1_623_000_000_000_000 + d * 10 ** 10 + r * 10 ** 9 + w * 10 ** 7, center_id='ego')
            full = rng.random() < 0.7
            occupied = K if full else int(rng.integers(1, 20))
            n_cand = int(rng.integers(1, 6)) if full else 0
            near = np.sort(rng.uniform(3, 60, occupied))
            ego, ego_mask = track(rng, 0.0, False)
            if rng.random() < 0.1:
                ego_mask[int(rng.integers(0, 19))] = False
            slots = [(ego, ego_mask)] + [track(rng, x, True) for x in near]
            extra = [track(rng, x, True) for x in rng.uniform(60, 90, n_cand)]
            names = ['%016x' % int(x) for x in rng.integers(0, 2 ** 62, occupied + n_cand)]
            order = np.argsort([x.encode() for x in names[occupied:]]) if n_cand else []
            windows.append(dict(key=key, window_id=digest(canonical(key)), label_key='%s|%d|ego' % (rec, key['anchor_us']), city=city, recording=rec, vehicle_day='%s_%s' % (date, vehicle), vehicle=vehicle,
                                date=date.replace('.', '-'), slots=['ego'] + names[:occupied] + [None] * (K - occupied), cands=[names[occupied:][j] for j in order],
                                s0=slots + [(np.zeros((PAST, 39), np.float32), np.zeros(PAST, bool))] * (K - occupied), extra=[extra[j] for j in order], v0=float(np.hypot(*ego[20, 35:37]))))
windows = [windows[i] for i in rng.permutation(len(windows))]
n = len(windows)
assert [w['window_id'] for w in windows] != sorted(w['window_id'] for w in windows)


def write_inputs(name, edit=None):
    """Input folder in the delivered format; edit(e, arrays, meta) may change a window before it is written."""
    root = ROOT / name
    (root / 'windows').mkdir(parents=True, exist_ok=True)
    lines = []
    for e, w in enumerate(windows):
        d = root / 'windows' / w['window_id']
        d.mkdir()
        arrays = {'s0_obj_trajs': np.stack([x[0] for x in w['s0']]), 's0_obj_trajs_mask': np.stack([x[1] for x in w['s0']]),
                  'cand_obj_trajs': np.stack([x[0] for x in w['extra']]) if w['extra'] else np.zeros((0, PAST, 39), np.float32),
                  'cand_obj_trajs_mask': np.stack([x[1] for x in w['extra']]) if w['extra'] else np.zeros((0, PAST), bool)}
        meta = dict(window_id=w['window_id'], window_key=w['key'], slot_ids=list(w['slots']), cand_ids=list(w['cands']), target_id='ego', dataset_name='synthetic')
        if edit:
            edit(e, arrays, meta)
        npz_new(d / 'history.npz', arrays)
        json_new(d / 'INPUT.json', dict(version='mtr-history-membership-1', producer='make_world.py', windows=[dict(file='history.npz', sha256=file_sha(d / 'history.npz'), meta=meta)]))
        lines.append(canonical(dict(index=e, window_id=w['window_id'], input_sha256=file_sha(d / 'INPUT.json'), history_sha256=file_sha(d / 'history.npz'))) + b'\n')
    (root / 'WINDOWS.jsonl').write_bytes(b''.join(lines))
    return root


def receipt(root, split='synthetic'):
    out = dict(status='PASS', split=split, labels_read=False, future_written=False, windows_jsonl_sha256=file_sha(root / 'WINDOWS.jsonl'), windows=n)
    path = root / 'RECEIPT.json'
    path.write_bytes(canonical(out) + b'\n')
    return dict(dir=str(root), windows_sha256=out['windows_jsonl_sha256'], receipt_sha256=file_sha(path))


inputs = receipt(write_inputs('inputs'))
table = 'model,window_id,recording_id,vehicle_day,city\n' + ''.join('autobot,%s,%s,%s,%s\n' % (w['label_key'], w['recording'], w['vehicle_day'], w['city']) for w in sorted(windows, key=lambda x: x['label_key']))
(ROOT / 'attributes.csv').write_text(table, encoding='utf-8')
attributes = dict(path=str(ROOT / 'attributes.csv'), sha256=file_sha(ROOT / 'attributes.csv'))
index_sha, _ = make_identity_index.build(inputs['dir'], inputs['windows_sha256'], attributes['path'], attributes['sha256'], str(ROOT / 'identity'))
identity = dict(dir=str(ROOT / 'identity'), sha256=index_sha)

# ---------------------------------------------------------------- ledgers
actions = [action_rows(w['slots'], w['cands']) for w in windows]
t = (np.arange(1, F + 1) / 10.0)[:, None]
base = np.stack([w['v0'] * t * np.array([[1.0, 0.0]]) for w in windows]) + np.cumsum(rng.normal(0.0, 0.03, size=(n, F, 2)), axis=1)
labels = base + rng.normal(0, 0.3, (n, 1, 2)) * t + rng.normal(0, 0.02, (n, F, 2))


def run_id(s):
    return 'synthetic-mtr-%d' % s


def ledger(name, seed, packing, jitter, head=None, drop=None):
    out = ROOT / name
    (out / 'w').mkdir(parents=True)
    g = np.random.Generator(np.random.PCG64([seed, 5]))
    rows = []
    for e, w in enumerate(windows):
        m = len(actions[e])
        centre = base[e] + g.normal(0, 0.25, (1, 2)) * t
        traj = (centre[None, None] + g.normal(0, 0.5, (1, Q, 1, 2)) * t + g.normal(0, 0.12, (m, Q, 1, 2)) * t).astype(np.float32) + np.float32(jitter)
        logit = g.normal(0, 1, (1, Q)) + g.normal(0, 0.25, (m, Q))
        logit[:, g.integers(0, Q)] += 2.0
        p = np.exp(logit - logit.max(1, keepdims=True))
        p = (p / p.sum(1, keepdims=True)).astype(np.float32)
        for j in range(0, m, 11):                                      # exact ties at the top: the lower query wins
            a, b = np.argsort(-p[j], kind='stable')[:2]
            p[j, a] = p[j, b] = (p[j, a] + p[j, b]) / 2
        top = np.argmax(p, axis=1).astype(np.int64)
        kept = np.argsort(-p, axis=1, kind='stable')[:, :6].astype(np.int64)
        kept = np.stack([g.permutation(x) for x in kept])                # the returned order is not the probability order
        rel = 'w/%s.npz' % w['window_id'][:24]
        npz_new(out / rel, dict(traj=traj, probs=p, top1=top, kept_ids=kept, kept_traj=traj[np.arange(m)[:, None], kept], a_type=np.array([{'S0': 0, 'D': 1, 'R': 2}[a['kind']] for a in actions[e]], np.int8),
                                o_slot=np.array([a['slot'] for a in actions[e]], np.int16), i_index=np.array([a['candidate'] for a in actions[e]], np.int32)))
        if e == drop:
            continue
        rows.append(dict(window_id=w['window_id'], key=w['key'], vehicle_day=w['vehicle_day'], slot_ids=w['slots'], candidate_ids=w['cands'], actions=actions[e],
                         input_sha256=[sha(('%s/%d' % (w['window_id'], i)).encode()) for i in range(m)], batches=[list(x) for x in batch_slices(m, packing)], file=rel, shard_sha256=file_sha(out / rel)))
    (out / 'index').mkdir()
    header = dict(schema=SCHEMA, packing=packing, batch_size=dict(formal=128, certificate=1)[packing], K=K, slots=SLOTS, queries=Q, store='full', cache_sha256=index_sha,
                  input_list_sha256=inputs['windows_sha256'], scientific_ledger=False,
                  model=dict(seed=seed, run_id=run_id(seed), checkpoint_sha256=sha(run_id(seed).encode()), float32_matmul_precision='highest'))
    header.update(head or {})
    json_new(out / 'index/HEADER.json', header)
    json_new(out / 'index/INDEX.json', dict(header_sha256=file_sha(out / 'index/HEADER.json'), windows=rows))
    return dict(index_dir=str(out / 'index'), index_sha256=file_sha(out / 'index/INDEX.json'))


formal = {str(s): ledger('formal_%d' % s, s, 'formal', 0.0) for s in SYSTEMS}
certificate = {str(s): ledger('certificate_%d' % s, s, 'certificate', 1e-4) for s in SYSTEMS}

# ---------------------------------------------------------------- three blind fits on stand-in labels, through the real entry
sys.path[:0] = [str(BF / 'tests'), str(BF)]
import obs_driver as OD  # noqa: E402
import standin_data as SD  # noqa: E402
from cl449 import codefiles  # noqa: E402

code_sha, code_table = codefiles.manifest(str(BF))
info = SD.make(str(ROOT / 'fit/data'), seed=11, systems=SYSTEMS)
runtime = OD.runtime()
fits = {}
# chosen before the run: finite thresholds with a one-se arm; everything acts (thresholds may be infinite); finite without a one-se arm
for s, family, seed, fixture in ((SYSTEMS[0], 'A', 3, None), (SYSTEMS[1], 'A', 1, None), (SYSTEMS[2], 'A', 3, 'force_1se_undefined')):
    b = SD.binding(info, s, code_table, runtime, family=family, label_seed=seed, fixture=fixture, delay=5, maxrt=1800, period=5)
    path = ROOT / 'fit' / ('binding_%d.json' % s)
    path.write_text(json.dumps(b, indent=1, sort_keys=True), encoding='utf-8')
    run_root, lid = ROOT / 'fit' / ('run_%d' % s), 'apply-world-%d' % s
    p = subprocess.run(['bash', str(BF / 'launch/blindfit_launch.sh'), str(BF), str(path), str(run_root), lid, str(s)], capture_output=True)
    print('FIT', s, p.stdout.decode().strip(), flush=True)
    rec = run_root / 'public' / lid / 'RECEIPT.json'
    for _ in range(1200):
        if rec.exists():
            break
        time.sleep(0.5)
    r = json.loads(rec.read_bytes())
    sealed = run_root / 'sealed' / ('s%d' % s)
    for _ in range(60):
        if os.path.lexists(sealed):
            break
        time.sleep(0.5)
    os.chmod(sealed, 0o500)                                            # my own stand-in seal: copied out, then closed again
    src = sealed / 'HANDOFF.bin'
    os.chmod(src, 0o400)
    data = src.read_bytes()
    os.chmod(src, 0)
    os.chmod(sealed, 0)
    (ROOT / 'fit' / ('HANDOFF_%d.bin' % s)).write_bytes(data)
    (ROOT / 'fit' / ('RECEIPT_%d.json' % s)).write_bytes(rec.read_bytes())
    assert r['status'] == 'SUCCESS' and sha(data) == r['handoff_sha256'], r
    fits[str(s)] = {k: dict(path=str(ROOT / 'fit' / q), sha256=file_sha(ROOT / 'fit' / q)) for k, q in
                    (('binding', 'binding_%d.json' % s), ('handoff', 'HANDOFF_%d.bin' % s), ('receipt', 'RECEIPT_%d.json' % s))}

refs_sha = make_reference_record.build(str(POLICY), POLICY_SHA, str(ROOT / 'references.json'))
references = dict(path=str(ROOT / 'references.json'), sha256=refs_sha, assets_dir=str(POLICY / 'final'))

# ---------------------------------------------------------------- configs
good = dict(schema='cl829-mtr-apply-config-v1', mode='rehearsal', code_sha256sums=file_sha(APPLY / 'SHA256SUMS'), workers=8, inputs=inputs, attributes=attributes, identity_index=identity,
            references=references, exposure_sha256=None, systems={s: dict(fits[s], ledger=formal[s]) for s in formal}, denied_probes=[str(ROOT / 'outside/probe.txt')])
cases = {}


def case(name, change=None):
    cfg = copy.deepcopy(good)
    if change:
        change(cfg)
    json_new(ROOT / 'configs' / (name + '.json'), cfg)
    cases[name] = dict(config=str(ROOT / 'configs' / (name + '.json')), sha256=file_sha(ROOT / 'configs' / (name + '.json')))


s6, s7, s8 = (str(s) for s in SYSTEMS)
case('good')
case('good_again')
case('good_two_workers', lambda c: c.update(workers=2))
case('no_real', lambda c: (c.update(mode='real', approval=dict(path=str(ROOT / 'outside/probe.txt'), sha256=file_sha(ROOT / 'outside/probe.txt')))))
case('code_digest', lambda c: c.update(code_sha256sums='0' * 64))
case('probe_declared', lambda c: c.update(denied_probes=[str(ROOT / 'attributes.csv')]))
case('probe_missing', lambda c: c.update(denied_probes=[]))
for kind in ('binding', 'handoff', 'receipt'):
    case('digest_' + kind, lambda c, kind=kind: c['systems'][s7][kind].update(sha256='1' * 64))
    case('swapped_' + kind, lambda c, kind=kind: c['systems'][s7].update({kind: c['systems'][s6][kind]}))
case('ledger_swapped', lambda c: c['systems'][s7].update(ledger=formal[s6]))
case('ledger_certificate', lambda c: c['systems'][s7].update(ledger=certificate[s7]))
case('ledger_other_checkpoint', lambda c: c['systems'][s7].update(ledger=ledger('formal_ckpt', SYSTEMS[1], 'formal', 0.0, head=dict(
    model=dict(seed=SYSTEMS[1], run_id=run_id(SYSTEMS[1]), checkpoint_sha256='2' * 64, float32_matmul_precision='highest')))))
case('ledger_scientific', lambda c: c['systems'][s7].update(ledger=ledger('formal_sci', SYSTEMS[1], 'formal', 0.0, head=dict(scientific_ledger=True))))
case('ledger_short', lambda c: c['systems'][s7].update(ledger=ledger('formal_short', SYSTEMS[1], 'formal', 0.0, drop=5)))
heldout = write_inputs('inputs_heldout')
case('split_heldout', lambda c: c.update(inputs=receipt(heldout, 'heldout')))


def one_ulp(e, arrays, meta):
    if e == 4:
        arrays['s0_obj_trajs'][0, 20, 0] = np.nextafter(arrays['s0_obj_trajs'][0, 20, 0], np.float32(9))


case('inputs_other_bytes', lambda c: c.update(inputs=receipt(write_inputs('inputs_ulp', one_ulp))))
first = next(w for w in windows if len(w['cands']) > 1)
lines = table.splitlines(True)
(ROOT / 'attributes_short.csv').write_text(''.join(lines[:-1]), encoding='utf-8')
case('attributes_short', lambda c: c.update(attributes=dict(path=str(ROOT / 'attributes_short.csv'), sha256=file_sha(ROOT / 'attributes_short.csv'))))
refs = json.loads((ROOT / 'references.json').read_bytes())
other = copy.deepcopy(refs)
other['systems'][s7]['G_direct'] = other['systems'][s6]['G_direct']
json_new(ROOT / 'references_seed.json', other)
case('policy_other_seed', lambda c: c['references'].update(path=str(ROOT / 'references_seed.json'), sha256=file_sha(ROOT / 'references_seed.json')))
index = json.loads((ROOT / 'identity/INDEX.json').read_bytes())
row = next(r for r in index['windows'] if r['window_id'] == first['window_id'])
row['candidate_ids'] = row['candidate_ids'][::-1]
(ROOT / 'identity_swapped').mkdir()
json_new(ROOT / 'identity_swapped/INDEX.json', index)
case('identity_swapped', lambda c: c.update(identity_index=dict(dir=str(ROOT / 'identity_swapped'), sha256=file_sha(ROOT / 'identity_swapped/INDEX.json'))))

# ---------------------------------------------------------------- labels, cache and release files for the join rehearsal (A6)
rows = []
for e, w in enumerate(windows):
    data = json.dumps({'window_id': w['label_key'], 'status': 'cached', 'h5_group': 'g_%05d' % e}).encode()
    (ROOT / 'cache/w' / ('%05d.json' % e)).write_bytes(data)
    rows.append({'window_id': w['label_key'], 'status': 'cached', 'meta_file': 'w/%05d.json' % e, 'meta_sha256': sha(data)})
(ROOT / 'cache/HEADER.json').write_text(json.dumps({'synthetic': True}))
(ROOT / 'cache/WINDOWS.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
with h5py.File(ROOT / 'labels.h5', 'w') as f:
    for e in range(n):
        g = f.create_group('g_%05d' % e)
        y = np.zeros((60, 4), np.float32)
        y[:F, :2] = labels[e]
        y[F:, :2] = y[F - 1, :2]
        g['center_gt_trajs'], g['center_gt_trajs_mask'] = y, np.ones(60, bool)
np.savez(ROOT / 'oracle/truth.npz', y=labels.astype(np.float32), window_id=np.array([w['window_id'] for w in windows]))
(ROOT / 'approval.md').write_text('synthetic approval\n')
means = [2900.123456789 + i * 7.1 for i in range(3)]
delta = 0.01 * (sum(means) / 3.0)
json_new(ROOT / 'delta.json', dict(seeds={str(s): dict(mean_mm=m) for s, m in zip(SYSTEMS, means)}, delta_mtr_mm=delta, delta_mtr_mm_repr=repr(delta)))
json_new(ROOT / 'standins.json', dict(cases=cases, windows=n, formal=formal, certificate=certificate, references=references, inputs=inputs, identity=identity, fits=fits, pc_time=PC_TIME,
                                      join_code_sha256sums=file_sha(JOIN / 'SHA256SUMS'), blindfit_code=code_sha))
tau = {}
for s in SYSTEMS:
    import handoff
    a, _, _ = handoff.load((ROOT / 'fit' / ('HANDOFF_%d.bin' % s)).read_bytes(), fits[str(s)]['handoff']['sha256'])
    tau[str(s)] = {k: float(a[k][0]) for k in ('n6.tau', 's.tau', 'n6_1se.defined', 'n6.kappa', 's.lam')}
print('WORLD windows %d actions %d replaceable %d cases %d' % (n, sum(map(len, actions)), sum(bool(w['cands']) for w in windows), len(cases)))
print('HANDOFFS', json.dumps(tau))
