"""CL268 tests (spec 7, these five only) and the engineering dry run (spec 5 step 4) on synthetic data.

Synthetic H5 roots, matching raw_identity.jsonl lists and training-config stubs are built here; FakeModel is a numpy
stand-in whose outputs for a record depend only on that record's own inputs (never on its position in the batch).
Environment: CL268_TEST_ROOT (writable scratch, required), CL268_TOOLS_DIR (cl131 tools directory).
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
TOOLS = os.environ.get('CL268_TOOLS_DIR', '/home/thsxw/cl131/formal_s20261008/code')
sys.path.insert(1, TOOLS)
import cl268_train_womd as D  # noqa: E402
import cl254_core as K        # noqa: E402
import cl247_core as Z        # noqa: E402

TEST_ROOT = os.environ['CL268_TEST_ROOT']
BOUND = {'cl254_train.py': '3a64d931162a7516dc5fbe8b340863501ee5ac13b2cc2335d3785e27376b6cf3',
         'cl254_core.py': 'e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0',
         'cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
         'cl243_core.py': '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
         'cl244_core.py': '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
         'cl247_core.py': '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db'}
TOOLS_SHA = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
SYSTEMS = (1, 2, 3)
A, M = 8, 6                                                    # synthetic objects / polylines per record

# ------------------------------------------------------------------------------------------------ log whitelist (test 4)
LOG_FIELDS = {'ev': str, 'stage': str, 'root_index': int, 'root_id': str, 'records': int, 'h_count': int, 'ego_records': int,
              'scenarios': int, 'scen_ego0': int, 'scen_ego1': int, 'scen_no_h5': int, 'seconds': float, 'ego': int,
              'fail_future30': int, 'fail_hist1920': int, 'fail_both': int, 'cv_none': int, 'included': int, 'seed': int,
              'n': int, 'pass': bool, 'code': str, 'rc': int, 'category': str, 'device': str, 'gpu_free_gib': float,
              'config': int}
LOG_STR = {'ev': r'start|inventory_root|inventory_done|run_root|gate_repeat|gate_path|run_done|stop|exit|warning|gpu|ckpt',
           'stage': r'inventory|run|ckptcheck', 'root_id': r'training-\d{5}', 'code': r'E\d{3}', 'category': r'[A-Za-z]+',
           'device': r'cuda:\d'}


def line_ok(line):
    try:
        d = json.loads(line)
    except ValueError:
        return False
    if not isinstance(d, dict) or 'ev' not in d:
        return False
    for k, v in d.items():
        t = LOG_FIELDS.get(k)
        if t is None or type(v) is not t:
            return False
        if t is str and not re.fullmatch(LOG_STR[k], v):
            return False
    return True


class FakeModel:
    """Deterministic numpy stand-in; record j's outputs use only record j's own history row."""

    def __init__(self, seed):
        self.seed = int(seed)
        self.identity = {'fake': True, 'seed': self.seed, 'epoch_completed': 100}

    def forward(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        b = len(obj_trajs)
        t = 0.1 * np.arange(1, 61, dtype=np.float32)
        traj = np.zeros((b, 6, 60, 5), dtype=np.float32)
        probs = np.zeros((b, 6), dtype=np.float32)
        for j in range(b):
            row = np.asarray(obj_trajs[j][int(track_index[j])], dtype=np.float32)
            v = float(np.hypot(row[20, 35], row[20, 36]))
            h = int(abs(float(row[15, 0])) * 1000.0)
            for k in range(6):
                traj[j, k, :, 0] = (v + 0.3 * (k - 2) + 0.01 * (self.seed % 7)) * t
                traj[j, k, :, 1] = 0.05 * (k - 3) * t + 0.001 * self.seed
                probs[j, k] = 1.0 + ((h + 3 * k + self.seed) % 6)
            probs[j] /= probs[j].sum()
        return traj, probs


# ------------------------------------------------------------------------------------------------ synthetic data
def write_record(g, rng, coid, sid, ti, v, a, hist_bad=False, fut_bad=False, as_bytes=False):
    tau = 0.1 * (np.arange(21) - 20)
    ot = rng.normal(0, 5, size=(A, 21, 39)).astype(np.float32)
    ot[ti, :, 0] = v * tau + 0.5 * a * tau ** 2
    ot[ti, :, 1] = 0.01 * tau
    ot[ti, :, 32] = 0.1 * np.arange(21)
    ot[ti, 20, 35], ot[ti, 20, 36] = v, 0.0
    om = np.ones((A, 21), dtype=bool)
    if hist_bad:
        om[ti, 19] = False
    tf = 0.1 * np.arange(1, 61)
    gt = np.zeros((60, 4), dtype=np.float32)
    gt[:, 0] = v * tf + 0.5 * a * tf ** 2 + rng.normal(0, 0.05, size=60)
    gt[:, 1] = rng.normal(0, 0.05, size=60)
    gm = np.ones(60, dtype=np.float32)
    if fut_bad:
        gm[7] = 0
    g['obj_trajs'] = ot
    g['obj_trajs_mask'] = om
    g['map_polylines'] = rng.normal(0, 1, size=(M, 20, 29)).astype(np.float32)
    g['map_polylines_mask'] = np.ones((M, 20), dtype=bool)
    g['track_index_to_predict'] = np.int64(ti)
    if as_bytes:
        g['center_objects_id'] = np.array([coid.encode('utf-8')])
        g['scenario_id'] = np.array([sid.encode('utf-8')])
    else:
        g['center_objects_id'] = coid
        g['scenario_id'] = sid
    g['center_gt_trajs'] = gt
    g['center_gt_trajs_mask'] = gm


def build(base, roots, seed=7):
    """roots: {root_id: [scenario dict(sid, sdc, recs=[dict(coid, **flags)])]}.  Groups are created in a shuffled
    order (so name order != address order).  Returns (driver config path, {root_id: creation-ordered group names})."""
    import h5py
    rng = np.random.default_rng(seed)
    os.makedirs(base)
    train_roots, created = [], {}
    for root_id, scen in roots.items():
        h5_dir = os.path.join(base, 'cache', root_id)
        idd = os.path.join(base, 'converted', D.SHARD_RE.fullmatch(root_id).group(1))
        os.makedirs(h5_dir); os.makedirs(idd)
        recs = [(s['sid'], r) for s in scen for r in s['recs']]
        names = ['r%04d_%s_%s' % (i, sid, r['coid']) for i, (sid, r) in enumerate(recs)]
        perm = rng.permutation(len(recs))
        created[root_id] = []
        with h5py.File(os.path.join(h5_dir, '0.h5'), 'w') as f:
            for i in perm:
                sid, r = recs[int(i)]
                fl = {k: v for k, v in r.items() if k != 'coid'}
                write_record(f.create_group(names[int(i)]), rng, r['coid'], sid, int(rng.integers(0, 3)),
                             float(rng.choice([0.0, 0.2, 2.0, 8.0, 14.0])), float(rng.normal(0, 0.8)), **fl)
                created[root_id].append(names[int(i)])
        with open(os.path.join(idd, 'raw_identity.jsonl'), 'w', encoding='utf-8') as f:
            for s in scen:
                f.write(json.dumps({'scenario_id': s['sid'], 'sdc_id': s['sdc'], 'converted_file': '/x/%s.pkl' % s['sid'],
                                    'track_ids': [s['sdc'], 'z']}) + '\n')
        train_roots.append({'root_id': root_id, 'artifact_sha256': '0' * 64, 'h_count': len(recs), 'h5_dir': h5_dir,
                            'max_data_num': len(recs), 'starting_frame': 0})
    fields = {'train_roots': {'value': train_roots}, 'unitraj_root': {'value': '/none'},
              'bound_source_sha256': {'value': {}}, 'bound_import_sha256': {'value': {}}}
    tcs = []
    for s in SYSTEMS:
        p = os.path.join(base, 'train_config_%d.json' % s)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump({'fields': fields}, f)
        tcs.append({'path': p, 'sha256': D.sha256_file(p)})
    cfg = {'train_configs': tcs, 'n_roots': len(roots), 'h_count_total': sum(r['h_count'] for r in train_roots),
           'identity_root': os.path.join(base, 'converted'), 'tools_dir': TOOLS, 'tools_sha256': TOOLS_SHA,
           'bound_code_sha256': BOUND, 'min_free_bytes': 0, 'batch_size': 128, 'fake_model': 'test_cl268:FakeModel',
           'seeds': [{'system': s} for s in SYSTEMS]}
    cp = os.path.join(base, 'config.json')
    with open(cp, 'w', encoding='utf-8') as f:
        json.dump(cfg, f)
    return cp, created


def main_roots():
    roots = {}
    for root_id, n in (('training-00010', 200), ('training-00002', 180), ('training-00001', 160)):
        scen = []
        for j in range(n):
            sid = '%s_s%03d' % (root_id[-2:], j)
            recs = [dict(coid='e%d' % j, fut_bad=(j % 11 == 0), hist_bad=(j % 13 == 0))]
            recs += [dict(coid='o%d_%d' % (j, q)) for q in range(1 + j % 2)]
            scen.append({'sid': sid, 'sdc': 'e%d' % j, 'recs': recs})
        scen.append({'sid': '%s_nohits' % root_id[-2:], 'sdc': 'zz', 'recs': []})
        scen.append({'sid': '%s_noego' % root_id[-2:], 'sdc': 'zz', 'recs': [dict(coid='o_only')]})
        roots[root_id] = scen
    return roots


def addr_order(cfg, root_id):
    """Independent expectation of the row order inside a root: link address ascending, ties by h5py listing order."""
    import h5py
    ent = [r for r in json.load(open(cfg['train_configs'][0]['path'], encoding='utf-8'))['fields']['train_roots']['value']
           if r['root_id'] == root_id][0]
    with h5py.File(os.path.join(ent['h5_dir'], '0.h5'), 'r') as f:
        names = list(f)
        return [nm for _, _, nm in sorted((f.id.links.get_info(nm.encode('utf-8')).u, k, nm) for k, nm in enumerate(names))]


def run_cli(args, extra=None):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    cmd = [sys.executable] + (['-c', extra] if extra else [os.path.join(HERE, 'cl268_train_womd.py')]) + args
    p = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=HERE)
    return p.returncode, p.stdout, p.stderr


def full(cp, out):
    rc1, o1, e1 = run_cli(['inventory', '--config', cp, '--out', os.path.join(out, 'inventory')])
    rc2, o2, e2 = run_cli(['run', '--config', cp, '--index', os.path.join(out, 'inventory'), '--out', out])
    return (rc1, rc2), o1 + o2, e1 + e2


class CL268Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='t_', dir=TEST_ROOT)
        cls.cp, cls.created = build(os.path.join(cls.tmp, 'main'), main_roots())
        cls.out = [os.path.join(cls.tmp, 'out%d' % k) for k in (1, 2)]
        for o in cls.out:
            os.makedirs(o)
        cls.res = [full(cls.cp, o) for o in cls.out]
        with open(cls.cp, encoding='utf-8') as f:
            cls.cfg = json.load(f)

    # 1 ----------------------------------------------------------------------------------------------------------------
    def test_1_ego_identification(self):
        roots = {'training-00005': [
            {'sid': 'sA', 'sdc': '101', 'recs': [dict(coid='101'), dict(coid='102')]},             # equal / not equal
            {'sid': 'sB', 'sdc': '201', 'recs': [dict(coid='201', as_bytes=True), dict(coid='9', as_bytes=True)]},
            {'sid': 'sC', 'sdc': '301', 'recs': [dict(coid='302')]},                               # no ego record
            {'sid': 'sD', 'sdc': '401', 'recs': []}]}                                              # listed, no H5 record
        cp, created = build(os.path.join(self.tmp, 'ego'), roots, seed=3)
        with open(cp, encoding='utf-8') as f:
            cfg = json.load(f)
        out = os.path.join(self.tmp, 'ego_inv')
        self.assertEqual(D.inventory(cfg, out), 0)
        with open(os.path.join(out, 'INVENTORY.json'), encoding='utf-8') as f:
            r = json.load(f)['roots'][0]
        self.assertEqual((r['records'], r['ego_records'], r['scenarios'], r['scen_ego0'], r['scen_ego1'], r['scen_no_h5']),
                         (5, 2, 4, 2, 2, 1))
        with open(D.index_path(out, 0), encoding='utf-8') as f:
            groups = [ln.split(',')[0] for ln in f.read().splitlines()[1:]]
        self.assertEqual(groups, [g for g in addr_order(cfg, 'training-00005') if g.endswith(('_sA_101', '_sB_201'))])
        roots2 = {'training-00006': [{'sid': 'sE', 'sdc': '7', 'recs': [dict(coid='7'), dict(coid='7', as_bytes=True)]}]}
        cp2, _ = build(os.path.join(self.tmp, 'ego2'), roots2, seed=4)
        with open(cp2, encoding='utf-8') as f:
            cfg2 = json.load(f)
        with self.assertRaises(D.Stop) as cm:
            D.inventory(cfg2, os.path.join(self.tmp, 'ego2_inv'))
        self.assertEqual(cm.exception.code, 'E106')

    # 2 ----------------------------------------------------------------------------------------------------------------
    def test_2_condition_counts(self):
        self.assertEqual(self.res[0][0], (0, 0), self.res[0][2])
        with open(os.path.join(self.out[0], 'open', 'INVENTORY.json'), encoding='utf-8') as f:
            inv = json.load(f)
        want = []
        for root_id in sorted(main_roots()):
            n = len([s for s in main_roots()[root_id] if s['recs'] and s['sdc'] != 'zz'])
            fut = [j % 11 == 0 for j in range(n)]
            hist = [j % 13 == 0 for j in range(n)]
            want.append({'ego': n, 'fail_future30': sum(fut), 'fail_hist1920': sum(hist),
                         'fail_both': sum(a and b for a, b in zip(fut, hist)), 'cv_none': 0,
                         'included': sum(not (a or b) for a, b in zip(fut, hist))})
        got = [{k: r[k] for k in want[0]} for r in inv['roots']]
        self.assertEqual(got, want)
        self.assertEqual([r['root_id'] for r in inv['roots']], ['training-00001', 'training-00002', 'training-00010'])

    # 3 ----------------------------------------------------------------------------------------------------------------
    def test_3_sealed_quantities(self):
        import h5py
        rec = np.load(os.path.join(self.out[0], 'sealed', 'RECORDS.npz'))
        roots = D.roots_of(self.cfg, D.load_train_configs(self.cfg)[1])
        ys, cvs, items = [], [], []
        for ri, g in zip(rec['root_index'], rec['group']):
            with h5py.File(roots[int(ri)]['h5'], 'r') as f:
                gg = f[str(g)]
                ti = int(np.asarray(gg['track_index_to_predict'][()]).reshape(()))
                ot, om = gg['obj_trajs'][()], gg['obj_trajs_mask'][()]
                ys.append(np.asarray(gg['center_gt_trajs'][()], dtype=np.float64)[:30, :2])
                cvs.append(Z.cv_pred(np.asarray(ot[ti], dtype=np.float64)[:, 0:2], om[ti]))
                items.append((ot, om, gg['map_polylines'][()], gg['map_polylines_mask'][()], ti))
        y = np.stack(ys)
        self.assertTrue(np.array_equal(rec['u'], y - np.stack(cvs)))
        for s in SYSTEMS:
            outs = [FakeModel(s).forward(it[0][None], it[1][None], it[2][None], it[3][None], np.array([it[4]])) for it in items]
            mq = K.model_quantities(np.concatenate([o[0] for o in outs]), np.concatenate([o[1] for o in outs]), y)
            self.assertTrue(np.array_equal(rec['e_%d' % s], mq['e']))
            self.assertTrue(np.array_equal(rec['e_mix_%d' % s], mq['e_mix']))
            self.assertTrue(np.array_equal(rec['ade_%d' % s], mq['ade']))

    # 4 ----------------------------------------------------------------------------------------------------------------
    def test_4_log_whitelist(self):
        rcs, out, err = self.res[0]
        self.assertEqual(rcs, (0, 0))
        self.assertEqual(out, '')
        bad = [ln for ln in err.splitlines() if not line_ok(ln)]
        self.assertEqual(bad, [])
        fo = os.path.join(self.tmp, 'fault')
        os.makedirs(fo)
        boom = ("import sys; sys.path.insert(0, %r); import cl268_train_womd as D\n"
                "def boom(*a, **k):\n    raise ValueError('SECRET 0.123456789 %%r' %% (a[2][0, 0, 0],))\n"
                "D.K.model_quantities = boom\nsys.exit(D.main(sys.argv[1:]))\n") % HERE
        rc, o, e = run_cli(['run', '--config', self.cp, '--index', os.path.join(self.out[0], 'inventory'), '--out', fo], extra=boom)
        self.assertEqual(rc, 4)
        self.assertEqual(o, '')
        lines = e.splitlines()
        self.assertEqual([ln for ln in lines if not line_ok(ln)], [])
        stops = [json.loads(ln) for ln in lines if json.loads(ln)['ev'] == 'stop']
        self.assertEqual(stops, [{'ev': 'stop', 'code': 'E301'}])
        self.assertNotIn('SECRET', e)
        self.assertNotIn('Traceback', e)
        self.assertFalse(os.path.exists(os.path.join(fo, 'sealed')))

    # 5 ----------------------------------------------------------------------------------------------------------------
    def test_5_row_order(self):
        p1, p2 = (os.path.join(o, 'sealed', 'RECORDS.npz') for o in self.out)
        with open(p1, 'rb') as f1, open(p2, 'rb') as f2:
            self.assertEqual(f1.read(), f2.read())
        rec = np.load(p1)
        ri = rec['root_index']
        self.assertTrue(np.all(np.diff(ri) >= 0))
        id_order = sorted(main_roots())
        for k, root_id in enumerate(id_order):
            got = [str(g) for g in rec['group'][ri == k]]
            self.assertEqual(got, [g for g in addr_order(self.cfg, root_id) if g in set(got)])
        n = len(ri)
        shapes = {k: list(rec[k].shape) for k in rec.files}
        want = {'root_index': [n], 'group': [n], 'v0': [n], 'a0': [n], 'a0_tier': [n], 'tier_p3': [n], 'u': [n, 30, 2]}
        for s in SYSTEMS:
            want.update({'e_%d' % s: [n, 30, 2], 'e_mix_%d' % s: [n, 30, 2], 'ade_%d' % s: [n]})
        self.assertEqual(shapes, want)
        self.assertGreater(n, D.GATE_N)
        with open(os.path.join(TEST_ROOT, 'DRYRUN_SUMMARY.json'), 'w', encoding='utf-8') as f:
            json.dump({'records': int(n), 'shapes': shapes, 'dtypes': {k: str(rec[k].dtype) for k in rec.files},
                       'root_index_nondecreasing': True, 'address_order_within_root': True, 'byte_identical_two_runs': True,
                       'records_npz_sha256': D.sha256_file(p1), 'systems': list(SYSTEMS)}, f, indent=1, sort_keys=True)


if __name__ == '__main__':
    unittest.main(verbosity=2)
