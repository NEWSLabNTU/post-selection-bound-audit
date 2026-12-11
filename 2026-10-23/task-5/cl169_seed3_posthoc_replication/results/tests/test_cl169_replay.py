"""CL169 replay tests on the CL155 / CL158 synthetic ledgers (their own fixtures, imported unchanged).

For each script: process() + build() with the real ego_scorer and the truth object (DictTruth), versus the same with the
StoredTruth / ReplayES injected by cl169_store from a store written by cl169_store.collect.  Every per-window row, case
and table cell must be identical (==, not approximately).  Plus: a tampered fingerprint is refused; an unconsumed
window is reported.
"""
import copy
import importlib
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
T5 = os.path.abspath(os.path.join(ROOT, '..'))
for p in (os.environ.get('CL169_TOOLS', os.path.join(T5, 'cl131_post_seed2_tools', 'tools')), ROOT, HERE,
          os.path.join(T5, 'cl155_seed2_posthoc_analyses', 'tests'), os.path.join(T5, 'cl158_seed2_posthoc_round2', 'tests'),
          os.path.join(T5, 'cl155_seed2_posthoc_analyses'), os.path.join(T5, 'cl158_seed2_posthoc_round2')):
    if p not in sys.path:
        sys.path.insert(0, p)

import cl169_store as ST                                 # noqa: E402
from cl131 import ledger as L                            # noqa: E402
from cl131 import scoring as SC                          # noqa: E402
from cl131.common import SCORE_FRAMES                     # noqa: E402

SCORER = os.environ.get('CL169_SCORER', os.path.join(T5, 'cl100_f3_scorer'))


def _import(name):
    try:
        return importlib.import_module('tests.' + name)
    except ImportError:
        return importlib.import_module(name)


def run_both(T, P, tmp):
    led, cache, table = T.build_fixture(tmp)
    truth = SC.DictTruth('synthetic', table)
    o151 = os.path.join(tmp, 'cl151')
    SC.score_ledger(led, cache, truth, SCORER, o151)
    acts = os.path.join(o151, 'actions.csv')
    ES = SC.load_ego_scorer(SCORER)
    # store (one truth pass)
    data = ST.collect(ES, led, SC.DictTruth('synthetic', table), L, SCORE_FRAMES, log=None)
    store = os.path.join(tmp, 'store.npz')
    hdr = ST.save(store, data, {'split': 'synthetic', 'purpose': 'scoring', 'h5': os.path.abspath(os.path.join(tmp, 'x.h5')),
                                'cache': os.path.abspath(cache),
                                'ledger_header_sha256': ST.sha256_file(os.path.join(led, 'HEADER.json'))})
    hdr2, data2 = ST.load(store)
    state = ST.ReplayState(data2)
    proxy = ST.proxy_scoring(SC, state, hdr2, {'ledger_header_sha256': ST.sha256_file(os.path.join(led, 'HEADER.json'))})
    ES2 = proxy.load_ego_scorer(SCORER)
    truth2 = proxy.H5Truth('synthetic', os.path.join(tmp, 'x.h5'), cache, 'scoring', None)
    return led, cache, acts, ES, truth, ES2, truth2, state, data


class Replay155(unittest.TestCase):
    def test_cl155_identical(self):
        T, P = _import('test_cl155_posthoc'), importlib.import_module('cl155_posthoc')
        tmp = tempfile.mkdtemp(prefix='cl169_155_')
        try:
            led, cache, acts, ES, truth, ES2, truth2, state, _ = run_both(T, P, tmp)
            r1 = P.process(ES, P.iter_ledger_windows(led, cache), P.iter_action_groups(acts), truth, None, None, log=None)
            r2 = P.process(ES2, P.iter_ledger_windows(led, cache), P.iter_action_groups(acts), truth2, None, None, log=None)
            rep = state.finish()
            self.assertEqual(rep['problems'], [])
            self.assertEqual(rep['actions_consumed'], r1[2]['n_actions'])
            self.assertEqual(r1, r2)
            b1, b2 = P.build(ES, *r1[:2]), P.build(ES2, *r2[:2])
            self.assertEqual(b1[0].t, b2[0].t)
            self.assertEqual(b1[1:], b2[1:])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class Replay158(unittest.TestCase):
    def test_cl158_identical_and_guards(self):
        T, P = _import('test_cl158_posthoc2'), importlib.import_module('cl158_posthoc2')
        tmp = tempfile.mkdtemp(prefix='cl169_158_')
        try:
            led, cache, acts, ES, truth, ES2, truth2, state, data = run_both(T, P, tmp)
            r1 = P.process(ES, P.iter_ledger_windows(led, cache), P.iter_action_groups(acts), truth, None, log=None)
            r2 = P.process(ES2, P.iter_ledger_windows(led, cache), P.iter_action_groups(acts), truth2, None, log=None)
            self.assertEqual(state.finish()['problems'], [])
            self.assertEqual(r1[0], r2[0])
            self.assertEqual(r1[2], r2[2])
            self.assertEqual(sorted(r1[1]), sorted(r2[1]))
            for k in r1[1]:
                for a, b in zip(r1[1][k], r2[1][k]):
                    self.assertTrue(np.array_equal(a, b))
            o1 = P.build(ES, copy.deepcopy(r1[0]), r1[1], T.TARGETS)
            o2 = P.build(ES2, copy.deepcopy(r2[0]), r2[1], T.TARGETS)
            self.assertEqual(o1[0].t, o2[0].t)
            self.assertEqual(o1[1:], o2[1:])
            # guard 1: a tampered fingerprint is refused
            bad = dict(data, fp=data['fp'].copy())
            bad['fp'][3] ^= np.uint64(1)
            st = ST.ReplayState(bad)
            px = ST.proxy_scoring(SC, st, {'split': 'synthetic', 'purpose': 'scoring',
                                           'h5': os.path.abspath(os.path.join(tmp, 'x.h5')), 'cache': os.path.abspath(cache)}, {})
            with self.assertRaises(RuntimeError):
                P.process(px.load_ego_scorer(SCORER), P.iter_ledger_windows(led, cache), P.iter_action_groups(acts),
                          px.H5Truth('synthetic', os.path.join(tmp, 'x.h5'), cache, 'scoring', None), None, log=None)
            # guard 2: an unconsumed window is reported
            st = ST.ReplayState(data)
            st.open(data['window_ids'][0])
            rep = st.finish()
            self.assertTrue(rep['problems'])
            # guard 3: a store for another ledger is refused
            px = ST.proxy_scoring(SC, ST.ReplayState(data), {'split': 'synthetic', 'purpose': 'scoring',
                                  'h5': os.path.abspath(os.path.join(tmp, 'x.h5')), 'cache': os.path.abspath(cache),
                                  'ledger_header_sha256': '0' * 64}, {'ledger_header_sha256': '1' * 64})
            with self.assertRaises(RuntimeError):
                px.H5Truth('synthetic', os.path.join(tmp, 'x.h5'), cache, 'scoring', None)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    unittest.main()
