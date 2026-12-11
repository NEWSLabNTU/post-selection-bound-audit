"""CL149: exactly the four tests of the dispatch, synthetic data only (CL131 fixture: real native rows, CPU AutoBot
ledger with random weights, synthetic scenes and synthetic truth).  python -B test_cl149_gate.py"""
import csv
import hashlib
import io
import json
import os
import pickle
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(T5, 'cl131_post_seed2_tools', 'tests'))
sys.path.insert(0, HERE)

import fx  # noqa: E402
import test_model_ledger as TML  # noqa: E402
import cl149_gate as G  # noqa: E402
from cl131 import cache_build as CB  # noqa: E402
from cl131 import scoring as SC  # noqa: E402  (only H5Truth / DictTruth are used)
from cl131.common import BlindRefused, canonical_json  # noqa: E402

SCORER = os.path.join(T5, 'cl100_f3_scorer')
ELIG = r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\code\eligibility_v1_0_1.py'
DAYS = {'r1': '2021.01.01_veh-1', 'r2': '2021.01.01_veh-1', 'r3': '2021.01.02_veh-2'}


def window_rows():
    out = []
    for sid, _, _, rec, ts in fx.SCENES:
        out.append({'vehicle_day': DAYS[rec], 'recording_id': rec, 'actual_anchor_timestamp_us': str(ts),
                    'model_timestamps_sha256': hashlib.sha256(('ts|%s|%d' % (rec, ts)).encode()).hexdigest()})
    return out


def truth_table():
    rng = np.random.Generator(np.random.PCG64(149))
    t = {}
    for sid, _, _, rec, ts in fx.SCENES:
        gt = np.zeros((60, 4), np.float32)
        gt[:, :2] = np.cumsum(rng.normal(0.8, 0.1, (60, 2)), 0)
        t['%s|%d|ego' % (rec, ts)] = (gt, np.ones(60, np.float32))
    return t


class Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f = fx.get()
        cls.ledger = TML.ledger_dir()
        cls.ES, cls.E = G.load_ego_scorer(SCORER, ELIG)
        cls.manifest = CB.read_manifest(os.path.join(cls.f['tmp'], 'manifest.json'))
        cls.scene_root = os.path.join(cls.f['tmp'], 'scenes')
        cls.matched = {'r1': DAYS['r1'], 'r3': DAYS['r3']}

    def assemble(self, ledger=None, matched=None):
        return G.assemble(window_rows(), matched or self.matched, self.manifest, self.scene_root, self.f['cache'], ledger or self.ledger)

    def gate(self, asm):
        res, _ = G.run_gate(self.ES, asm, SC.DictTruth('synthetic', truth_table()))
        return canonical_json(json.loads(json.dumps(G.jsonable(res), default=G._json_default)))

    def test_1_entry_equals_direct_score_call(self):
        got = self.gate(self.assemble())
        # independent hand-built mappings: raw npz / pickle reads, no entry helper
        _, crows = CB.cache_index(self.f['cache'])
        lrows = {json.loads(l)['window_id']: json.loads(l) for l in open(os.path.join(self.ledger, 'LEDGER.jsonl'))}
        ev, h5, auth, outs = [], {}, {}, {}
        tt = truth_table()
        for r in window_rows():
            if r['recording_id'] not in self.matched:
                continue
            d, v = self.matched[r['recording_id']].split('_', 1)
            row = {'recording_id': r['recording_id'], 'actual_anchor_timestamp_us': int(r['actual_anchor_timestamp_us']),
                   'model_timestamps_sha256': r['model_timestamps_sha256'], 'vehicle_id': v, 'date': d}
            ev.append(row)
            wid = '%s|%s|ego' % (r['recording_id'], r['actual_anchor_timestamp_us'])
            if crows[wid]['status'] != 'cached':
                continue
            ident = (row['recording_id'], row['actual_anchor_timestamp_us'], row['model_timestamps_sha256'])
            z = np.load(os.path.join(self.f['cache'], crows[wid]['npz_file']))
            h5[ident] = {'history_xy': z['s0_obj_trajs'][0, :, :2], 'history_valid': z['s0_obj_trajs_mask'][0],
                         'center_gt_trajs': tt[wid][0], 'center_gt_trajs_mask': tt[wid][1]}
            e = self.manifest[(row['recording_id'], row['actual_anchor_timestamp_us'])]
            sc = pickle.load(open(os.path.join(self.scene_root, os.path.basename(e['path'])), 'rb'))
            ts = np.asarray(sc['metadata']['ts'], dtype=np.float64)
            auth[ident] = {'scenario': {'metadata': {'sdc_id': 'ego'}, 'tracks': {'ego': {'type': sc['tracks']['ego']['type'],
                           'state': {'valid': np.asarray(sc['tracks']['ego']['state']['valid'])[:51]}}}},
                           'timestamps_us': [row['actual_anchor_timestamp_us'] + int(round((ts[k] - ts[20]) * 1e6)) for k in range(51)]}
            l = np.load(os.path.join(self.ledger, lrows[wid]['file']))
            j = int(np.flatnonzero(l['a_type'] == 0)[0])
            outs[ident] = {'trajectories': l['traj'][j][..., :2], 'probabilities': l['probs'][j]}
        want = self.ES.score(ev, h5, auth, outs)
        self.assertEqual(got, canonical_json(json.loads(json.dumps(G.jsonable(want), default=G._json_default))))

    def test_2_refusals_before_the_h5_is_opened(self):
        tmp = tempfile.mkdtemp(prefix='cl149_reg_')
        try:
            reg = os.path.join(tmp, 'REG.md')
            open(reg, 'wb').write(b'frozen registration (synthetic)')
            sha = hashlib.sha256(b'frozen registration (synthetic)').hexdigest()
            good = {'purpose': G.PURPOSE, 'phrase': 'DEV-UNBLIND:%s:%s' % (G.PURPOSE, sha), 'registration_sha256': sha, 'registration_path': reg}
            bad_purpose = dict(good, purpose='scoring', phrase='DEV-UNBLIND:scoring:%s' % sha)
            other = hashlib.sha256(b'x').hexdigest()
            bad_sha = dict(good, registration_sha256=other, phrase='DEV-UNBLIND:%s:%s' % (G.PURPOSE, other))
            missing = os.path.join(tmp, 'never_created.h5')
            for unlock in (None, bad_purpose, bad_sha):
                with self.assertRaises(BlindRefused):
                    SC.H5Truth('dev', missing, self.f['cache'], G.PURPOSE, unlock)
            self.assertFalse(os.path.exists(missing))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_3_only_the_S0_row_is_read(self):
        tmp = tempfile.mkdtemp(prefix='cl149_nan_')
        try:
            d = os.path.join(tmp, 'ledger')
            shutil.copytree(self.ledger, d)
            rows = [json.loads(l) for l in open(os.path.join(d, 'LEDGER.jsonl'))]
            for r in rows:
                p = os.path.join(d, r['file'])
                with np.load(p) as z:
                    arrs = {k: z[k] for k in z.files}
                keep = arrs['a_type'] == 0
                arrs['traj'] = np.where(keep[:, None, None, None], arrs['traj'], np.float32(np.nan))
                arrs['probs'] = np.where(keep[:, None], arrs['probs'], np.float32(np.nan))
                buf = io.BytesIO()
                np.savez(buf, **arrs)
                open(p, 'wb').write(buf.getvalue())
                r['sha256'] = hashlib.sha256(buf.getvalue()).hexdigest()
            open(os.path.join(d, 'LEDGER.jsonl'), 'w').write(''.join(canonical_json(r) + '\n' for r in rows))
            self.assertEqual(self.gate(self.assemble(ledger=d)), self.gate(self.assemble()))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_4_unmatched_recordings_excluded_and_counted(self):
        asm = self.assemble()
        self.assertEqual(asm['excluded_not_matched'], 1)                 # bbbb, recording r2
        self.assertEqual(asm['excluded_recordings'], ['r2'])
        self.assertNotIn('r2', {r['recording_id'] for r in asm['eval_list']})
        self.assertEqual(len(asm['eval_list']), 3)


if __name__ == '__main__':
    unittest.main()
