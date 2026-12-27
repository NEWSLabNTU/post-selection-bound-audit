# ================================================================================================ MTR inputs
class LedgerWrap:
    """The MTR ledger reader with one window's answer altered (test only)."""

    def __init__(self, LG, alter):
        outer = self
        self.alter = alter

        class Altered(LG.Ledger):
            def read_predictions(self, row):
                return outer.alter(row['window_id'], super().read_predictions(row))
        self.Ledger = Altered


class WriterShapes(unittest.TestCase):
    def test_writer_shapes_present_and_accepted(self):
        inf_ = T.info()
        metas = inf_['metas']
        self.assertTrue(any(m['N_w'] == 0 and m['slot_ids'][1] is None for m in metas.values()))       # S0-only
        self.assertTrue(any(m['L_w'] == 0 and 0 < m['n_occ'] < 31 and m['slot_ids'][-1] is None for m in metas.values()))
        self.assertTrue(all(m['L_w'] == max(m['N_w'] - 31, 0) for m in metas.values()))
        self.assertTrue(np.isnan(np.load(os.path.join(inf_['features'], 'hcv_m_o.npy'))).any())
        self.assertIn('未认证', open(os.path.join(inf_['out'], 'folds.csv'), encoding='utf-8').read())
        PL.label_free(T.bind(), 20261006)

    def test_nonfinite_rows_refused(self):
        b = T.bind()
        w = first_repl(PL.label_free(b, 20261006))

        def s0_nan(wid, pred):
            if wid == w:
                raise ValueError('nonfinite prediction')
            return pred
        with self.assertRaises(inputs.InputNonFinite):
            inputs.LabelFree(PC, PL.FV, LedgerWrap(PL.LG, s0_nan), PL.HC, b, 20261006)

    def test_f0_independent(self):
        """Columns 22-36 recomputed from the raw shard with plain loops; three wrong definitions must differ."""
        import csv
        inf_ = T.info()
        b = T.bind()
        lf = PL.label_free(b, 20261006)
        idir = inf_['ledgers'][20261006][0]
        index = {r['window_id']: r for r in json.load(open(os.path.join(idir, 'INDEX.json'), encoding='utf-8'))['windows']}
        wrong = {'first_six': 0, 'renormalized': 0, 'gap_of_six': 0, 'sample_sd': 0}
        for j, k in enumerate(lf.r_idx):
            r = index[lf.dev.window_id[int(k)]]
            z = np.load(os.path.join(os.path.dirname(idir), r['file']), allow_pickle=False)
            p, t, kept = z['probs'][0], z['traj'][0], [int(q) for q in z['kept_ids'][0]]
            best = 0
            for q in range(64):
                if float(p[q]) > float(p[best]):
                    best = q
            ordered = sorted((float(x) for x in p), reverse=True)
            ends = [[float(t[q][29][c]) for q in kept] for c in (0, 1)]
            sd = [math.sqrt(math.fsum((x - math.fsum(e) / 6.0) ** 2 for x in e) / 6.0) for e in ends]
            want = [float(p[q]) for q in kept] + [ordered[0] - ordered[1]] + [float(t[best][f][c]) for f in (9, 19, 29) for c in (0, 1)]
            got = lf.F0[j, 21:]
            self.assertEqual(got[:13].tolist(), want)
            np.testing.assert_allclose(got[13:], sd, rtol=0, atol=1e-12)
            self.assertEqual(lf.Y0[int(k)].tolist(), t[best].astype(np.float64).tolist())
            six = [float(p[q]) for q in kept]
            wrong['first_six'] += [float(x) for x in p[:6]] != got[:6].tolist()
            wrong['renormalized'] += (np.array(six) / sum(six)).tolist() != got[:6].tolist()
            s6 = sorted(six, reverse=True)
            wrong['gap_of_six'] += (s6[0] - s6[1]) != got[6]
            wrong['sample_sd'] += abs(np.std(ends[0], ddof=1) - got[13]) > 1e-12
        self.assertTrue(all(v > 0 for v in wrong.values()), wrong)
        rows = {r['window_id']: r for r in csv.DictReader(open(os.path.join(inf_['features'], 'eval_windows.csv'), encoding='utf-8'))}
        self.assertEqual(lf.F0[:, 20].tolist(), [float(rows[lf.dev.window_id[int(k)]]['ego_speed_t0_mps']) for k in lf.r_idx])
        self.assertEqual(len(lf.f0_names), 36)

    def test_top1_lowest_index_at_ties(self):
        inf_ = T.info()
        lf = PL.label_free(T.bind(), 20261006)
        idir = inf_['ledgers'][20261006][0]
        ties = 0
        for r in json.load(open(os.path.join(idir, 'INDEX.json'), encoding='utf-8'))['windows']:
            k = lf.dev.window_id.index(r['window_id'])
            if k not in lf.YALL:
                continue
            z = np.load(os.path.join(os.path.dirname(idir), r['file']), allow_pickle=False)
            for j in range(len(z['probs'])):
                at = np.flatnonzero(z['probs'][j] == z['probs'][j].max())
                ties += len(at) > 1
                self.assertTrue(np.array_equal(lf.YALL[k][j], z['traj'][j][at[0]].astype(np.float64)))
        self.assertGreater(ties, 0)

    def _ledger_copy(self, name, change):
        """A copy of the ledger index with one change, re-bound consistently."""
        inf_ = T.info()
        src = inf_['ledgers'][20261006][0]
        root = os.path.join(T._TMP, name)
        shutil.rmtree(root, ignore_errors=True)
        shutil.copytree(os.path.dirname(src), root)
        idir = os.path.join(root, 'index')
        head = json.load(open(os.path.join(idir, 'HEADER.json'), encoding='utf-8'))
        index = json.load(open(os.path.join(idir, 'INDEX.json'), encoding='utf-8'))
        change(root, head, index)
        index['header_sha256'] = SD.write_json(os.path.join(idir, 'HEADER.json'), head)
        isha = SD.write_json(os.path.join(idir, 'INDEX.json'), index)
        b = T.bind()
        return dict(b, inputs=dict(b['inputs'], ledger_dir=idir, ledger_header_sha256=index['header_sha256'], ledger_index_sha256=isha))

    def test_identity_tamper_refused(self):
        b = T.bind()
        w = first_repl(PL.label_free(b, 20261006))
        PL.label_free(self._ledger_copy('same', lambda root, head, index: None), 20261006)      # the copy itself is accepted

        def row(index):
            return next(r for r in index['windows'] if r['window_id'] == w)

        def slot(root, head, index):
            r = row(index); r['slot_ids'][3] = 'objXX'
            for a in r['actions']:
                if a['slot'] == 3:
                    a['object_id'] = 'objXX'

        def candidate(root, head, index):
            r = row(index); r['candidate_ids'][0] = 'y000'
            for a in r['actions']:
                if a['candidate'] == 0:
                    a['candidate_id'] = 'y000'

        def shard(root, head, index):
            p = os.path.join(root, row(index)['file']); data = bytearray(open(p, 'rb').read()); data[len(data) // 2] ^= 1
            open(p, 'wb').write(bytes(data))

        def scientific(root, head, index):
            head['scientific_ledger'] = True

        def seed(root, head, index):
            head['model']['seed'] = 20261007

        def certificate(root, head, index):
            head['packing'], head['batch_size'] = 'certificate', 1

        def other_list(root, head, index):
            head['input_list_sha256'] = '0' * 64

        def precision(root, head, index):
            head['model']['float32_matmul_precision'] = 'high'
        for change in (slot, candidate, shard, scientific, seed, certificate, other_list, precision):
            with self.subTest(change=change.__name__):
                bad = self._ledger_copy('bad_' + change.__name__, change)
                with self.assertRaises(inputs.InputRefused):
                    PL.label_free(bad, 20261006)


class RealReader(unittest.TestCase):
    def setUp(self):
        try:
            import h5py  # noqa: F401
        except ImportError:
            self.skipTest('h5py not installed here')

    def _reader(self, inf_, window_ids, nan_window=None, groups=None, purpose='scoring'):
        import h5py
        from cl449 import truth as TR
        h5 = os.path.join(T._TMP, 'synthetic_writer_%s.h5' % ('nan' if nan_window else 'ok'))
        SD.make_h5(inf_, h5, nan_window)
        reg = os.path.join(T._TMP, 'synthetic_registration.md')
        open(reg, 'w').write('synthetic registration for the real-reader test\n')
        rsha = SD.sha_file(reg)
        unlock = {'purpose': purpose, 'phrase': 'DEV-UNBLIND:%s:%s' % (purpose, rsha), 'registration_sha256': rsha, 'registration_path': reg}
        groups = json.load(open(os.path.join(inf_['out'], 'groups.json'), encoding='utf-8')) if groups is None else groups
        return TR.RealTruth(PL.SC, PL.CM, h5, groups, window_ids, unlock), h5py.File(h5, 'r')

    def test_real_reader_positive_nan_and_refusals(self):
        import importlib
        W = importlib.import_module('cl449.worker')
        inf_ = T.info()
        lf = PL.label_free(T.bind(), 20261006)
        ids = lf.dev.window_id
        tr, f = self._reader(inf_, ids)
        E, J0 = W.truth_pass(tr, ids, lf.Y0, PL.ES, np, fitcore)
        tr.close()
        self.assertEqual(tr.gets, lf.dev.n)
        for k, w in enumerate(ids):                        # independent read of the writer-format target
            y = np.asarray(f[inf_['metas'][w]['h5_group']]['center_gt_trajs'])[:30, :2].astype(np.float64)
            np.testing.assert_array_equal(E[k], lf.Y0[k] - y)
            self.assertAlmostEqual(J0[k], 1000.0 * sum(math.hypot(*(lf.Y0[k][q] - y[q])) for q in range(30)) / 30.0, places=8)
        f.close()
        w = first_repl(lf)
        tr, f = self._reader(inf_, ids, nan_window=w)
        with self.assertRaises(fitcore.NonFiniteStop):    # typed non-finite stop before the scorer (flag 1)
            W.truth_pass(tr, ids, lf.Y0, PL.ES, np, fitcore)
        tr.close()
        f.close()
        good = json.load(open(os.path.join(inf_['out'], 'groups.json'), encoding='utf-8'))
        twice = dict(good)
        twice[ids[0]] = twice[ids[1]]
        short = {k: v for k, v in good.items() if k != ids[0]}
        for groups in (twice, short):
            with self.assertRaises(ValueError):
                self._reader(inf_, ids, groups=groups)
        from cl131 import common as CM
        with self.assertRaises(CM.BlindRefused):           # an unlock for another purpose
            self._reader(inf_, ids, purpose='minimum_usability_gate')


class Realbind(unittest.TestCase):
    def test_unfilled_identities_refuse(self):
        from cl449 import realbind as R
        s = 20261006
        inp = dict(R.COMMON, **{k: '1' * 64 for k in R.PER_SYSTEM})
        b = {'system': s, 'run_root': R.CANONICAL_ROOT % s, 'inputs': inp, 'labels': {'kind': 'real', 'h5_sha256': R.H5_SHA256, 'groups_sha256': '2' * 64, 'unlock_sha256': '3' * 64},
             'expected_fold_counts': R.EXPECTED_FOLD_COUNTS, 'fixture': None}
        self.assertFalse(R.real_binding_ok(b, b['run_root']))                   # the table still holds None
        saved = (R.SYSTEMS, R.GROUPS_SHA256)
        try:
            R.SYSTEMS = {s: dict({k: '1' * 64 for k in R.PER_SYSTEM}, unlock_sha256='3' * 64)}
            R.GROUPS_SHA256 = '2' * 64
            self.assertTrue(R.real_binding_ok(b, b['run_root']))                # filled and equal
            for k in inp:
                self.assertFalse(R.real_binding_ok(dict(b, inputs=dict(inp, **{k: 'x'})), b['run_root']), k)
            self.assertFalse(R.real_binding_ok(b, '/home/thsxw/elsewhere'))
        finally:
            R.SYSTEMS, R.GROUPS_SHA256 = saved


