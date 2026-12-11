"""CL v0.76.2 stage A item 3, checker non-success path evidence.

(i)   The real batch-8 checker.stdout.json (local copy of the v0.72 retrieval, 4,932,638 B, SHA registered in
      launch_v0_72\\evidence\\final\\SSH_EXIT.json): the real checker exited 1 and still wrote every comparison field.
      Reported: byte offsets / values of the missing / extra (unexpected) / duplicates / unmapped fields.
(ii)  The real expected_set.py (99d29000, the deployment-set copy) over 6 real local ScenarioNet nuPlan scenes
      (extended to 81 frames as in the v0.75 rehearsal) through its real worker -> checker interface; the checker is
      the v0.75 rehearsal stand-in, made to exit 1 with a mismatch report: S missing one; H extra one.  Then the
      supplement tool's own (c1)-(c6) code runs on the produced expected_set.json.
(iii') The same two cases with the REAL checker corrected_target_gate.py (dee55254, unchanged) and its real
      frozen_sample_expectations.py (1181c0ed); only the H5 reader is a stand-in: this machine has no h5py (and
      installing it would be a download), so no real H5 fixture can be built.  The stand-in h5py.File reads a JSON
      record list and exposes groups whose scenario_id / center_objects_id datasets return bytes, the access pattern
      of the checker's native_h5 branch (L130-L133).  This does NOT cover the real H5 read of the full call chain.
Shell parts (supervisor, Landlock, exit proof) are not exercised here (see the Landlock and flow tests).
Run with python -B; temporary files only under a fresh temp dir."""
import copy
import hashlib
import json
import os
import pickle
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
CL76 = HERE.parent
DEPLOY = CL76 / 'deploy' / 'task_CL76_supplement_v1'
T5 = Path(r'D:\Codex\2026-10-23\task-5')
B8_STDOUT = T5 / r'cl63_serial_driver\launch_v0_72\evidence\final\files\data\h5\train-s02-batch-0008-autobot-full\checker.stdout.json'
B8_SSH_EXIT = T5 / r'cl63_serial_driver\launch_v0_72\evidence\final\SSH_EXIT.json'
sys.path.insert(0, str(T5 / r'cl75_driver_v4\tests'))
import rehearsal_env as RE  # noqa: E402  (read-only import; -B: no bytecode written there)
sys.path.insert(0, str(DEPLOY))
import serial_driver as S  # noqa: E402
import supplement_committed as SC  # noqa: E402

BATCH = 'train-s02-batch-0006'
H5_STANDIN = '''"""Local stand-in for h5py (NOT h5py): File(path) reads a JSON record list written by the test."""
import json


class _Dataset:
    def __init__(self, value):
        self._value = value

    def __getitem__(self, key):
        if key != ():
            raise KeyError(key)
        return self._value.encode("utf-8")


class _Group(dict):
    pass


class File:
    def __init__(self, path, mode="r"):
        if mode != "r":
            raise ValueError("stand-in is read-only")
        with open(path, "rb") as handle:
            doc = json.loads(handle.read().decode("utf-8"))
        self._groups = {}
        for i, r in enumerate(doc["records"]):
            self._groups["g%06d" % i] = _Group(scenario_id=_Dataset(r["scenario_id"]),
                                               center_objects_id=_Dataset(r["center_objects_id"]))

    def values(self):
        return list(self._groups.values())

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False
'''


def sha_bytes(b): return hashlib.sha256(b).hexdigest()


def sha_file(p): return sha_bytes(Path(p).read_bytes())


def binding(path, data):
    Path(path).write_bytes(data)
    return {'path': str(path), 'sha256': sha_bytes(data)}


