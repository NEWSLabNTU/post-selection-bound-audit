import os, sys
sys.argv = ['x']
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')


def edit(name, pairs):
    p = os.path.join(B, name)
    s = open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%s: %d matches for %r' % (name, s.count(a), a[:70]))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(name, len(pairs))


edit('rehearse/rehearse.py', [
    ("              s_f0_bitwise=all(all(c.values()) for c in m.get('checks', {}).values()) and len(m.get('checks', {})) == 3, both_results=f['main'] and f['descriptive'])\n",
     "              s_f0_bitwise=all(all(c.values()) for c in m.get('checks', {}).values()) and len(m.get('checks', {})) == 3, both_results=f['main'] and f['descriptive'])\n"
     "        check('k1_arm_equals_s_f0', **{'%s_%s' % (nm, s): m.get('checks', {}).get(s, {}).get(nm) is True for s in ('20261006', '20261007', '20261008')\n"
     "                                       for nm in ('k1_arm_total_bitwise', 'k1_arm_action_row_identical', 'k1_arm_no_forward')})\n"),
    ("    # ---------------------------------------------------------------- 4. start line before the opening\n",
     "    # ---------------------------------------------------------------- 3b. a sign error must be stopped by the second check (supplement CL1020-33)\n"
     "    if sel('k1'):\n"
     "        for flip in ('baseline', 'error', 'displacement', 'scorer'):\n"
     "            _, f, _ = C.go('k1_%s_sign_flipped_must_stop' % flip, expect=4, test={'flip': flip})\n"
     "            ev = [e for e in f['events'] if e['event'] == 'check_2']\n"
     "            check('k1_detects_%s_sign' % flip, rc=f['rc'] == 4 and f['category'] == 'CheckStop', all_seeds_flagged=len(ev) == 3 and not any(e['k1_arm_total_bitwise'] for e in ev),\n"
     "                  only_the_scorer_route_sees_a_scorer_error=flip != 'scorer' or all(e['S_F0_total_bitwise'] for e in ev), no_results=not f['main'] and not f['descriptive'],\n"
     "                  one_opening=f['access_records'] == 1, end_line=f['log_events'] == ['reserved_before_open', 'closed'])\n"
     "    # ---------------------------------------------------------------- 4. start line before the opening\n"),
])
edit('tests/test_wmo.py', [
    ("class GuardTests(unittest.TestCase):\n", '''    def test_large_requests_and_replies_do_not_block(self):
        """Each request about 45 kB, each reply about 4 MB, four in flight: with the byte limit every job returns; without
        it (the v3 behaviour) both sides wait for ever, shown in a separate process that has to be ended."""
        src = textwrap.dedent(\'\'\'
            import sys
            sys.path.insert(0, %r)
            from wmo_pool import ForwardPool
            p = ForwardPool([%r], %r, backoff=0.0)
            p.pipe_bytes = int(sys.argv[1])
            got = []
            p.run(((i, i, {1: [((), ((o, j), (o + 1, j + 1))) for j in range(200) for o in range(1, 14)]}) for i in range(12)), lambda t, *a: got.append(t))
            p.close()
            print(got == list(range(12)))
        \'\'\') % (CODE, self.cmd(), os.path.join(self.t, 'err'))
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
'''),
])
