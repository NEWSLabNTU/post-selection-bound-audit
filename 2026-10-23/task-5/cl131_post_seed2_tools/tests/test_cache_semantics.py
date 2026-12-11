import copy
import json
import os
import shutil
import tempfile
import unittest

import numpy as np

import fx
import harness as H
from cl131 import cache_build as CB
from cl131 import semantics as S
from cl131.common import (A, K, AGENT_FIELDS, A_S0, A_DEL, A_REP, BlindRefused, InvariantFailed, H5_FUTURE_FIELDS,
                          guard_path, read_jsonl)


def window(sid):
    f = fx.get()
    _, rows = CB.cache_index(f['cache'])
    return CB.load_window(f['cache'], rows[fx.wid(sid)])


class Semantics(unittest.TestCase):
    def setUp(self):
        self.meta, self.arr = window('aaaa')
        self.s0 = {f: self.arr['s0_' + f] for f in AGENT_FIELDS}
        self.cand = {f: self.arr['cand_' + f] for f in AGENT_FIELDS}

    def test_delete_compacts_keeps_order_and_pads_tail(self):
        o = 5
        b = S.build_actions(self.s0, self.cand, [(A_DEL, o, -1)])
        for f in AGENT_FIELDS:
            np.testing.assert_array_equal(b[f][0][:o], self.s0[f][:o])
            np.testing.assert_array_equal(b[f][0][o:A - 1], self.s0[f][o + 1:])
            self.assertFalse(np.any(b[f][0][A - 1]))
        ids = S.post_ids(self.meta['slot_ids'], A_DEL, o, self.meta['cand_ids'], -1)
        self.assertEqual(ids, self.meta['slot_ids'][:o] + self.meta['slot_ids'][o + 1:] + [None])

    def test_replace_puts_candidate_in_last_occupied_slot(self):
        o, i = 3, 2
        b = S.build_actions(self.s0, self.cand, [(A_REP, o, i)])
        for f in AGENT_FIELDS:
            np.testing.assert_array_equal(b[f][0][A - 1], self.cand[f][i])
            np.testing.assert_array_equal(b[f][0][o:A - 1], self.s0[f][o + 1:])
        ids = S.post_ids(self.meta['slot_ids'], A_REP, o, self.meta['cand_ids'], i)
        self.assertEqual(ids[A - 1], self.meta['cand_ids'][i])
        self.assertNotIn(self.meta['slot_ids'][o], ids)

    def test_ego_never_deleted(self):
        acts = S.enumerate_actions(self.meta['slot_ids'], self.meta['cand_ids'])
        self.assertTrue(all(o != 0 for k, o, i in acts if k != A_S0))
        with self.assertRaises(InvariantFailed):
            S.post_ids(self.meta['slot_ids'], A_DEL, 0, self.meta['cand_ids'], -1)
        self.assertEqual(len(acts), 1 + K + K * self.meta['L_w'])

    def test_identity_set_T4(self):
        sl, c = self.meta['slot_ids'], self.meta['cand_ids']
        after = S.check_identity(sl, A_REP, 4, c, 0, 'ego')
        self.assertEqual(set(x for x in after if x) , (set(sl) - {sl[4]}) | {c[0]})
        with self.assertRaises(InvariantFailed):      # a candidate already in S0
            S.check_identity(sl, A_REP, 4, [sl[7]], 0, 'ego')
        with self.assertRaises(InvariantFailed):      # the centre as candidate
            S.check_identity(sl, A_REP, 4, ['ego'], 0, 'ego')

    def test_writeback_T2_restores_and_detects_wrong_slot(self):
        for o in range(1, A):
            d = S.build_actions(self.s0, self.cand, [(A_DEL, o, -1)])
            back = S.writeback({f: d[f][0] for f in AGENT_FIELDS}, o, {f: self.s0[f][o] for f in AGENT_FIELDS})
            self.assertTrue(all(S.arrays_equal(back[f], self.s0[f]) for f in AGENT_FIELDS))
        d = S.build_actions(self.s0, self.cand, [(A_DEL, 4, -1)])
        back = S.writeback({f: d[f][0] for f in AGENT_FIELDS}, 5, {f: self.s0[f][4] for f in AGENT_FIELDS})
        self.assertFalse(S.arrays_equal(back['obj_trajs'], self.s0['obj_trajs']))

    def test_small_window_has_only_deletions(self):
        meta, _ = window('bbbb')
        self.assertEqual(meta['L_w'], 0)
        acts = S.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        self.assertEqual(len(acts), 1 + meta['n_occ'])
        self.assertLess(meta['n_occ'], K)