def evidence_i():
    raw = B8_STDOUT.read_bytes()
    reg = next(x for x in json.loads(B8_SSH_EXIT.read_text(encoding='utf-8'))['unpacked']
               if x.get('local', '').endswith('train-s02-batch-0008-autobot-full/checker.stdout.json'))
    assert reg['sha256'] == sha_bytes(raw) and reg['bytes'] == len(raw) == 4932638
    doc = json.loads(raw)
    text = raw.decode('utf-8')
    fields = {}
    for key, meaning in (('status', 'checker verdict'), ('missing_count', 'missing (S \\ H in the supplement)'),
                         ('unexpected_count', 'extra (H \\ S)'), ('duplicate_identity_count', 'duplicates'),
                         ('unmapped_count', 'unmapped'), ('targets_expected', 'expected targets'),
                         ('targets_actual', 'actual targets'), ('identity_count_table', 'per-identity expected/actual rows'),
                         ('scene_sdc_status', 'scene SDC status'), ('checker_execution', 'code / plan binding')):
        token = '"%s": ' % key
        off = text.find(token)
        val = doc.get(key)
        fields[key] = {'meaning': meaning, 'byte_offset': len(text[:off].encode('utf-8')) if off >= 0 else None,
                       'value': val if key not in ('identity_count_table',) else {'rows': len(val)}}
    table = doc['identity_count_table']
    extra_rows = [r for r in table if r['actual'] > r['expected']]
    missing_rows = [r for r in table if r['actual'] < r['expected']]
    return {'path': str(B8_STDOUT), 'bytes': len(raw), 'sha256': sha_bytes(raw),
            'registered_in': str(B8_SSH_EXIT), 'registered_sha256': (reg or {}).get('sha256'),
            'registered_bytes': (reg or {}).get('bytes'), 'top_level_keys': sorted(doc), 'fields': fields,
            'checker_code_sha256': doc['checker_execution']['code_sha256'],
            'rows_actual_gt_expected': extra_rows[:5], 'rows_actual_lt_expected': missing_rows[:5],
            'note': 'the checker names extra "unexpected_count" and duplicates "duplicate_identity_count"; there is no '
                    'field literally named "extra" or "duplicates"'}


