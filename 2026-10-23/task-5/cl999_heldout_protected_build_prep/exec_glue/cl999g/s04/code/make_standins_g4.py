"""CL999G supplement 04: stand-ins for rehearsals A, A', B and C.  Synthetic labels only; nothing real is read
except the r2 dev rehearsal package and the dev ledgers (label-free).

usage: python -I -B make_standins_g4.py CODE_R3 R2_PRIVATE LEDGERS_PARENT HANDOFF_DIR BOUND_DIR INPUTS_DIR ROOT
  ROOT must not exist.  Writes under ROOT: cache/, heldout.h5 (+ heldout_b2.h5 with one window one frame short),
  approval.md, releases, bindings, pkg_Ap/ and pkg_B3a/ (derived packages), v0L_*/ seals, configs/, labels_truth.npz
  (the synthetic labels, for the independent hand checks only), standins.json (digests).  Prints counts only.
The synthetic future of window w is sealed S0 of system 20261006 plus a smooth offset a t + b t^2 (+ noise) drawn
from PCG64(SeedSequence([20261208, 99])) - generated here, never by the tested code.
"""

import hashlib
import json
import shutil
import sys
from pathlib import Path

CODE_R3, R2, LEDGERS, HANDOFFS, BOUND, INPUTS, ROOT = (Path(a) for a in sys.argv[1:8])
sys.path.insert(0, str(CODE_R3))

import numpy as np  # noqa: E402
import h5py  # noqa: E402

from prejoin import write_package  # noqa: E402  (bound module; writes the package format)
from cl131 import ledger as LED  # noqa: E402

SYSTEMS = (20261006, 20261007, 20261008)
PC_TIME = '2026-12-08 22:00:00 +0800'


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 22), b''):
            h.update(block)
    return h.hexdigest()


def read_package(path):
    with np.load(path, allow_pickle=False) as z:
        meta = json.loads(bytes(z['metadata']).decode('utf-8'))

        def dec(node):
            if isinstance(node, dict):
                if set(node) == {'array'}:
                    return np.array(z[node['array']])
                if set(node) == {'float'}:
                    return float.fromhex(node['float'])
                return {k: dec(v) for k, v in node.items()}
            if isinstance(node, list):
                return [dec(v) for v in node]
            return node
        return dec(meta)


def flip(h):
    return ('0' if h[0] != '0' else '1') + h[1:]


ROOT.mkdir(mode=0o700)
for sub in ('cache', 'cache/w', 'log', 'configs', 'priv'):
    (ROOT / sub).mkdir(mode=0o700)
common = read_package(R2 / 'common.npz')
keys = list(common['keys'])
n = len(keys)
s0 = read_package(R2 / 'system_20261006.npz')['actions']['S0']

# ---- L from the dev ledger of the first system (label-free), v0 synthetic with one non-finite value
led_dir = LEDGERS / ('formal_s%d' % SYSTEMS[0]) / 'ledger'
rows = LED._ledger_rows(str(led_dir))
L = np.zeros(n, dtype=np.int64)
for e, k in enumerate(keys):
    arrays, _ = LED.load_shard(str(led_dir), rows[k])
    n_swap = int((np.asarray(arrays['a_type']) == 2).sum())
    assert n_swap % 14 == 0
    L[e] = n_swap // 14
rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261208, 99])))
v0 = rng.uniform(0.0, 15.0, size=n)
v0[rng.integers(0, n, size=40)] = rng.uniform(0.0, 0.49, size=40)
v0[7] = np.nan

# ---- synthetic labels
t = (np.arange(1, 31) * 0.1)[:, None]
a = rng.normal(0.0, 0.25, size=(n, 1, 2))
b = rng.normal(0.0, 0.04, size=(n, 1, 2))
y = s0 + a * t[None] + b * (t[None] ** 2) + rng.normal(0.0, 0.02, size=(n, 30, 2))
np.savez(ROOT / 'labels_truth.npz', keys=np.array(keys), y=y)

# ---- cache
wrows = []
for e, k in enumerate(keys):
    meta = {'window_id': k, 'status': 'cached', 'h5_group': 'g_%05d' % e}
    data = json.dumps(meta).encode()
    rel = 'w/%05d.json' % e
    (ROOT / 'cache' / rel).write_bytes(data)
    wrows.append({'window_id': k, 'status': 'cached', 'meta_file': rel, 'meta_sha256': hashlib.sha256(data).hexdigest()})
