"""CL189 local synthetic tests for wrap_cl168.py and wrap_cl176.py (the four dispatch tests on synthetic data, plus the
read_t3 equivalence / diff requirement and the M_MM triple consistency of supplement 01).

CL168 synthetic data: the hand-computed 6-window pair of CL168's own tests (tests/test_cl168_cross.py, efddcf09...).
CL176 synthetic data: the end-to-end builder of CL176's own tests (tests/test_cl176.py, 62cd8118...).
"""
import csv
import hashlib
import json
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.abspath(os.path.join(HERE, '..'))
T5 = os.path.abspath(os.path.join(TASK, '..'))
sys.path.insert(0, os.environ.get('CL189_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')))
sys.path.insert(0, TASK)
import cl189_compare as C                                  # noqa: E402
import wrap_cl168 as W168                                  # noqa: E402
import wrap_cl176 as W176                                  # noqa: E402

CL168_DIR = os.environ.get('CL189_CL168_DIR', os.path.join(T5, 'cl168_cross_seed_s2_s3'))
CL176_DIR = os.environ.get('CL189_CL176_DIR', os.path.join(T5, 'cl176_cross_seed_additivity'))
SI = os.environ.get('CL189_STAT_INFERENCE',
                    r'D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py')
SI176 = os.environ.get('CL189_STAT_INFERENCE_CL176')       # bands in the CL176 synthetic run only where set (241)


def _import_from(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


os.environ.setdefault('CL168_STAT_INFERENCE', SI)
T168 = _import_from(os.path.join(CL168_DIR, 'tests', 'test_cl168_cross.py'), 't168_fixture')
os.environ.setdefault('CL176_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools'))
T176 = _import_from(os.path.join(CL176_DIR, 'tests', 'test_cl176.py'), 't176_fixture')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def write_sums(path, entries):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        for name, p in entries:
            f.write('%s  %s\n' % (sha(p), name))


def write_t1b1(path, H, Hdel):
    cols = ['table', 'item', 'metric', 'stratum', 'stat', 'value', 'band_low', 'band_high', 'band_status', 'band_se',
            'band_q', 'n_windows', 'n_days', 'n_na_windows', 'n_na_days', 'note']
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(cols)
        w.writerow([1, 'H (oracle headroom)', 'Top-1 ADE', 'all', 'day-equal mean', repr(H)] + [''] * 10)
        w.writerow([1, 'H^del (policy-legal deletion oracle)', 'Top-1 ADE', 'all', 'day-equal mean', repr(Hdel)] + [''] * 10)


def kv(argv):
    return dict(zip(argv[0::2], argv[1::2]))


