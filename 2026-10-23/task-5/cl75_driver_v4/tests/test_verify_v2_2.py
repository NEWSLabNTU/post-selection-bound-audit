"""CL v0.75 tests for verify_full_h5.py v2.2 against v2.1 (ba6e0e53, CL v0.72, unchanged).
1. Diff: v2.2 = v2.1 + two docstring lines + one `report = ...` line; changed lines only VERSION and the `open(...)`
   target of the report.  No judgement line changed.
2. Regression: for every v2.1 test fixture (compare=true: PASS with retained comparison, PASS serial path, sample
   record differs, signature failure; compare=false: dev-like product) v2.1 and v2.2 main() give verification.json
   equal field by field except `version`, and the same return code.
3. report_path: the report lands at the given path, the product dir gets no verification.json, content equal to
   the default-path run; an existing report_path is never overwritten (open 'xb')."""
import copy
import difflib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
V21_DIR = Path(r'D:\Codex\2026-10-23\task-5\cl63_serial_driver')
sys.path.insert(0, str(V21_DIR / 'tests'))
import test_verify_v2_1 as T21  # noqa: E402  (harness: fixtures, stub loader, FakeDS)

V21_PATH = V21_DIR / 'verify_full_h5.py'
V22_PATH = V4 / 'verify_full_h5.py'
V21_SHA = 'ba6e0e534e725d27522192bbdbad8fc9de64be9e13683fdc780361053fa6f89b'


def diff_check():
    a = V21_PATH.read_text(encoding='utf-8').split('\n')
    b = V22_PATH.read_text(encoding='utf-8').split('\n')
    removed, added = [], []
    for line in difflib.ndiff(a, b):
        if line.startswith('- '):
            removed.append(line[2:])
        elif line.startswith('+ '):
            added.append(line[2:])
    assert removed == ["VERSION = 'v2.1'", "    with open(output / 'verification.json', 'xb') as handle:"], removed
    assert added == ['v2.2 (CL v0.75): optional plan.verify.report_path (residual acceptance writes the report outside the read-only',
                     'product dir); every check and the report content are unchanged.',
                     "VERSION = 'v2.2'",
                     "    report = Path(plan['report_path']) if plan.get('report_path') else output / 'verification.json'  # v2.2",
                     '    with open(report, \'xb\') as handle:'], added
    return {'removed': removed, 'added': added, 'v21_lines': len(a), 'v22_lines': len(b)}


