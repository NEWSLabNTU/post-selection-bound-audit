"""CL v0.72 tests for verify_full_h5.py v2.1 against v2 (cb95728f, unchanged, imported from stage1r2).

1. Lines: ignoring leading whitespace, v2.1 = v2 + inserted lines only (one docstring line, the compare-false branch
   and its `else:`), apart from the VERSION constant.
2. Regression (compare=true): v2 and v2.1 main() on the same fixture (the r2 test fixture: records built with the
   batch-6 reference signature, the real UniTraj collate_fn c190bd89 through the stage-0 stubs, in-memory native
   dataset, real temp files) give verification.json equal field by field except `version`, for: PASS with the retained
   comparison (r2 path), PASS without it (serial-driver path), a sample record that differs, a signature failure.
3. compare=false (dev / batch 1): sample pairs absent from the full product -> not FAIL (v2 on the same input: FAIL);
   §1.1 recorded NOT_APPLICABLE (never PASS); reference signature still sample record 0; census, allowed signature set,
   int-form count/list, collate and duplicate-pair checks still run: a signature mismatch or a duplicate pair -> FAIL."""
import collections
import copy
import hashlib
import importlib.util
import json
import os
import pickle
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
V2_PATH = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\code\verify_full_h5.py')
V21_PATH = ROOT / 'verify_full_h5.py'
V2_SHA = 'cb95728f4dbb733953e082ed13703fa27eff5fb05e37554839496814200c307e'
sys.path.insert(0, r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code\tests')
import test_provenance_patch as T  # noqa: E402  (stage-0 stub loader, unchanged)

REF = json.loads(Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1\evidence\final\files\product'
                      r'\verification.json').read_text(encoding='utf-8'))['reference_signature']
E_DIR = r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E'
WRITER = '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def make_record(rng, sid, cid, int_kalman=False):
    rec = {}
    for key, (dtype, shape) in REF.items():
        if dtype == 'str':
            rec[key] = {'scenario_id': sid, 'center_objects_id': cid}.get(key, 'nuplan')
        elif dtype == '|b1':
            rec[key] = rng.random(shape) > 0.5
        elif dtype == '<i8':
            rec[key] = np.array(rng.integers(0, 5, size=shape), dtype=np.int64)
        else:
            rec[key] = np.array(rng.standard_normal(shape), dtype=np.dtype(dtype))
    rec['kalman_difficulty'] = np.array([-1, -1, -1]) if int_kalman else np.array([1.5, -1, -1.0])
    return rec


def line_check():
    v2 = V2_PATH.read_bytes().decode('utf-8').split('\n')
    v21 = V21_PATH.read_bytes().decode('utf-8').split('\n')
    a, b = [l.strip() for l in v2], [l.strip() for l in v21]
    inserted, changed, j = [], [], 0
    for line in b:
        if j < len(a) and line == a[j]:
            j += 1
        elif j < len(a) and line.startswith('VERSION =') and a[j].startswith('VERSION ='):
            changed.append((a[j], line))
            j += 1
        else:
            inserted.append(line)
    assert j == len(a), 'a v2 line is missing or altered in v2.1'
    assert changed == [("VERSION = 'v2'", "VERSION = 'v2.1'")], changed
    assert len(inserted) == 6 and inserted[0].startswith('v2.1 (CL v0.72)') and inserted[-1] == 'else:', inserted
    return {'v2_lines': len(v2), 'v21_lines': len(v21), 'inserted_lines': inserted, 'changed_lines': changed,
            'v2_lines_preserved_ignoring_indent': len(a)}


