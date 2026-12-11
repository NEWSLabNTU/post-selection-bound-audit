"""Local tests for verify_full_h5.py v2 with mixed synthetic records.

Records are built with the batch-6 reference signature (verification.json of run 1).  collate is the real
UniTraj BaseDataset.collate_fn (c190bd89) loaded with the stage-0 stubs (torch/numpy real).  main() is run end
to end with only the native h5py-backed dataset replaced by an in-memory one; all files are real temp files."""
import collections
import copy
import hashlib
import json
import os
import pickle
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
sys.path[:0] = [str(CODE), str(Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code\tests'))]
import verify_full_h5 as V  # noqa: E402
import test_provenance_patch as T  # noqa: E402  (stub loader from stage 0)

REF = json.loads(Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1\evidence\final\files\product'
                      r'\verification.json').read_text(encoding='utf-8'))['reference_signature']
E_DIR = r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E'
RNG = np.random.default_rng(7)


def make_record(sid, cid, int_kalman=False):
    rec = {}
    for key, (dtype, shape) in REF.items():
        if dtype == 'str':
            rec[key] = {'scenario_id': sid, 'center_objects_id': cid}.get(key, 'nuplan')
        elif dtype == '|b1':
            rec[key] = RNG.random(shape) > 0.5
        elif dtype in ('<i8',):
            rec[key] = np.array(RNG.integers(0, 5, size=shape), dtype=np.int64)
        else:
            rec[key] = np.array(RNG.standard_normal(shape), dtype=np.dtype(dtype))
    rec['kalman_difficulty'] = np.array([-1, -1, -1]) if int_kalman else np.array([1.5, -1, -1.0])
    return rec


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    T.install_stubs()
    base = T.load(T.ORIGINAL, 'cl65_collate_base')
    collate = base.BaseDataset.collate_fn.__get__(base.BaseDataset.__new__(base.BaseDataset))
    out = {}
    pairs = [('s%03d' % i, 'c%03d' % j) for i in range(20) for j in range(3)]
    full = {('g-%d' % k): make_record(s, c, int_kalman=(k % 7 == 0)) for k, (s, c) in enumerate(pairs)}
    prov = collections.Counter((r['scenario_id'], r['center_objects_id']) for r in full.values())

    r = V.census(full.items(), REF, prov, collate)
    assert r['ok'] and r['records'] == 60 and r['int_form_kalman']['count'] == 9, r
    out['mixed_int_float_pass'] = {'records': r['records'], 'int_form': r['int_form_kalman']['count']}

    def census_fails(mutate, label):
        bad = copy.deepcopy(full)
        mutate(bad)
        res = V.census(bad.items(), REF, prov, collate)
        assert not res['ok'], label
        out[label] = res['first_failure'] or {k: res[k] for k in ('pairs_equal_provenance', 'duplicate_pairs')}
    census_fails(lambda b: b['g-1'].__setitem__('kalman_difficulty', np.zeros(4)), 'kalman_shape_4_rejected')
    census_fails(lambda b: b['g-1'].__setitem__('kalman_difficulty', np.zeros(3, np.float32)), 'kalman_f4_rejected')
    census_fails(lambda b: b['g-2'].__setitem__('obj_trajs', b['g-2']['obj_trajs'].astype(np.float64)), 'other_key_dtype_rejected')
    census_fails(lambda b: b['g-3'].pop('map_center'), 'missing_key_rejected')
    census_fails(lambda b: b['g-4'].__setitem__('center_objects_id', 'c000') or b['g-4'].__setitem__('scenario_id', 's000'),
                 'duplicate_pair_rejected')

    # pairwise exact comparison
    retained = {g: copy.deepcopy(rec) for g, rec in full.items()}
    by_pair = {(rec['scenario_id'], rec['center_objects_id']): (g, rec) for g, rec in retained.items()}
    ok = V.compare_by_pair(full.items(), lambda p: by_pair[p], by_pair)
    assert ok['ok'] and ok['records_equal'] == 60 and ok['same_group_name'] == 60

    def compare_fails(mutate, label, mutate_full=None, expect_reason=None, **kw):
        ret = copy.deepcopy(retained)
        fa = copy.deepcopy(full)
        mutate(ret)
        if mutate_full:
            mutate_full(fa)
        bp = {(rec['scenario_id'], rec['center_objects_id']): (g, rec) for g, rec in ret.items()}
        res = V.compare_by_pair(fa.items(), lambda p: bp[p], bp, **kw)
        assert not res['ok'], label
        if expect_reason:
            assert expect_reason in json.dumps(res['first_difference']), (label, res['first_difference'])
        out[label] = res['first_difference']
        return res

    def flip(ret):
        ret['g-5']['obj_trajs'].view(np.uint32).flat[17] ^= 1
    compare_fails(flip, 'one_bit_flip_detected', expect_reason='non-NaN bits differ')
    assert full['g-6']['kalman_difficulty'].dtype == np.float64
    compare_fails(lambda ret: ret['g-6'].__setitem__('kalman_difficulty', np.array([-1, -1, -1])),
                  'int_vs_float_kalman_detected', expect_reason='dtype')
    compare_fails(lambda ret: ret['g-8']['center_gt_trajs'].flat.__setitem__(0, -0.0), 'signed_zero_detected',
                  mutate_full=lambda fa: fa['g-8']['center_gt_trajs'].flat.__setitem__(0, 0.0), expect_reason='non-NaN bits differ')
    compare_fails(lambda ret: ret['g-9']['map_polylines'].flat.__setitem__(4, np.nan), 'nan_position_detected',
                  mutate_full=lambda fa: fa['g-9']['map_polylines'].flat.__setitem__(3, np.nan), expect_reason='NaN positions differ')
    a, b = copy.deepcopy(full['g-9']), copy.deepcopy(full['g-9'])
    a['map_polylines'].flat[3] = np.nan
    b['map_polylines'].flat[3] = np.nan
    assert V.record_diff(a, b) == []
    out['nan_same_positions_equal'] = True

    res = compare_fails(lambda ret: ret.__setitem__('g-extra', make_record('s999', 'c999')), 'retained_only_pair_detected')
    assert res['counterpart_only'] == 1
    res = compare_fails(lambda ret: ret.pop('g-10'), 'missing_counterpart_detected')

    # main() end to end with in-memory native datasets
    tmp = Path(tempfile.mkdtemp(prefix='cl65_verify_'))
    try:
        store = {}
        out_dir = tmp / 'product'
        out_dir.mkdir()

        def write_h5(path, records):
            Path(path).write_bytes(pickle.dumps(sorted(records)))  # stand-in file with a real SHA
            for g, rec in records.items():
                store[(str(path), g)] = rec

        r2_h5, ret_h5, sample_h5 = out_dir / '0.h5', tmp / 'retained.h5', tmp / 'sample.h5'
        write_h5(r2_h5, full)
        write_h5(ret_h5, retained)
        sample = {('sg-%d' % k): copy.deepcopy(full['g-%d' % k]) for k in range(0, 60, 6)}
        write_h5(sample_h5, sample)
        (out_dir / 'file_list.pkl').write_bytes(pickle.dumps({g: {'h5_path': str(r2_h5)} for g in full}))
        (out_dir / 'provenance.jsonl').write_text(''.join(json.dumps({'group_name': g, 'scenario_id': rec['scenario_id'],
                                                                      'center_objects_id': rec['center_objects_id']}) + '\n'
                                                          for g, rec in full.items()))
        (tmp / 'retained_prov.jsonl').write_text(''.join(json.dumps({'group_name': g, 'scenario_id': rec['scenario_id'],
                                                                     'center_objects_id': rec['center_objects_id']}) + '\n'
                                                         for g, rec in retained.items()))
        (tmp / 'sample_file_list.pkl').write_bytes(pickle.dumps({g: {'h5_path': '/orig/sample/0.h5'} for g in sample}))

        class FakeDS:
            def __init__(self, file_list):
                self.data_loaded, self.data_loaded_keys = file_list, list(file_list)

            def __len__(self):
                return len(self.data_loaded_keys)

            def __getitem__(self, i):
                key = self.data_loaded_keys[i]
                return copy.deepcopy(store[(self.data_loaded[key]['h5_path'], key)])

            collate_fn = staticmethod(collate)
        V.native_dataset = lambda root, config: FakeDS

        def run_main(label):
            plan = {'verify': {'batch_id': 'b6', 'output_root': str(out_dir), 'e_dir': E_DIR,
                               'writer_sha256': '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c',
                               'unitraj_root': '/unused',
                               'sample': {'h5': {'path': str(sample_h5), 'sha256': sha(sample_h5)},
                                          'file_list': {'path': str(tmp / 'sample_file_list.pkl'), 'sha256': sha(tmp / 'sample_file_list.pkl')},
                                          'compare': True},
                               'retained': {'h5': {'path': str(ret_h5), 'sha256': sha(ret_h5)},
                                            'provenance': {'path': str(tmp / 'retained_prov.jsonl'), 'sha256': sha(tmp / 'retained_prov.jsonl')}}}}
            plan_path = tmp / ('plan_%s.json' % label)
            plan_path.write_text(json.dumps(plan))
            os.environ['CL61_PLAN_SHA256'] = sha(plan_path)
            if (out_dir / 'verification.json').exists():
                (out_dir / 'verification.json').unlink()
            code = V.main(['x', str(plan_path)])
            return code, json.loads((out_dir / 'verification.json').read_text())

        code, res = run_main('pass')
        assert code == 0 and res['status'] == 'PASS', res
        assert res['census']['int_form_kalman']['count'] == 9 and res['retained_comparison']['records_equal'] == 60
        assert res['sample_comparison']['records_equal'] == 10 and res['sample_signature']['int_form_kalman']['count'] == 2
        out['main_pass'] = {'status': res['status'], 'int_form': res['census']['int_form_kalman']['count'],
                            'retained_equal': res['retained_comparison']['records_equal'],
                            'sample_equal': res['sample_comparison']['records_equal'],
                            'sample_int_form': res['sample_signature']['int_form_kalman']['count']}
        store[(str(ret_h5), 'g-11')]['obj_trajs_pos'].flat[0] += np.float32(1.0)
        code, res = run_main('retained_diff')
        assert code == 1 and res['status'] == 'FAIL' and res['retained_comparison']['records_differ'] == 1
        assert res['census']['ok'] and res['sample_comparison']['ok']
        out['main_retained_diff'] = {'status': res['status'], 'first': res['retained_comparison']['first_difference']}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    out['status'] = 'PASS'
    print(json.dumps(out, sort_keys=True, default=str))


if __name__ == '__main__':
    main()
