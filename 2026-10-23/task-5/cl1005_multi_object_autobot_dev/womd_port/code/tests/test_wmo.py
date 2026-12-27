"""Synthetic tests of the WOMD multi-object port (no real label, no model).  Linux, reader packages on PYTHONPATH.
Run from code/: python -B -m unittest -v tests.test_wmo"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)
import wmo_common as U  # noqa: E402
import wmo_gate as G  # noqa: E402
from wmo_pool import ForwardPool, PoolStop  # noqa: E402

FAKE = textwrap.dedent('''
    import json, os, sys, time
    sys.path.insert(0, %r)
    import numpy as np
    from wmo_child import read_frame, write_frame
    mode, arg, mark = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    fin, fout = sys.stdin.buffer, sys.stdout.buffer
    write_frame(fout, {'ready': True, 'identities': {'1': {'checkpoint_sha256': 'x', 'device': mode}}, 'load_seconds': 0})
    n = 0
    while True:
        q, _ = read_frame(fin)
        if q is None or q.get('stop'):
            break
        if mode in ('crash', 'hang', 'cut') and n >= arg and not (mark != '-' and os.path.exists(mark)):
            if mark != '-':
                open(mark, 'x').close()
            if mode == 'hang':
                time.sleep(60)
            if mode == 'cut':
                b = json.dumps({'id': q['id'], 'pos': q['pos'], 'seeds': {}, 'nbytes': 100}).encode()
                fout.write(len(b).to_bytes(8, 'little') + b + b'abc'); fout.flush()
            os._exit(17)
        raw = b''; cnt = {}
        for s, ks in q['seeds'].items():
            v = np.array([q['pos'] * 1000 + sum(k[0]) + sum(10 * o + i for o, i in k[1]) for k in ks], np.float32)
            raw += np.broadcast_to(v[:, None, None, None], (len(ks), 6, 30, 2)).astype(np.float32).tobytes()
            raw += np.broadcast_to(v[:, None], (len(ks), 6)).astype(np.float32).tobytes()
            cnt[s] = len(ks)
        write_frame(fout, {'id': q['id'], 'pos': q['pos'], 'seeds': cnt, 'nbytes': len(raw)}, raw)
        n += 1
''')


class PoolTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.fake = os.path.join(self.t, 'fake.py')
        with open(self.fake, 'w') as f:
            f.write(FAKE % CODE)

    def cmd(self, mode='ok', arg=0, mark='-'):
        return [sys.executable, '-B', self.fake, mode, str(arg), mark if mark == '-' else os.path.join(self.t, mark)]

    def go(self, cmds, n=40, **kw):
        ev, got = [], []
        p = ForwardPool(cmds, os.path.join(self.t, 'err'), backoff=0.0, on_event=lambda nm, **k: ev.append(nm), **kw)
        jobs = [('t%d' % i, i, {1: [((2, 5), ()), ((), ((3, i), (7, 1)))], 2: ([((), ((1, 1),))] if i % 3 == 0 else [])}) for i in range(n)]
        try:
            p.run(iter(jobs), lambda tag, pos, res: got.append((tag, pos, {s: float(v[0][-1, 0, 0, 0]) for s, v in res.items()})))
        finally:
            p.close()
        want = [('t%d' % i, i, dict({'1': i * 1000.0 + 30 + i + 71}, **({'2': i * 1000.0 + 11} if i % 3 == 0 else {}))) for i in range(n)]
        return p, ev, got, want

    def test_clean(self):
        p, ev, got, want = self.go([self.cmd()])
        self.assertEqual(got, want)
        self.assertEqual((p.failures, p.items), (0, 94))

    def test_crash_hang_and_cut_are_retried_exactly_once_each(self):
        for mode, kw in (('crash', {}), ('hang', {'reply_timeout': 1.5}), ('cut', {})):
            p, ev, got, want = self.go([self.cmd(mode, 13, 'm_' + mode)], **kw)
            self.assertEqual(got, want, mode)                    # every job once, in order, none lost, none doubled
            self.assertEqual(p.failures, 1, mode)

    def test_fallback_command_then_stop(self):
        p, ev, got, want = self.go([self.cmd('crash', 5), self.cmd()], max_restarts=1)
        self.assertEqual(got, want)
        self.assertEqual((p.at, p.failures, ev.count('next_command')), (1, 2, 1))
        with self.assertRaises(PoolStop):                        # should fail: no command survives
            self.go([self.cmd('crash', 0), self.cmd('crash', 0)], max_restarts=1)
        with self.assertRaises(PoolStop):                        # should fail: the program does not even start
            self.go([['/nonexistent/program']], max_restarts=1)

    def test_caller_errors_are_not_retried(self):
        p = ForwardPool([self.cmd()], os.path.join(self.t, 'err'), backoff=0.0)

        def bad():
            yield 'a', 1, {1: [((1,), ())]}
            raise ValueError('caller')
        with self.assertRaisesRegex(ValueError, 'caller'):
            p.run(bad(), lambda *a: None)

        def boom(*a):
            raise ValueError('deliver')
        with self.assertRaisesRegex(ValueError, 'deliver'):
            p.run(iter([('a', 1, {1: [((1,), ())]})]), boom)
        with self.assertRaisesRegex(RuntimeError, 'empty forward job'):
            p.run(iter([('a', 1, {1: []})]), lambda *a: None)
        p.close()
        self.assertEqual(p.failures, 0)


    def test_large_requests_and_replies_do_not_block(self):
        """Each request about 45 kB, each reply about 4 MB, four in flight: with the byte limit every job returns; without
        it (the v3 behaviour) both sides wait for ever, shown in a separate process that has to be ended."""
        src = textwrap.dedent('''
            import sys
            sys.path.insert(0, %r)
            from wmo_pool import ForwardPool
            p = ForwardPool([%r], %r, backoff=0.0)
            p.pipe_bytes = int(sys.argv[1])
            got = []
            p.run(((i, i, {1: [((), ((o, j), (o + 1, j + 1))) for j in range(200) for o in range(1, 14)]}) for i in range(12)), lambda t, *a: got.append(t))
            p.close()
            print(got == list(range(12)))
        ''') % (CODE, self.cmd(), os.path.join(self.t, 'err'))
        s = os.path.join(self.t, 'big.py')
        with open(s, 'w') as f:
            f.write(src)
        r = subprocess.run([sys.executable, '-B', s, '32768'], capture_output=True, text=True, timeout=120)
        self.assertEqual(r.stdout.strip(), 'True', r.stderr)
        with self.assertRaises(subprocess.TimeoutExpired):       # should fail: no byte limit
            subprocess.run([sys.executable, '-B', s, '1000000000'], capture_output=True, text=True, timeout=30)


class FreeTests(unittest.TestCase):
    def test_all_keys_and_compare(self):
        import wmo_free as F
        kind = np.array([0, 1, 1, 2, 2]); ar = {'o_slot': np.array([-1, 1, 2, 1, 2]), 'i_index': np.array([-1, -1, -1, 0, 0])}
        self.assertEqual(F.all_keys(ar, kind), [((), ()), ((1,), ()), ((2,), ()), ((), ((1, 0),)), ((), ((2, 0),))])
        rng = np.random.default_rng(1)
        t, p = rng.normal(size=(5, 6, 30, 2)).astype(np.float32), rng.random((5, 6)).astype(np.float32)
        ar.update(traj=t, probs=p, top1=np.argmax(p, 1))
        self.assertEqual(F.compare(t, p, ar), {'xy': 0.0, 'prob': 0.0, 'top1_changes': 0, 'bitwise': True})
        u = t.copy(); u[3, 2, 29, 0] += 0.0015                   # should fail: one value 1.5 mm off
        self.assertGreater(F.compare(u, p, ar)['xy'], 1e-3)
        self.assertGreater(F.compare(t, p[::-1], ar)['top1_changes'], 0)
        meta = {'n_occ': 14, 'L_w': 2}
        for nm in ('slot', 'candidate'):
            ks = F.all_keys(ar, kind)
            self.assertNotEqual(F.miswired(nm, ks, meta), ks)


class K1Tests(unittest.TestCase):
    """The k = 1 arm through the scorer of k = 2, 3, 5 against the registered S(F0) arithmetic, on random menus."""

    def state(self, flip=None):
        import wmo_core as W
        rng = np.random.default_rng(5)
        n, L = 60, 3
        st = W.SeedState.__new__(W.SeedState)
        st.n, st.flip, st.r_idx = n, flip, np.arange(0, n, 2)
        st.dev = type('D', (), {'L': np.full(n, L)})()
        kind = np.r_[0, np.ones(14, int), 2 * np.ones(14 * L, int)]
        st.Y0 = np.cumsum(rng.normal(size=(n, 30, 2)), axis=1)
        st.acts = {}
        for k in st.r_idx:
            Y = st.Y0[k] + np.cumsum(rng.normal(scale=0.02, size=(len(kind), 30, 2)), axis=1); Y[0] = st.Y0[k]
            st.acts[int(k)] = (Y, kind)
        st.Rout = np.cumsum(rng.normal(scale=0.1, size=(n, 30, 2)), axis=1)
        st.rhat = st.Rout + rng.normal(scale=0.3, size=(n, 30, 2))
        st.Gc = rng.normal(size=n) * 30
        st.lam, st.tau = np.full(n, 0.7), np.full(n, 60.0)
        return st

    def registered(self, st):
        import cl243_core as P
        import cl259_core as K9
        tot, row = st.Gc.copy(), np.full(st.n, -1)
        for k in st.r_idx:
            Y, kind = st.acts[int(k)]
            j, g = P.best_first(P.dhat(Y, 0, st.lam[k] * st.rhat[k])[kind == 2])
            if g > st.tau[k]:
                tot[k] += K9.window_realized(Y, 0, kind == 2, st.Rout[k][None])[0, j]
                row[k] = np.flatnonzero(kind == 2)[j]
        return tot, row

    def test_k1_arm(self):
        st = self.state()
        want, row = self.registered(st)
        a, ra = st.select_decision()
        b, rb, asked = st.k1_arm()
        self.assertTrue(0 < (row >= 0).sum() < len(st.r_idx))     # the sample has acting and non-acting scenes
        for x, r in ((a, ra), (b, rb)):
            self.assertTrue(np.array_equal(x, want) and np.array_equal(r, row))
        self.assertEqual(asked, 0)
        for flip in ('displacement', 'scorer'):                  # should fail: sign errors
            st = self.state(flip)
            st.select_decision()
            self.assertFalse(np.array_equal(st.k1_arm()[0], want), flip)
        st = self.state(); st.Rout = -st.Rout                    # should fail: baseline error with the wrong sign
        st.select_decision()
        self.assertFalse(np.array_equal(st.k1_arm()[0], want))


class GuardTests(unittest.TestCase):
    def test_child_guard(self):
        t = tempfile.mkdtemp()
        os.mkdir(os.path.join(t, 'labels'))
        for d, nm in ((t, 'ok.txt'), (os.path.join(t, 'labels'), 'x.txt')):
            with open(os.path.join(d, nm), 'w') as f:
                f.write('1')
        os.symlink(os.path.join(t, 'labels', 'x.txt'), os.path.join(t, 'link'))
        src = ("import sys, os; sys.path.insert(0, %r)\nfrom wmo_child import install_guard\ninstall_guard([%r])\n"
               "for p in sys.argv[1:]:\n    try:\n        open(p).read(); print('open')\n    except PermissionError: print('refused')\n") % (CODE, os.path.join(t, 'labels'))
        s = os.path.join(t, 'g.py')
        with open(s, 'w') as f:
            f.write(src)
        r = subprocess.run([sys.executable, '-B', s, t + '/ok.txt', t + '/labels/x.txt', t + '/link', t + '/labels/../labels/x.txt'], capture_output=True, text=True)
        self.assertEqual(r.stdout.split(), ['open', 'refused', 'refused', 'refused'], r.stderr)


class GateTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.root = os.path.join(self.t, 'root')
        os.makedirs(os.path.join(self.root, 'run'))
        self.ids = ['s%d' % i for i in range(6)]
        rng = np.random.default_rng(0)
        valid = np.ones((6, 30), np.int8); valid[4, 7] = 0
        self.gt = rng.normal(size=(6, 30, 2))
        p = os.path.join(self.t, 'truth.npz')
        np.savez(p, ids=np.array(self.ids), valid=valid, gt=self.gt, has_gt=np.ones(6, bool), ann_ids=np.array([], str), ann_selected=np.array([], str),
                 ann_unresolved=np.array([], np.int64))
        self.cfg = {'access_log': os.path.join(self.t, 'log.jsonl'), 'standin_truth': [p, U.sha_file(p)]}
        self.mapping = {'prenative': [{'scenario_id': w, 'superset_index': i, 'sdc_id': '1', 'native_failure': False} for i, w in enumerate(self.ids)]}
        self.cache = type('C', (), {'pos': {w: i for i, w in enumerate(self.ids)}})()
        from womdr.provider import Boundary
        Boundary.synthetic_scans.clear()

    def open(self, stages):
        return G.open_once('standin', self.cfg, self.root, self.mapping, self.cache, None, {'event': 'reserved_before_open'}, stages.append)

    def test_order_and_single_opening(self):
        stages = []
        v, tr, b = self.open(stages)
        self.assertEqual(stages, ['start_line_written', 'labels_opening', 'labels_closed'])
        self.assertEqual((sum(v.values()), sorted(tr)), (5, ['s0', 's1', 's2', 's3', 's5']))
        np.testing.assert_array_equal(tr['s2'], self.gt[2])
        self.assertEqual(b['synthetic_scans'], {G.SCAN_TAG: 1})
        self.assertEqual(os.listdir(os.path.join(self.root, 'run')), ['ACCESS_%d.jsonl' % G.SCAN_TAG])
        with self.assertRaises(U.Refused):                       # should fail: second opening in the same root
            self.open([])
        self.assertEqual(len(open(self.cfg['access_log']).read().splitlines()), 1)

    def test_no_start_line_no_opening(self):
        self.cfg['access_log'] = os.path.join(self.t, 'missing_dir', 'log.jsonl')
        stages = []
        with self.assertRaises(U.Refused):                       # should fail: the start line cannot be written
            self.open(stages)
        self.assertEqual((stages, os.listdir(os.path.join(self.root, 'run'))), ([], []))

    def test_opening_is_consumed_even_when_the_scan_fails(self):
        self.mapping['prenative'].append({'scenario_id': 'absent', 'superset_index': 9, 'sdc_id': '1', 'native_failure': False})
        with self.assertRaises(Exception):
            self.open([])
        with self.assertRaises(U.Refused):                       # should fail: a failed opening is not repeated
            self.open([])

    def test_release(self):
        reg, rul = os.path.join(self.t, 'REG.json'), os.path.join(self.t, 'RULING.md')
        U.put_json(reg, {'locators': {'s0': {}}, 'annotations': {}})
        U.put(rul, b'ruling')
        good = {'purpose': G.PURPOSE, 'mode': 'real', 'run_root': self.root, 'config_sha256': 'c', 'registered_release': [reg, U.sha_file(reg)],
                'owner_ruling': [rul, U.sha_file(rul)], 'shared_log_start_line_sha256': 'L'}

        def ver(doc, sha=None, cfg='c', root=None, line='L'):
            p = os.path.join(self.t, 'rel_%s.json' % hashlib.sha256(os.urandom(8)).hexdigest()[:8])
            U.put_json(p, doc)
            return G.verify_release(p, sha or U.sha_file(p), cfg, root or self.root, line)
        self.assertEqual(ver(good)._locators, {'s0': {}})
        bad = [dict(good, purpose='x'), dict(good, mode='standin'), dict(good, run_root=self.t), dict(good, owner_ruling=[rul, '0' * 64]),
               dict(good, registered_release=[reg, '0' * 64]), dict(good, extra=1), {k: v for k, v in good.items() if k != 'owner_ruling'}]
        for d in bad:
            with self.assertRaises(U.Refused):
                ver(d)
        for kw in ({'sha': '0' * 64}, {'cfg': 'other'}, {'line': None}, {'line': 'M'}):
            with self.assertRaises(U.Refused):
                ver(good, **kw)
        with self.assertRaises(U.Refused):
            G.verify_release(None, None, 'c', self.root, 'L')

    def test_files_are_private_and_never_overwritten(self):
        p = os.path.join(self.t, 'f')
        U.put(p, b'1')
        self.assertEqual(os.stat(p).st_mode & 0o777, 0o600)
        with self.assertRaises(FileExistsError):
            U.put(p, b'2')
        with self.assertRaises(ValueError):
            U.put_json(os.path.join(self.t, 'g'), {'x': float('nan')})
        self.assertEqual(json.dumps({}), '{}')


if __name__ == '__main__':
    unittest.main()