class Fixture:
    """6 real scenes (81 frames), real recording ids from log_name; product dir with identities.json,
    checker_plan.json (identities, target_artifact native_h5, a_targets) and a 0.h5 record list."""

    def __init__(self, tmp, real_checker):
        self.tmp = Path(tmp)
        self.stubs = RE.build_stubs(self.tmp / 'stubs')
        (self.stubs / 'h5py/__init__.py').write_text(H5_STANDIN)
        sys.path.insert(0, str(self.stubs))
        from metadrive.scenario.scenario_description import ScenarioDescription as SD
        self.unitraj = RE.build_unitraj(self.tmp / 'unitraj')
        self.e_dir = self.tmp / 'E'
        shutil.copytree(RE.E_SRC, self.e_dir)
        if not real_checker:
            (self.e_dir / 'corrected_target_gate.py').write_text(RE.STUB_CHECKER)
        self.code = self.tmp / 'code'
        self.code.mkdir()
        for n in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py'):
            shutil.copy(DEPLOY / n, self.code / n)
        self.product = self.tmp / 'product'
        self.product.mkdir()
        sroot = self.tmp / 'scenes/index'
        sroot.mkdir(parents=True)
        scenes, mapping, self.keys, self.sids, cb_rows = [], {}, [], [], []
        for k, src in enumerate(RE.SCENES):
            data = pickle.load(open(src, 'rb'))
            RE.extend_to_81(data, SD)
            sid = str(data['metadata']['scenario_id'])
            rid = '_'.join(str(data['metadata']['log_name']).split('_')[:2])
            sdir = self.tmp / 'scenes/recordings' / ('%06d' % k) / 'scenarios'
            sdir.mkdir(parents=True)
            name = 'sd_nuplan_v1.1_%s.pkl' % sid
            dst = sdir / name
            dst.write_bytes(pickle.dumps(data, protocol=pickle.HIGHEST_PROTOCOL))
            key = (rid, 1600000000000000 + k * 2000000)
            self.keys.append(key)
            self.sids.append(sid)
            scenes.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': sid,
                           'export_name': name, 'path': os.path.normpath(str(dst)), 'sha256': sha_file(dst)})
            mapping[name] = os.path.relpath(str(sdir), str(sroot))
            cb_rows.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'start_token': sid,
                            'expected_timestamps_sha256': sha_bytes(b'ts%d' % k), 'actual_anchor_token': 'tok%d' % k})
        self.inputs = self.tmp / 'inputs'
        self.inputs.mkdir()
        self.manifest = binding(sroot / 'scene_manifest.json', json.dumps({'batch_id': BATCH, 'scenes': scenes}).encode())
        self.mapping = binding(sroot / 'dataset_mapping.pkl', pickle.dumps(mapping))
        self.identity = binding(self.inputs / 'cb.json', json.dumps({'batch_id': BATCH, 'schema': 'task-d-train-c-bound-v0.1',
                                                                    'rows': cb_rows}).encode())
        self.ident_file = binding(self.product / 'identities.json', json.dumps([list(k) for k in self.keys]).encode())
        self.ego = binding(self.inputs / 'a_ego_exclusions.json', json.dumps({'rows': []}).encode())
        self.scenario_root = str(sroot)
        self.set_a({})
        self.set_h([])

    def set_a(self, ids_by_key):
        rows = []
        for k, key in enumerate(self.keys):
            ids = sorted(ids_by_key.get(key, []), key=lambda x: x.encode())
            rows.append({'vehicle_day': 'd', 'recording_id': key[0], 'anchor_id': 'a%d' % k, 'nominal_grid_timestamp_us': key[1],
                         'actual_anchor_timestamp_us': key[1], 'actual_anchor_token': 'tok%d' % k, 'member_path': 'm',
                         'eligible_vehicle_target_count': len(ids), 'eligible_vehicle_track_ids_json': json.dumps(ids, separators=(',', ':')),
                         'cache_key': 'c', 'cache_namespace_sha256': 'n', 'model_timestamps_sha256': sha_bytes(b'ts%d' % k)})
        name = 'A_%d.csv.gz' % len(list(self.inputs.glob('A_*.csv.gz')))
        self.a_targets = binding(self.inputs / name, RE.deterministic_gzip_csv(rows))

    def set_h(self, triples):
        """0.h5 stand-in record list: (scenario_id, center_objects_id) per H identity."""
        sid = dict(zip(self.keys, self.sids))
        recs = [{'scenario_id': sid[(r, t)], 'center_objects_id': c} for r, t, c in triples]
        p = self.product / '0.h5'
        if p.exists():
            p.chmod(0o666)
        h5 = binding(p, json.dumps({'records': recs}).encode())
        cp = self.product / 'checker_plan.json'
        cp.write_text(json.dumps({'mode': 'READ_ONLY_PRODUCTION', 'batches': [
            {'identities': self.ident_file, 'target_artifact': {**h5, 'format': 'native_h5'}, 'a_targets': self.a_targets}]}))

    def plan(self, output):
        usha = {rel: sha_file(self.unitraj / rel) for rel in ('unitraj/datasets/autobot_dataset.py', 'unitraj/datasets/base_dataset.py')}
        return {'schema': 'cl75-expect-plan-v1', 'batch_id': BATCH, 'role': 'SUPP_EXPECT', 'shell': {},
                'expect': {'batch_id': BATCH, 'python': sys.executable, 'code_dir': str(self.code),
                           'code_sha256': {n: sha_file(self.code / n) for n in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py')},
                           'unitraj_root': str(self.unitraj), 'unitraj_source_sha256': usha, 'e_dir': str(self.e_dir),
                           'writer_sha256': sha_file(self.e_dir / 'run_dynamic_autobot_sample.py'),
                           'metadrive_sha256': sha_file(self.stubs / 'metadrive/scenario/scenario_description.py'),
                           'checker_sha256': sha_file(self.e_dir / 'corrected_target_gate.py'), 'checker_timeout_seconds': 600,
                           'scene_manifest': self.manifest, 'dataset_mapping': self.mapping, 'a_targets': self.a_targets,
                           'identity_binding': self.identity, 'scenario_root': self.scenario_root,
                           'product_dir': str(self.product), 'output': str(output)}}

    def run(self, label, env_extra=None):
        out = self.tmp / ('expected_set_%s.json' % label)
        plan_path = self.tmp / ('plan_%s.json' % label)
        raw = json.dumps(self.plan(out), sort_keys=True).encode()
        plan_path.write_bytes(raw)
        env = {**os.environ, 'CL61_PLAN_SHA256': sha_bytes(raw), 'CL61_WORK': str(self.tmp / ('work_' + label)),
               'CL75_TEST_EXPECTED_OUTPUT': str(out), 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
               'OPENBLAS_NUM_THREADS': '1', 'CUDA_VISIBLE_DEVICES': '', 'PYTHONPATH': str(self.stubs),
               'PYTHONDONTWRITEBYTECODE': '1', **(env_extra or {})}
        cp = subprocess.run([sys.executable, '-B', '-c', RE.LAUNCH, str(self.stubs), str(self.code / 'expected_set.py'),
                             str(plan_path)], env=env, capture_output=True, text=True, timeout=1800)
        return cp, out, sha_bytes(raw)

    def bcfg(self):
        return {'batch_id': BATCH, 'expected_scene_count': len(self.keys), 'scene_manifest': self.manifest,
                'a_targets': self.a_targets, 'identity_binding': self.identity,
                'metadrive_sha256': sha_file(self.stubs / 'metadrive/scenario/scenario_description.py'),
                'code_sha256': {n: sha_file(self.code / n) for n in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py')},
                'a_ego_exclusions': self.ego}


def driver_checks(fx, cp, out, plan_sha):
    rx = fx.tmp / ('rx_%s.json' % out.stem)
    rx.write_text(json.dumps({'status': 'WORKER_EXIT_0', 'sampled': {'memory.swap.current_max': 0}, 'cgroup_final': {
        'memory.events': 'oom 0\noom_kill 0', 'memory.swap.current': '0', 'memory.swap.peak': '0'}}))
    run = {'returncode': cp.returncode, 'receipt_path': str(rx)}  # shell stand-in: the worker ran directly
    steps = []
    c, judge, es = SC.checks_c1_c6(fx.bcfg(), {'output_root': str(fx.product), 'a_targets': fx.a_targets}, out, plan_sha,
                                   run, {'ok': True}, steps)
    c['c7'] = {'ok': True, 'note': 'not exercised here (no product identity in this fixture); see the flow test'}
    result, reasons = SC.map_result(c)
    return c, judge, es, steps, result, reasons


def summary(c, es, steps, result, reasons, judge):
    chk = es['checker']
    return {'steps': steps, 'result': result, 'reasons': reasons,
            'c_ok': {k: c[k]['ok'] for k in ('c1', 'c2', 'c3', 'c4', 'c5', 'c6')},
            'c1_failed_items': {**{k: v for k, v in (c['c1']['s_binding'] or {}).items() if not v},
                                **({'expect_invalid': c['c1']['expect_invalid']} if c['c1']['expect_invalid'] else {}),
                                **{'shell:' + k: v for k, v in c['c1']['shell'].items() if not v}},
            'H_vs_S': {k: c['c5'][k] for k in ('missing', 'extra', 'duplicates', 'unmapped')},
            'H_vs_A': {k: c['c4'][k] for k in ('H_minus_A', 'A_minus_H', 'duplicates', 'unmapped')},
            'missing_items': c['c5']['missing_items'], 'extra_items': c['c5']['extra_items'],
            'expected_set_has': {'S': es.get('S'), 'anchors_with_s_and_erecalc': all('s_ids' in a and 'erecalc_ids' in a for a in es['anchors']),
                                 'membership': es['membership']['mismatch_count'], 'numeric_tracks_compared': es['numeric']['tracks_compared'],
                                 'checker_returncode': chk['returncode'], 'checker_status': (chk['stdout_json'] or {}).get('status'),
                                 'checker_counts': {k: (chk['stdout_json'] or {}).get(k) for k in (
                                     'missing_count', 'unexpected_count', 'duplicate_identity_count', 'unmapped_count',
                                     'targets_expected', 'targets_actual')},
                                 'checker_code_sha256': ((chk['stdout_json'] or {}).get('checker_execution') or {}).get('code_sha256'),
                                 'time_points': es['order']},
            'judge_expected_statuses_report_only': (judge or {}).get('statuses')}


def assert_complete(es, c, steps, kind):
    assert steps == ['c1', 'c2', 'c3', 'c4', 'c5', 'c6'], steps
    assert es['S']['triples'] > 0 and es['anchors'] and 'membership' in es and 'numeric' in es
    o = es['order']
    assert o['s_scan_done_unix_ns'] <= o['s_inputs_bound_unix_ns'] <= o['checker_started_unix_ns'] <= o['checker_ended_unix_ns']
    assert es['checker']['returncode'] == 1 and es['checker']['stdout_json']['status'] == 'FAIL'
    if kind == 'drop':
        assert (c['c5']['missing'], c['c5']['extra']) == (1, 0), c['c5']
        assert es['checker']['stdout_json']['missing_count'] == 1
    else:
        assert (c['c5']['missing'], c['c5']['extra']) == (0, 1), c['c5']
        assert es['checker']['stdout_json']['unexpected_count'] == 1
    assert c['c5']['duplicates'] == 0 and c['c5']['unmapped'] == 0
    assert c['c2']['ok'] and c['c3']['ok']


def run_cases(real_checker):
    tmp = tempfile.mkdtemp(prefix='cl76_chk_%s_' % ('real' if real_checker else 'stub'))
    out = {}
    try:
        fx = Fixture(tmp, real_checker)
        cp, es_path, psha = fx.run('learn_s')          # first pass: S from the real filter (A empty)
        assert cp.returncode == 0, cp.stdout[-2000:] + cp.stderr[-2000:]
        es = json.loads(Path(es_path).read_text(encoding='utf-8'))
        s_by_key = {(a['recording_id'], int(a['actual_anchor_timestamp_us'])): a['s_ids'] for a in es['anchors']}
        s_triples = sorted((k[0], k[1], t) for k, ids in s_by_key.items() for t in ids)
        fx.set_a(s_by_key)                              # A = S (registered v3 H = A)
        drop = next(t for t in s_triples if t[2] != 'ego')
        extra = (s_triples[0][0], s_triples[0][1], 'cl76-extra-track')
        cases = {'S_missing_one': ('drop', [t for t in s_triples if t != drop], {'CL75_TEST_H_DROP': drop[2]}),
                 'H_extra_one': ('extra', s_triples + [extra], {'CL75_TEST_H_EXTRA': extra[2]})}
        if real_checker:
            cases = {'baseline_H_equals_S': ('pass', s_triples, {}), **cases}
        for label, (kind, h, env_extra) in cases.items():
            fx.set_h(h)
            cp, es_path, psha = fx.run(label, env_extra=None if real_checker else env_extra)
            assert cp.returncode == 0, (label, cp.stdout[-1500:], cp.stderr[-1500:])
            c, judge, es, steps, result, reasons = driver_checks(fx, cp, es_path, psha)
            if kind == 'pass':
                assert es['checker']['returncode'] == 0 and es['checker']['stdout_json']['status'] == 'PASS', es['checker']['stderr_tail']
                assert c['c5']['missing'] == c['c5']['extra'] == 0 and result == 'CONSISTENT', (result, reasons, c['c1'])
            else:
                assert_complete(es, c, steps, kind)
                assert result == 'BLOCKED'
            out[label] = summary(c, es, steps, result, reasons, judge)
        out['_fixture'] = {'scenes': len(fx.keys), 'S_triples': len(s_triples), 'dropped': list(drop), 'extra': list(extra),
                           'checker_file_sha256': sha_file(fx.e_dir / 'corrected_target_gate.py'),
                           'frozen_sample_expectations_sha256': sha_file(fx.e_dir / 'frozen_sample_expectations.py'),
                           'expected_set_py_sha256': sha_file(fx.code / 'expected_set.py'),
                           'h5py': 'stand-in (JSON record list), not h5py' if real_checker else 'not used by the stand-in checker'}
        return out
    finally:
        sys.path[:] = [p for p in sys.path if not p.startswith(tmp)]
        for mod in [m for m in sys.modules if m == 'h5py' or m.startswith('metadrive') or m.startswith('scenarionet')]:
            sys.modules.pop(mod, None)
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    res, status = {}, {}
    for name, fn in (('i_batch8_real_checker_stdout', evidence_i),
                     ('ii_real_worker_stand_in_checker', lambda: run_cases(False)),
                     ('iii_prime_real_checker_h5py_stand_in', lambda: run_cases(True))):
        try:
            res[name] = fn()
            status[name] = 'PASS'
        except Exception as exc:
            import traceback
            status[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-1500:])
    out = {'cases': status, 'details': res, 'status': 'PASS' if all(v == 'PASS' for v in status.values()) else 'FAIL',
           'iii_real_h5_fixture': 'NOT DONE: no h5py on this machine (installing it would be a download); the real '
                                  'H5 read of the full call chain is not covered by local evidence'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