class Cache(unittest.TestCase):
    def test_T1_and_status(self):
        f = fx.get()
        _, rows = CB.cache_index(f['cache'])
        st = {fx.wid(s): rows[fx.wid(s)]['status'] for s, *_ in fx.SCENES}
        self.assertEqual(st[fx.wid('cccc')], 'no_h5_record')
        for s in ('aaaa', 'bbbb', 'dddd'):
            meta, _ = window(s)
            self.assertEqual(meta['status'], 'cached', meta.get('problems'))
            self.assertTrue(all(meta['t1'].values()))
        meta, _ = window('cccc')
        self.assertEqual(meta['N_w'], 16 + 3 + 2)       # counted from the scene alone
        self.assertEqual(meta['L_w'], 21 - K)

    def test_outside_set_is_pool_minus_S0(self):
        f = fx.get()
        sc = [s for s in f['scenes'] if s[0] == 'aaaa'][0][1]
        pool = {k for k, t in sc['tracks'].items() if k != 'ego' and t['state']['valid'][:21].any()}
        meta, arr = window('aaaa')
        self.assertEqual(meta['N_w'], len(pool))
        self.assertEqual(set(meta['cand_ids']), pool - set(meta['slot_ids']))
        self.assertFalse(any(k.startswith('v02') and not sc['tracks'][k]['state']['valid'][:21].any() for k in meta['cand_ids']))
        self.assertEqual(arr['cand_obj_trajs'].shape, (meta['L_w'], 21, 39))
        self.assertEqual(len(meta['feat_ids']), meta['n_occ'] + meta['L_w'])
        cur = dict(zip(meta['feat_ids'], arr['feat_cur_valid']))
        self.assertEqual(meta['cand_cur_invalid'], sum(1 for c in meta['cand_ids'] if not cur[c]))

    def test_anchor_invalid_objects_inside_S0(self):
        meta, arr = window('dddd')
        cur = dict(zip(meta['feat_ids'], arr['feat_cur_valid']))
        self.assertTrue(any(not cur[x] for x in meta['slot_ids'][1:meta['n_valid']]))

    def test_future_does_not_reach_the_cache(self):
        """Blind: scrambling every frame after the anchor in the scene files leaves the cache byte-identical."""
        base = fx.get()

        def scramble(scenes):
            out = []
            rng = np.random.Generator(np.random.PCG64(7))
            for sid, sc, d, r, ts in scenes:
                sc = copy.deepcopy(sc)
                for tid, tr in sc['tracks'].items():
                    for k, v in tr['state'].items():
                        if v.dtype != bool:
                            v[21:] = rng.normal(0, 100, v[21:].shape)
                        else:
                            v[21:] = rng.random(v[21:].shape) > 0.5
                out.append((sid, sc, d, r, ts))
            return out
        # the H5 records come from the unscrambled scenes (the real H5 is fixed); only the scene files change
        tmp = tempfile.mkdtemp(prefix='cl131_scr_')
        try:
            scr = scramble(base['scenes'])
            H.build_fixture(tmp, scr)
            cache = os.path.join(tmp, 'cache')
            CB.build_cache(cache, CB.read_window_list(os.path.join(tmp, 'windows.csv')),
                           CB.read_manifest(os.path.join(tmp, 'manifest.json')), base['prov'], CB.DictInputSource(base['recs']),
                           H.native_class(), H.read_config(), {'split': 'synthetic'}, log=lambda *a: None)
            _, r1 = CB.cache_index(base['cache'])
            _, r2 = CB.cache_index(cache)
            for w in r1:
                self.assertEqual(r1[w].get('npz_sha256'), r2[w].get('npz_sha256'), w)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_T1_catches_a_changed_H5_element(self):
        base = fx.get()
        recs = {g: dict(r) for g, r in base['recs'].items()}
        g = [p['group_name'] for p in base['prov']['aaaa'] if p['center_objects_id'] == 'ego'][0]
        recs[g]['obj_trajs'] = recs[g]['obj_trajs'].copy()
        recs[g]['obj_trajs'][6, 20, 0] += np.float32(1e-3)
        tmp = tempfile.mkdtemp(prefix='cl131_t1_')
        try:
            stats = CB.build_cache(os.path.join(tmp, 'c'), [w for w in CB.read_window_list(os.path.join(base['tmp'], 'windows.csv'))
                                                            if w['recording_id'] == 'r1' and w['anchor_us'] == 1000000],
                                   CB.read_manifest(os.path.join(base['tmp'], 'manifest.json')), base['prov'], CB.DictInputSource(recs),
                                   H.native_class(), H.read_config(), {'split': 'synthetic'}, log=lambda *a: None)
            _, rows = CB.cache_index(os.path.join(tmp, 'c'))
            self.assertEqual(list(rows.values())[0]['status'], 't1_fail')
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_only_whitelisted_h5_fields_opened(self):
        f = fx.get()
        opened = {k for _, k in f['src'].opened}
        self.assertFalse(opened & H5_FUTURE_FIELDS, opened)
        with self.assertRaises(BlindRefused):
            f['src'].read(list(f['recs'])[0], ['center_gt_trajs'])

    def test_resume_skips_verified_and_repairs_corrupt(self):
        base = fx.get()
        tmp = tempfile.mkdtemp(prefix='cl131_res_')
        try:
            c = os.path.join(tmp, 'c')
            shutil.copytree(base['cache'], c)
            args = (CB.read_window_list(os.path.join(base['tmp'], 'windows.csv')), CB.read_manifest(os.path.join(base['tmp'], 'manifest.json')),
                    base['prov'], CB.DictInputSource(base['recs']), H.native_class(), H.read_config())
            s = CB.build_cache(c, *args, {'split': 'synthetic'}, log=lambda *a: None)
            self.assertEqual((s['skipped'], s['built']), (4, 0))
            _, rows = CB.cache_index(c)
            p = os.path.join(c, rows[fx.wid('aaaa')]['npz_file'])
            open(p, 'r+b').write(b'X')
            s = CB.build_cache(c, *args, {'split': 'synthetic'}, log=lambda *a: None)
            self.assertEqual((s['skipped'], s['repaired']), (3, 1))
            CB.load_window(c, CB.cache_index(c)[1][fx.wid('aaaa')])
            with self.assertRaises(InvariantFailed):
                CB.build_cache(c, *args, {'split': 'dev'}, log=lambda *a: None)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_closed_splits_never_opened(self):
        for p in ('/mnt/x/confirmation/a.h5', 'D:\\data\\sealed20\\x', '/a/b_confirmation_c.json'):
            with self.assertRaises(BlindRefused):
                guard_path(p)
        guard_path('/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full/0.h5')


if __name__ == '__main__':
    unittest.main()