# ------------------------------------------------------------------------------------------------ CL168
class CL168Wrapper(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d, reg, argv = T168.setup_dir()
        cls.a = kv(argv)
        d = cls.d
        # original, called directly with the synthetic SHAs / targets (the "original delivery" of this synthetic pair)
        cls.orig = os.path.join(d, 'orig')
        rc = T168.X.main(argv[:-1] + [cls.orig], reg, T168.RECON_SYN)
        assert rc == 0
        write_t1b1(os.path.join(d, 't1b1_s.csv'), 4.5, 1.625)
        write_t1b1(os.path.join(d, 't1b1_t.csv'), 4.5, 1.5)
        names = {'actions_s': 'syn/actions_s.csv', 'windows_s': 'syn/windows_s.csv', 'actions_t': 'syn/actions_t.csv',
                 'windows_t': 'syn/windows_t.csv'}
        cls.sums = os.path.join(d, 'SUMS.txt')
        write_sums(cls.sums, [(names['windows_s'], cls.a['--windows-s']), (names['actions_t'], cls.a['--actions-t']),
                              (names['windows_t'], cls.a['--windows-t'])])
        # actions_s through a JSON record checked against a second list (the CL169 route of supplement 01, item 1)
        rec = os.path.join(d, 'record.json')
        json.dump({'seed_values': {'registered': {'actions': sha(cls.a['--actions-s'])}}}, open(rec, 'w', encoding='utf-8'))
        cls.sums_rec = os.path.join(d, 'SUMS_REC.txt')
        write_sums(cls.sums_rec, [('syn/record.json', rec)])
        cls.spec = {'s': ('json::%s::seed_values.registered.actions::%s::syn/record.json' % (rec, cls.sums_rec),
                          'list::%s::%s' % (cls.sums, names['windows_s'])),
                    't': ('list::%s::%s' % (cls.sums, names['actions_t']), 'list::%s::%s' % (cls.sums, names['windows_t']))}
        cls.city = cls.a['--city-csv']
        cls.reg = reg

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.d, ignore_errors=True)

    def w168(self, argv):
        # the synthetic fixture's own city table replaces the registered one (common value, not seed-specific)
        return W168.main(argv, _test_common={'city_csv': sha(self.city)})

    def wargv(self, tag, first='s', m='3.2495481599264366', t1b1_first=None):
        second = 't' if first == 's' else 's'
        seed = {'s': '20261007', 't': '20261008'}
        a = self.a
        return ['--cl168', os.path.join(CL168_DIR, 'cl168_cross.py'), '--seed-a', seed[first], '--seed-b', seed[second],
                '--actions-a', a['--actions-%s' % first], '--windows-a', a['--windows-%s' % first],
                '--actions-b', a['--actions-%s' % second], '--windows-b', a['--windows-%s' % second],
                '--expect-actions-a', self.spec[first][0], '--expect-windows-a', self.spec[first][1],
                '--expect-actions-b', self.spec[second][0], '--expect-windows-b', self.spec[second][1],
                '--t1b1-a', t1b1_first or os.path.join(self.d, 't1b1_%s.csv' % first),
                '--t1b1-b', os.path.join(self.d, 't1b1_%s.csv' % second), '--m-mm', m,
                '--cl152', a['--cl152'], '--stat-inference', a['--stat-inference'], '--city-csv', self.city,
                '--scorer-dir', a['--scorer-dir'], '--staging', os.path.join(self.d, tag + '_stage'),
                '--out', os.path.join(self.d, tag + '_out')]

    def test_1_replay(self):
        self.assertEqual(self.w168(self.wargv('replay')), 0)
        res = C.replay(self.orig, os.path.join(self.d, 'replay_out'))
        self.assertTrue(res['ok'], json.dumps(res, indent=1, default=str))
        v = json.load(open(os.path.join(self.d, 'replay_out', 'WRAPPER_VALUES.json'), encoding='utf-8'))
        self.assertEqual(v['replaced']['REGISTERED']['actions_s']['source']['kind'], 'json')
        self.assertTrue(v['m_consistency']['equal'])

    def test_2_wrong_target(self):
        bad = os.path.join(self.d, 't1b1_s_bad.csv')
        write_t1b1(bad, 4.5000001, 1.625)
        rc = self.w168(self.wargv('bad', t1b1_first=bad))
        self.assertNotEqual(rc, 0)
        out = os.path.join(self.d, 'bad_out')
        self.assertTrue(not os.path.exists(out) or os.listdir(out) == [])
        self.assertTrue(os.path.exists(os.path.join(self.d, 'bad_stage', 'RUN_CHECKS.json')))   # staging kept

    def test_3_role_swap(self):
        self.assertEqual(self.w168(self.wargv('swap', first='t')), 0)
        res = C.swap_cl168(self.orig, os.path.join(self.d, 'swap_out'))
        self.assertTrue(res['ok'], json.dumps(res, indent=1, default=str))

    def test_m_mm_triple(self):
        self.assertEqual(self.w168(self.wargv('m5', m='5.0')), 0)
        rows = list(csv.DictReader(open(os.path.join(self.d, 'm5_out', 'T4_supplement_posthoc.csv'), encoding='utf-8')))
        st = {r['item'].split(' (')[0]: r['value'] for r in rows if r['direction'] == '20261007 -> 20261008'
              and r['item'].startswith('2: transfer gain class')}
        self.assertEqual((st['2: transfer gain class >m'], st['2: transfer gain class within'],
                          st['2: transfer gain class <-m']), ('1', '2', '0'))     # g = 14, -4, 1 with m = 5
        self.assertTrue(all('m = 5.0;' in r['item'] for r in rows if r['item'].startswith('2: transfer gain class')))
        rc = json.load(open(os.path.join(self.d, 'm5_out', 'RUN_CHECKS.json'), encoding='utf-8'))
        self.assertEqual(rc['checks']['m_mm'], 5.0)

    def test_bad_record_sha_stops(self):
        argv = self.wargv('badrec')
        i = argv.index('--expect-actions-a') + 1
        argv[i] = argv[i].replace('syn/record.json', 'syn/nothere.json')
        self.assertEqual(self.w168(argv), 7)
        self.assertFalse(os.path.exists(os.path.join(self.d, 'badrec_out')))


