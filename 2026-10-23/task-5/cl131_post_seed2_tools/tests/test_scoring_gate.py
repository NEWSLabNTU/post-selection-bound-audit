import csv
import hashlib
import json
import os
import shutil
import tempfile
import unittest

import numpy as np

import fx
import harness as H
import test_model_ledger as TML
from cl131 import ledger as L
from cl131 import predictor_quality as PQ
from cl131 import scoring as SC
from cl131.common import BlindRefused, check_split


class Gate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='cl131_gate_')
        self.reg = os.path.join(self.tmp, 'REGISTRATION.md')
        open(self.reg, 'wb').write(b'registration amendment (synthetic)')
        self.sha = hashlib.sha256(b'registration amendment (synthetic)').hexdigest()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def unlock(self, purpose='scoring', **kw):
        u = {'purpose': purpose, 'phrase': 'DEV-UNBLIND:%s:%s' % (purpose, self.sha), 'registration_sha256': self.sha,
             'registration_path': self.reg}
        u.update(kw)
        return u

    def test_dev_refused_by_default(self):
        for purpose in ('scoring', 'predictor_quality'):
            with self.assertRaises(BlindRefused):
                check_split('dev', purpose)
        with self.assertRaises(BlindRefused):
            SC.DictTruth('dev', {})
        with self.assertRaises(BlindRefused):
            SC.H5Truth('dev', '/nonexistent.h5', '/nonexistent')   # refused before the file is even opened

    def test_dev_unlock_must_match_exactly(self):
        with self.assertRaises(BlindRefused):
            check_split('dev', 'scoring', self.unlock(phrase='yes'))
        with self.assertRaises(BlindRefused):
            check_split('dev', 'scoring', self.unlock(purpose='predictor_quality'))   # purpose is part of the phrase
        with self.assertRaises(BlindRefused):
            check_split('dev', 'scoring', self.unlock(registration_path=__file__))   # file SHA must match
        self.assertTrue(check_split('dev', 'scoring', self.unlock())['unlocked'])

    def test_closed_splits_have_no_unlock(self):
        for split in ('confirmation', 'sealed', 'sealed20', 'anything_else'):
            with self.assertRaises(BlindRefused):
                check_split(split, 'scoring', self.unlock())

    def test_dev_ledger_needs_an_unlocked_truth(self):
        d = TML.ledger_dir()
        tmp = os.path.join(self.tmp, 'l')
        shutil.copytree(d, tmp)
        hp = os.path.join(tmp, 'HEADER.json')
        h = json.load(open(hp, encoding='utf-8'))
        h['split'] = 'dev'
        json.dump(h, open(hp, 'w', encoding='utf-8'))
        with self.assertRaises(BlindRefused):   # a synthetic-split truth cannot score a dev ledger
            SC.score_ledger(tmp, fx.get()['cache'], SC.DictTruth('synthetic', {}), H.SCORER_DIR, os.path.join(self.tmp, 'o'))
        with self.assertRaises(BlindRefused):
            PQ.score('dev', None, None, None, None, tmp, None, fx.get()['cache'])


class Scoring(unittest.TestCase):
    def test_scores_identities_and_zero_extension(self):
        d = TML.ledger_dir()
        rng = np.random.Generator(np.random.PCG64(5))
        truth = {}
        for s in ('aaaa', 'bbbb', 'dddd'):
            gt = np.cumsum(rng.normal(0.8, 0.2, (60, 2)), 0).astype(np.float32)
            truth[fx.wid(s)] = (gt, np.ones(60, np.float32))
        out = tempfile.mkdtemp(prefix='cl131_sc_')
        try:
            summ = SC.score_ledger(d, fx.get()['cache'], SC.DictTruth('synthetic', truth), H.SCORER_DIR, out)
            self.assertEqual(summ['scorable'], 3)
            self.assertLessEqual(summ['T6_max_abs_mm'], SC.T6_TOL_MM)
            win = {r['window_id']: r for r in csv.DictReader(open(os.path.join(out, 'windows.csv'), encoding='utf-8'))}
            act = list(csv.DictReader(open(os.path.join(out, 'actions.csv'), encoding='utf-8')))
            self.assertEqual(float(win[fx.wid('bbbb')]['H_w_mm']), 0.0)      # L_w = 0 -> zero extension
            self.assertEqual(win[fx.wid('bbbb')]['zero_extension'], 'True')
            a_rows = [r for r in act if r['window_id'] == fx.wid('aaaa')]
            swaps = [float(r['D_mm']) for r in a_rows if r['a_type'] == '2']
            self.assertAlmostEqual(float(win[fx.wid('aaaa')]['H_w_mm']), max(0.0, max(swaps)))
            # independent J for S0 with the cl100 ADE (first 30 frames, mm)
            ES = SC.load_ego_scorer(H.SCORER_DIR)
            arrays, side = L.load_shard(d, L._ledger_rows(d)[fx.wid('aaaa')])
            k = int(np.argmax(arrays['probs'][0]))
            j0 = ES.ade(arrays['traj'][0, k, :, :2].astype(np.float64), truth[fx.wid('aaaa')][0].astype(np.float64), np.ones(30))
            self.assertAlmostEqual(float(win[fx.wid('aaaa')]['J_S0_mm']), j0, places=6)
            for r in a_rows:
                self.assertAlmostEqual(float(r['D_mm']), float(r['R_geom_mm']) + float(r['R_switch_mm']), places=6)
        finally:
            shutil.rmtree(out, ignore_errors=True)

    def test_not_all_30_valid_is_not_scored(self):
        d = TML.ledger_dir()
        arrays, side = L.load_shard(d, L._ledger_rows(d)[fx.wid('bbbb')])
        m = np.ones(60)
        m[10] = 0
        ES = SC.load_ego_scorer(H.SCORER_DIR)
        rows, w = SC.score_window(ES, arrays, side, np.zeros((60, 2), np.float32), m)
        self.assertIsNone(rows)
        self.assertFalse(w['scorable'])


if __name__ == '__main__':
    unittest.main()