(ROOT / 'cache' / 'HEADER.json').write_text(json.dumps({'synthetic': True}))
(ROOT / 'cache' / 'WINDOWS.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in wrows))
B2_WINDOW = 1000


def make_h5(path, short=None):
    with h5py.File(path, 'w') as f:
        for e in range(n):
            g = f.create_group('g_%05d' % e)
            fut = np.zeros((60, 4), dtype=np.float64)
            fut[:30, :2] = y[e]
            fut[30:, :2] = y[e][-1]
            mask = np.ones(60, dtype=bool)
            if short == e:
                mask[29] = False
            g['center_gt_trajs'] = fut
            g['center_gt_trajs_mask'] = mask


make_h5(ROOT / 'heldout.h5')
make_h5(ROOT / 'heldout_b2.h5', short=B2_WINDOW)
(ROOT / 'approval.md').write_text('synthetic signed approval stand-in (CL999G supplement 04)\n')


# ---- derived packages
def derive(name, edit):
    dst = ROOT / name
    dst.mkdir(mode=0o700)
    for rel in ('displacement', ):
        shutil.copytree(R2 / rel, dst / rel)
    for rel in ('driver_evidence.json', 'package.json', 'PUBLIC.json', 'read.trace') + tuple(
            'system_%d.npz' % s for s in SYSTEMS):
        shutil.copy2(R2 / rel, dst / rel)
    body = read_package(R2 / 'common.npz')
    edit(body)
    write_package(dst / 'common.npz', body)
    man = json.loads((R2 / 'seal_manifest.json').read_bytes())
    man['shared']['common.npz'] = sha_file(dst / 'common.npz')
    (dst / 'seal_manifest.json').write_text(json.dumps(man, sort_keys=True, separators=(',', ':')))
    return dst


def exposure_edit(body):
    exp = body['exposure']
    days = [f['day'] for f in exp['daily_flags']]
    flags = []
    for j, day in enumerate(days):
        cyc = [True, False, None, True, False]
        flags.append({'day': day, 'vehicle_seen_dev': cyc[j % 5] if j % 7 else None,
                      'vehicle_seen_training': j % 3 != 0, 'date_seen_dev': j % 2 == 0,
                      'same_city_date_seen_training': (j % 4 == 0) if j % 9 else None})
    exp['daily_flags'] = flags
    exp['wide_hit_keys'] = keys[::25]
    exp['tight_hit_keys'] = keys[::50]
    exp['tight_undetermined_keys'] = keys[3::97]
    exp['wide_undetermined_keys'] = keys[3::61]


def coverage_edit(body):
    body['eligibility']['decision_coverage']['expected_rows'] = n + 1


pkgs = {'A': R2, 'Ap': derive('pkg_Ap', exposure_edit), 'B3a': derive('pkg_B3a', coverage_edit)}
expected = {k: {'seal_manifest_sha256': sha_file(p / 'seal_manifest.json'), 'public_sha256': sha_file(p / 'PUBLIC.json'),
                'trace_sha256': sha_file(p / 'read.trace')} for k, p in pkgs.items()}


# ---- v0/L seals
def v0l(name, pkg, key_edit=None):
    d = ROOT / name
    d.mkdir(mode=0o700)
    ks, vv, LL = list(keys), v0.copy(), L.copy()
    if key_edit == 'missing':
        ks, vv, LL = ks[:-1], vv[:-1], LL[:-1]
    elif key_edit == 'extra':
        ks, vv, LL = ks + ['zz_synthetic_extra_window'], np.append(vv, 1.0), np.append(LL, 0)
    body = {'schema': 'cl999g-v0-L-v1', 'keys': ks, 'v0_mps': vv, 'L': LL,
            'a1_seal_manifest_sha256': expected[pkg]['seal_manifest_sha256']}
    arts = {'v0_L.npz': write_package(d / 'v0_L.npz', body)}
    (d / 'evidence.json').write_text(json.dumps({'synthetic': True, 'source': 'dev ledger swap counts / 14'}))
    arts['evidence.json'] = sha_file(d / 'evidence.json')
    (d / 'v0L_manifest.json').write_text(json.dumps(arts, sort_keys=True, separators=(',', ':')))
    return d, sha_file(d / 'v0L_manifest.json')


seals = {'A': v0l('v0L_A', 'A'), 'Ap': v0l('v0L_Ap', 'Ap'), 'B3a': v0l('v0L_B3a', 'B3a'),
         'B6m': v0l('v0L_missing', 'A', 'missing'), 'B6x': v0l('v0L_extra', 'A', 'extra')}


# ---- releases, bindings, configs
def binding(tag, pkg, h5):
    h5_sha = sha_file(ROOT / h5)
    rel = ROOT / ('release_%s.md' % tag)
    rel.write_text('synthetic release stand-in\nseal_manifest_sha256: %s\nheldout_h5_sha256: %s\n'
                   % (expected[pkg]['seal_manifest_sha256'], h5_sha))
    b = {'approval_sha256': sha_file(ROOT / 'approval.md'), 'a1_manifest_sha256': expected[pkg]['seal_manifest_sha256'],
         'heldout_h5_sha256': h5_sha, 'dev_h5_path': str(ROOT / 'no_dev.h5'), 'dev_h5_sha256': '0' * 64,
         'dev_cache_windows_sha256': '0' * 64, 'standin_root': str(ROOT)}
    bp = ROOT / ('binding_%s.json' % tag)
    bp.write_text(json.dumps(b, sort_keys=True))
    return rel, bp


cases = {'A': ('A', 'A', 'heldout.h5', None), 'Ap': ('Ap', 'Ap', 'heldout.h5', None),
         'B1': ('A', 'A', 'heldout.h5', 'flip_manifest'), 'B1c': ('A', 'A', 'heldout.h5', 'flip_public'),
         'B2': ('A', 'A', 'heldout_b2.h5', None), 'B3a': ('B3a', 'B3a', 'heldout.h5', None),
         'B3b': ('A', 'A', 'heldout.h5', None), 'B4': ('A', 'A', 'heldout.h5', None),
         'B6m': ('A', 'B6m', 'heldout.h5', None), 'B6x': ('A', 'B6x', 'heldout.h5', None),
         'Cp': ('A', 'A', 'heldout.h5', None)}
out = {'windows': n, 'b2_window': B2_WINDOW, 'expected': expected, 'v0L': {k: v[1] for k, v in seals.items()},
       'configs': {}}
for case, (pkg, seal, h5, fault) in cases.items():
    rel, bp = binding(case, pkg, h5)
    exp = dict(expected[pkg])
    if fault == 'flip_manifest':
        exp['seal_manifest_sha256'] = flip(exp['seal_manifest_sha256'])
    if fault == 'flip_public':
        exp['public_sha256'] = flip(exp['public_sha256'])
    cfg = {'mode': 'rehearsal', 'standin': {'binding_path': str(bp)}, 'expected_a1': exp, 'split_days': 40,
           'a1_root': str(pkgs[pkg]), 'v0L_root': str(seals[seal][0]), 'v0L_manifest_sha256': seals[seal][1],
           'code_r3': str(CODE_R3), 'bound_dir': str(BOUND), 'inputs_dir': str(INPUTS),
           'ledgers': {str(s): str(LEDGERS / ('formal_s%d' % s) / 'ledger') for s in SYSTEMS},
           'handoffs': {str(s): str(HANDOFFS / ('handoff_%d.bin' % s)) for s in SYSTEMS},
           'reader': {'h5': str(ROOT / h5), 'cache_dir': str(ROOT / 'cache'),
                      'cache_windows_sha256': sha_file(ROOT / 'cache' / 'WINDOWS.jsonl'),
                      'approval_path': str(ROOT / 'approval.md'), 'approval_sha256': sha_file(ROOT / 'approval.md'),
                      'release_path': str(rel), 'release_sha256': sha_file(rel),
                      'access_log': str(ROOT / 'log' / ('HO7B_LABEL_ACCESS_LOG_%s.md' % case)), 'pc_time': PC_TIME}}
    path = ROOT / 'configs' / ('config_%s.json' % case)
    path.write_text(json.dumps(cfg, sort_keys=True, indent=1))
    out['configs'][case] = {'path': str(path), 'sha256': sha_file(path)}
(ROOT / 'standins.json').write_text(json.dumps(out, sort_keys=True, indent=1))
print('standins: windows %d, replaceable %d, nonfinite v0 %d, configs %d' % (n, int((L > 0).sum()),
                                                                              int((~np.isfinite(v0)).sum()), len(cases)))