# ------------------------------------------------------------------------------------------------ CL176
class CL176Wrapper(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        X = T176.X
        rng = np.random.default_rng(6)
        Ls = [0, 1, 2, 5, 12, 30, 60, 3, 2, 27]
        D2s = [rng.normal(size=(T176.K, L)) * 20 for L in Ls]
        D3s = [d * 0.5 + rng.normal(size=d.shape) * 10 for d in D2s]
        (rows, _), (st2, st3, w2s, w3s, b7) = T176.pair_rows(D2s, D3s)
        cls.d = d = tempfile.mkdtemp(prefix='cl189_176_')
        P = {}
        for s, st, ws in (('2', st2, w2s), ('3', st3, w3s)):
            P['store_' + s] = p = os.path.join(d, 'store_%s.npz' % s)
            np.savez(p, header_json=np.frombuffer(b'{}', dtype=np.uint8),
                     window_ids_json=np.frombuffer(json.dumps([w['window_id'] for w in ws]).encode(), dtype=np.uint8), **st)
            P['windows_' + s] = p = os.path.join(d, 'wt_%s.csv' % s)
            with open(p, 'w', newline='', encoding='utf-8') as f:
                w = csv.DictWriter(f, fieldnames=list(ws[0].keys()))
                w.writeheader()
                w.writerows(ws)
            P['b7_' + s] = p = os.path.join(d, 'b7_%s.csv' % s)
            with open(p, 'w', newline='', encoding='utf-8') as f:
                f.write('window_id,metric,R2\n')
                for wid, r2 in b7[s].items():
                    f.write('%s,top1,%s\n' % (wid, r2))

        def agg3(field):
            days = {}
            for r in rows:
                days.setdefault(r['vehicle_day'], {}).setdefault(r['recording_id'], []).append(r[field])
            import math
            return math.fsum(math.fsum(math.fsum(v) / len(v) for v in dd.values()) / len(dd) for dd in days.values()) / len(days)
        tg = {dn: agg3('total_' + dn) for dn, _, _ in X.DIRS}
        same = sum(r['same_a'] for r in rows if r['L_w'] >= 1)
        P['cl168_t3'] = p = os.path.join(d, 't3.csv')
        with open(p, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['table', 'item', 'direction', 'stat', 'value'])
            w.writerow([3, 'oracle-action transfer: x', '20261007 -> 20261008', 'day-equal mean', repr(tg['23'])])
            w.writerow([3, 'H-bar of the destination seed', '20261007 -> 20261008', 'day-equal mean', repr(tg['33'])])
            w.writerow([3, 'oracle-action transfer: x', '20261008 -> 20261007', 'day-equal mean', repr(tg['32'])])
            w.writerow([3, 'H-bar of the destination seed', '20261008 -> 20261007', 'day-equal mean', repr(tg['22'])])
        cls.t4 = os.path.join(d, 't4.csv')
        with open(cls.t4, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['table', 'item', 'direction', 'stat', 'value'])
            w.writerow([4, W176.SAME_ITEM, 'both', 'windows', same])
        write_t1b1(os.path.join(d, 't1b1_2.csv'), tg['22'], 0.0)
        write_t1b1(os.path.join(d, 't1b1_3.csv'), tg['33'], 0.0)
        cls.sums = os.path.join(d, 'SUMS.txt')
        write_sums(cls.sums, [('syn/' + os.path.basename(v), v) for v in P.values()])
        cls.P, cls.tg, cls.same = P, tg, same
        reg = {k: None for k in X.REGISTERED}
        reg.update(cl172_analysis=X.REGISTERED['cl172_analysis'], cl172_sampler=X.REGISTERED['cl172_sampler'],
                   cl152_desc=X.REGISTERED['cl152_desc'], stat_inference=X.REGISTERED['stat_inference'])
        cls.city = os.path.join(d, 'city.json')
        cities = ('boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证')
        json.dump({'d%d' % k: cities[k % 5] for k in range(7)}, open(cls.city, 'w', encoding='utf-8'), ensure_ascii=False)
        cls.common = ['--cl172-analysis', T176.CL172, '--cl152', T176.CL152, '--scorer-dir', T176.SCORER]
        if SI176:
            cls.common += ['--stat-inference', SI176, '--city-json', cls.city]
        argv = cls.common + sum([['--' + k.replace('_', '-'), v] for k, v in P.items()], [])
        cls.orig = os.path.join(d, 'orig')
        assert X.main(argv + ['--out', cls.orig], registered=reg, targets=tg, same_target=same) == 0

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.d, ignore_errors=True)

    def wargv(self, tag, first='2', t4=None):
        second = '3' if first == '2' else '2'
        seed = {'2': '20261007', '3': '20261008'}
        P, s = self.P, lambda k: 'list::%s::syn/%s' % (self.sums, os.path.basename(self.P[k]))
        argv = ['--cl176', os.path.join(CL176_DIR, 'cl176_cross.py'), '--seed-a', seed[first], '--seed-b', seed[second]]
        argv += self.common[:]
        for role, sd in (('a', first), ('b', second)):
            for k in ('store', 'windows', 'b7'):
                argv += ['--%s-%s' % (k, role), P['%s_%s' % (k, sd)], '--expect-%s-%s' % (k, role), s('%s_%s' % (k, sd))]
        argv += ['--cl168-t3', P['cl168_t3'], '--expect-cl168-t3', s('cl168_t3'), '--cl168-t4', t4 or self.t4,
                 '--t1b1-a', os.path.join(self.d, 't1b1_%s.csv' % first), '--t1b1-b', os.path.join(self.d, 't1b1_%s.csv' % second),
                 '--staging', os.path.join(self.d, tag + '_stage'), '--out', os.path.join(self.d, tag + '_out')]
        return argv

    def test_1_replay(self):
        self.assertEqual(W176.main(self.wargv('replay')), 0)
        res = C.replay(self.orig, os.path.join(self.d, 'replay_out'))
        self.assertTrue(res['ok'], json.dumps(res, indent=1, default=str))
        self.assertTrue(all(r['byte_identical'] for r in res['files'].values()))
        v = json.load(open(os.path.join(self.d, 'replay_out', 'WRAPPER_VALUES.json'), encoding='utf-8'))
        self.assertEqual(sorted(v['role_map'].values()), ['20261007', '20261008'])

    def test_2_wrong_target(self):
        bad = os.path.join(self.d, 't4_bad.csv')
        with open(bad, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['table', 'item', 'direction', 'stat', 'value'])
            w.writerow([4, W176.SAME_ITEM, 'both', 'windows', self.same + 1])
        self.assertNotEqual(W176.main(self.wargv('bad', t4=bad)), 0)
        out = os.path.join(self.d, 'bad_out')
        self.assertTrue(not os.path.exists(out) or os.listdir(out) == [])

    def test_4_role_swap(self):
        self.assertEqual(W176.main(self.wargv('swap', first='3')), 0)
        res = C.swap_cl176(self.orig, os.path.join(self.d, 'swap_out'))
        self.assertTrue(res['ok'], json.dumps(res, indent=1, default=str))

    def test_read_t3_equivalence_and_diff(self):
        Y = W176.load_original(os.path.join(CL176_DIR, 'cl176_cross.py'))
        orig = Y.read_t3(self.P['cl168_t3'])
        Y.SEED = {'2': '20261007', '3': '20261008'}
        self.assertEqual(W176.bind_read_t3(Y)(self.P['cl168_t3']), orig)
        diff = [l for l in W176.read_t3_diff(Y.read_t3) if l[:1] in '+-' and l[:3] not in ('---', '+++')]
        self.assertEqual(len(diff), 2, diff)
        self.assertTrue(diff[0].strip().startswith("-        key = {'20261007 -> 20261008'".strip()))
        self.assertTrue(diff[1].strip().startswith("+        key = {'%s -> %s' % (SEED['2'], SEED['3'])".strip()))


if __name__ == '__main__':
    unittest.main()