def main():
    assert sha(V2_PATH) == V2_SHA
    out = {'line_check': line_check()}
    T.install_stubs()
    base = T.load(T.ORIGINAL, 'cl72_collate_base')
    collate = base.BaseDataset.collate_fn.__get__(base.BaseDataset.__new__(base.BaseDataset))
    V2, V21 = load(V2_PATH, 'verify_v2'), load(V21_PATH, 'verify_v2_1')
    assert V2.VERSION == 'v2' and V21.VERSION == 'v2.1'
    store = {}

    class FakeDS:
        def __init__(self, file_list):
            self.data_loaded, self.data_loaded_keys = file_list, list(file_list)

        def __len__(self):
            return len(self.data_loaded_keys)

        def __getitem__(self, i):
            key = self.data_loaded_keys[i]
            return copy.deepcopy(store[(self.data_loaded[key]['h5_path'], key)])

        collate_fn = staticmethod(collate)
    V2.native_dataset = V21.native_dataset = lambda root, config: FakeDS

    tmp = Path(tempfile.mkdtemp(prefix='cl72_verify_'))
    try:
        def build(label, full, sample, retained=None):
            d = tmp / label
            (d / 'product').mkdir(parents=True)

            def write_h5(path, records):
                Path(path).write_bytes(pickle.dumps(sorted(records)))
                for g, rec in records.items():
                    store[(str(path), g)] = rec
            write_h5(d / 'product/0.h5', full)
            write_h5(d / 'sample.h5', sample)
            (d / 'product/file_list.pkl').write_bytes(pickle.dumps({g: {'h5_path': str(d / 'product/0.h5')} for g in full}))
            (d / 'product/provenance.jsonl').write_text(''.join(json.dumps(
                {'group_name': g, 'scenario_id': r['scenario_id'], 'center_objects_id': r['center_objects_id']}) + '\n'
                for g, r in full.items()))
            (d / 'sample_file_list.pkl').write_bytes(pickle.dumps({g: {'h5_path': '/orig/sample/0.h5'} for g in sample}))
            plan = {'batch_id': label, 'output_root': str(d / 'product'), 'e_dir': E_DIR, 'writer_sha256': WRITER,
                    'unitraj_root': '/unused',
                    'sample': {'h5': {'path': str(d / 'sample.h5'), 'sha256': sha(d / 'sample.h5')},
                               'file_list': {'path': str(d / 'sample_file_list.pkl'), 'sha256': sha(d / 'sample_file_list.pkl')}}}
            if retained is not None:
                write_h5(d / 'retained.h5', retained)
                (d / 'retained_prov.jsonl').write_text(''.join(json.dumps(
                    {'group_name': g, 'scenario_id': r['scenario_id'], 'center_objects_id': r['center_objects_id']}) + '\n'
                    for g, r in retained.items()))
                plan['retained'] = {'h5': {'path': str(d / 'retained.h5'), 'sha256': sha(d / 'retained.h5')},
                                    'provenance': {'path': str(d / 'retained_prov.jsonl'), 'sha256': sha(d / 'retained_prov.jsonl')}}
            return d, plan

        def run(module, d, plan, compare):
            p = dict(plan, sample=dict(plan['sample'], compare=compare))
            plan_path = d / ('plan_%s_%s.json' % (module.VERSION, compare))
            plan_path.write_text(json.dumps({'verify': p}))
            os.environ['CL61_PLAN_SHA256'] = sha(plan_path)
            ver = d / 'product/verification.json'
            if ver.exists():
                ver.unlink()  # test scratch product only
            code = module.main(['x', str(plan_path)])
            return code, json.loads(ver.read_text())

        rng = np.random.default_rng(11)
        pairs = [('s%03d' % i, 'c%03d' % j) for i in range(15) for j in range(3)]
        full = {('g-%d' % k): make_record(rng, s, c, int_kalman=(k % 7 == 0)) for k, (s, c) in enumerate(pairs)}
        sample = {('sg-%d' % k): copy.deepcopy(full['g-%d' % k]) for k in range(0, 45, 5)}

        # 2. regression, compare=true: v2.1 == v2 except `version`
        cases = {'pass_with_retained': (full, sample, {g: copy.deepcopy(r) for g, r in full.items()}),
                 'pass_serial_path': (full, sample, None)}
        diff_sample = copy.deepcopy(sample)
        diff_sample['sg-5']['obj_trajs'].view(np.uint32).flat[3] ^= 1
        cases['sample_record_differs'] = (full, diff_sample, None)
        bad_full = copy.deepcopy(full)
        bad_full['g-4']['kalman_difficulty'] = np.zeros(4)
        cases['signature_failure'] = (bad_full, sample, None)
        regression = {}
        for label, (f, s, r) in cases.items():
            d, plan = build('reg_' + label, f, s, r)
            c2, o2 = run(V2, d, plan, True)
            c21, o21 = run(V21, d, plan, True)
            assert o2.pop('version') == 'v2' and o21.pop('version') == 'v2.1'
            assert c2 == c21 and o2 == o21, label
            regression[label] = {'status': o21['status'], 'returncode': c21, 'fields_compared': sorted(o21),
                                 'equal_except_version': True}
        assert regression['pass_with_retained']['status'] == regression['pass_serial_path']['status'] == 'PASS'
        assert regression['sample_record_differs']['status'] == regression['signature_failure']['status'] == 'FAIL'
        out['regression_compare_true'] = regression

        # 3. compare=false: a dev-like product whose pairs never occur in the (batch-6) sample
        dev = {('d-%d' % k): make_record(rng, 'dev%03d' % k, 'ego' if k % 3 == 0 else 'v%d' % k, int_kalman=(k % 5 == 0))
               for k in range(30)}
        d, plan = build('nocompare', dev, sample)
        c21, o21 = run(V21, d, plan, False)
        assert c21 == 0 and o21['status'] == 'PASS', o21
        assert o21['section_1_1'] == 'NOT_APPLICABLE' and o21['sample_comparison'] == 'NOT_APPLICABLE'
        assert o21['reference_signature'] == V21.signature(sample['sg-0'])
        assert o21['census']['ok'] and o21['census']['records'] == 30 and o21['census']['signature_allowed'] == 30
        assert o21['census']['collated'] == 30 and o21['census']['duplicate_pairs'] == 0
        assert o21['census']['int_form_kalman']['count'] == 6 and len(o21['census']['int_form_kalman']['records']) == 6
        assert o21['sample_signature']['records'] == len(sample)
        c2, o2 = run(V2, d, plan, False)
        assert c2 == 1 and o2['status'] == 'FAIL' and o2['sample_comparison']['no_counterpart'] == len(sample)
        out['compare_false_no_counterpart'] = {
            'v2_1': {'status': o21['status'], 'section_1_1': o21['section_1_1'], 'sample_comparison': o21['sample_comparison'],
                     'census_records': 30, 'int_form': 6},
            'v2_same_input': {'status': o2['status'], 'no_counterpart': o2['sample_comparison']['no_counterpart']}}
        for label, mutate in (('signature_mismatch_fails', lambda r: r['d-4'].__setitem__('kalman_difficulty', np.zeros(3, np.float32))),
                              ('other_key_dtype_fails', lambda r: r['d-5'].__setitem__('obj_trajs', r['d-5']['obj_trajs'].astype(np.float64))),
                              ('duplicate_pair_fails', lambda r: r['d-7'].update(scenario_id='dev006', center_objects_id='ego'))):
            bad = copy.deepcopy(dev)
            mutate(bad)
            d, plan = build('nocompare_' + label, bad, sample)
            c, o = run(V21, d, plan, False)
            assert c == 1 and o['status'] == 'FAIL' and o['section_1_1'] == 'NOT_APPLICABLE' and not o['census']['ok'], label
            out[label] = o['census']['first_failure'] or {'duplicate_pairs': o['census']['duplicate_pairs']}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    out['v2_sha256'], out['v2_1_sha256'] = V2_SHA, sha(V21_PATH)
    out['status'] = 'PASS'
    print(json.dumps(out, sort_keys=True, indent=1, default=str))


if __name__ == '__main__':
    main()