def main():
    assert T21.sha(V21_PATH) == V21_SHA
    out = {'diff': diff_check()}
    T21.T.install_stubs()
    base = T21.T.load(T21.T.ORIGINAL, 'cl75_collate_base')
    collate = base.BaseDataset.collate_fn.__get__(base.BaseDataset.__new__(base.BaseDataset))
    V21, V22 = T21.load(V21_PATH, 'verify_v2_1'), T21.load(V22_PATH, 'verify_v2_2')
    assert V21.VERSION == 'v2.1' and V22.VERSION == 'v2.2'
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
    V21.native_dataset = V22.native_dataset = lambda root, config: FakeDS
    import pickle
    tmp = Path(tempfile.mkdtemp(prefix='cl75_verify_'))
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
            plan = {'batch_id': label, 'output_root': str(d / 'product'), 'e_dir': T21.E_DIR, 'writer_sha256': T21.WRITER,
                    'unitraj_root': '/unused',
                    'sample': {'h5': {'path': str(d / 'sample.h5'), 'sha256': T21.sha(d / 'sample.h5')},
                               'file_list': {'path': str(d / 'sample_file_list.pkl'), 'sha256': T21.sha(d / 'sample_file_list.pkl')}}}
            if retained is not None:
                write_h5(d / 'retained.h5', retained)
                (d / 'retained_prov.jsonl').write_text(''.join(json.dumps(
                    {'group_name': g, 'scenario_id': r['scenario_id'], 'center_objects_id': r['center_objects_id']}) + '\n'
                    for g, r in retained.items()))
                plan['retained'] = {'h5': {'path': str(d / 'retained.h5'), 'sha256': T21.sha(d / 'retained.h5')},
                                    'provenance': {'path': str(d / 'retained_prov.jsonl'), 'sha256': T21.sha(d / 'retained_prov.jsonl')}}
            return d, plan

        def run(module, d, plan, compare, report_path=None):
            p = dict(plan, sample=dict(plan['sample'], compare=compare))
            if report_path:
                p['report_path'] = str(report_path)
            plan_path = d / ('plan_%s_%s_%s.json' % (module.VERSION, compare, bool(report_path)))
            plan_path.write_text(json.dumps({'verify': p}))
            os.environ['CL61_PLAN_SHA256'] = T21.sha(plan_path)
            ver = Path(report_path) if report_path else d / 'product/verification.json'
            if ver.exists():
                ver.unlink()  # test scratch only
            code = module.main(['x', str(plan_path)])
            return code, json.loads(ver.read_text())

        rng = np.random.default_rng(11)
        pairs = [('s%03d' % i, 'c%03d' % j) for i in range(15) for j in range(3)]
        full = {('g-%d' % k): T21.make_record(rng, s, c, int_kalman=(k % 7 == 0)) for k, (s, c) in enumerate(pairs)}
        sample = {('sg-%d' % k): copy.deepcopy(full['g-%d' % k]) for k in range(0, 45, 5)}
        cases = {'pass_with_retained': (full, sample, {g: copy.deepcopy(r) for g, r in full.items()}, True),
                 'pass_serial_path': (full, sample, None, True)}
        diff_sample = copy.deepcopy(sample)
        diff_sample['sg-5']['obj_trajs'].view(np.uint32).flat[3] ^= 1
        cases['sample_record_differs'] = (full, diff_sample, None, True)
        bad_full = copy.deepcopy(full)
        bad_full['g-4']['kalman_difficulty'] = np.zeros(4)
        cases['signature_failure'] = (bad_full, sample, None, True)
        dev = {('d-%d' % k): T21.make_record(rng, 'dev%03d' % k, 'ego' if k % 3 == 0 else 'v%d' % k, int_kalman=(k % 5 == 0))
               for k in range(30)}
        cases['compare_false_dev'] = (dev, sample, None, False)
        regression = {}
        for label, (f, s, r, compare) in cases.items():
            d, plan = build('reg_' + label, f, s, r)
            c21, o21 = run(V21, d, plan, compare)
            c22, o22 = run(V22, d, plan, compare)
            assert o21.pop('version') == 'v2.1' and o22.pop('version') == 'v2.2'
            assert c21 == c22 and o21 == o22, label
            regression[label] = {'status': o22['status'], 'returncode': c22, 'compare': compare,
                                 'fields_compared': len(o22), 'equal_except_version': True}
        assert regression['pass_with_retained']['status'] == regression['pass_serial_path']['status'] == 'PASS'
        assert regression['sample_record_differs']['status'] == regression['signature_failure']['status'] == 'FAIL'
        assert regression['compare_false_dev']['status'] == 'PASS'
        out['regression_v2_1_vs_v2_2'] = regression

        d, plan = build('report_path', full, sample, None)
        acc = d / 'acceptance'
        acc.mkdir()
        c_default, o_default = run(V22, d, plan, True)
        (d / 'product/verification.json').unlink()  # test scratch only
        c_path, o_path = run(V22, d, plan, True, report_path=acc / 'verification.json')
        assert c_default == c_path == 0 and o_default == o_path
        assert not (d / 'product/verification.json').exists() and (acc / 'verification.json').exists()
        p = dict(plan, sample=dict(plan['sample'], compare=True), report_path=str(acc / 'verification.json'))
        plan_path = d / 'plan_exists.json'
        plan_path.write_text(json.dumps({'verify': p}))
        os.environ['CL61_PLAN_SHA256'] = T21.sha(plan_path)
        try:
            V22.main(['x', str(plan_path)])
            raise AssertionError('an existing report was overwritten')
        except FileExistsError:
            pass
        out['report_path'] = {'written_at_report_path': True, 'product_has_no_report': True,
                              'content_equal_to_default_path': True, 'existing_report_not_overwritten': True}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    out['v2_1_sha256'], out['v2_2_sha256'] = V21_SHA, T21.sha(V22_PATH)
    out['status'] = 'PASS'
    print(json.dumps(out, sort_keys=True, indent=1, default=str))


if __name__ == '__main__':
    main()
