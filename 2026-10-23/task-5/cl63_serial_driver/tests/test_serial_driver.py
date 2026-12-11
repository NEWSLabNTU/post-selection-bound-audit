"""Local tests of serial_driver.py (stage-0 style): the real ledger code cross_stage_ledger.py 81af7620 as an
in-process LedgerScheduler on a temp SQLite behind a fake socket client, the real stage-0 d_parent/shared_budget
(unchanged), and fake shells that write what the real supervisor/writer/verifier/filter-confirmation would.
Only launch_shell / exit_proof (Linux /proc + systemd) and os.statvfs are replaced.  No server, no socket."""
import ast
import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
C_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C')
S1R2_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\code')
S0_FILES = ['d_parent.py', 'run_full_autobot_h5.py', 'base_dataset_provenance.py', 'shared_budget.py', 'ledger_client.py']
OWN_FILES = ['serial_driver.py', 'dev_filter_confirm.py', 'verify_full_h5.py']   # verify_full_h5.py = v2.1 (CL v0.72)
R2_FILES = ['supervisor.py']                                                      # supervisor v2 (CL v0.65 r2)
EVENTS = 'low 0\nhigh 0\nmax 0\noom 0\noom_kill 0\noom_group_kill 0'
ORDER = (['train-s02-batch-%04d' % n for n in range(7, 21)] + ['dev-v1']
         + ['train-s02-batch-%04d' % n for n in range(2, 6)] + ['train-s02-batch-0001'])   # CL v0.66 order
B1 = 'train-s02-batch-0001'
OLD_HELD = '973eb53b534e4845af2ae608751484f2'
EXTERNAL = 42_422_243_329
CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
DEV_SCENES = 5


def sha(b): return hashlib.sha256(b).hexdigest()


def sha_path(p): return sha(Path(p).read_bytes())


def binding(path, data):
    Path(path).write_bytes(data)
    return {'path': str(path), 'sha256': sha(data)}


class Env:
    """One isolated project: code dir, temp ledger, inputs, config.  behaviors[(batch_id, role)] = name."""

    def __init__(self, name, behaviors=None):
        self.tmp = Path(tempfile.mkdtemp(prefix='cl63_%s_' % name)).resolve()
        self.behaviors = dict(behaviors or {})
        self.free = {'v': 8_108_787_752_960}
        self.authorize_calls = []
        code = self.tmp / 'code'
        code.mkdir()
        for n in S0_FILES:
            shutil.copy(S0_CODE / n, code / n)
        for n in OWN_FILES:
            shutil.copy(ROOT / n, code / n)
        for n in R2_FILES:
            shutil.copy(S1R2_CODE / n, code / n)
        self.code = code
        self.root = self.tmp / 'project'
        (self.root / 'data/h5').mkdir(parents=True)
        self.control = self.root / 'runtime/task_CL63_h5_serial'
        self.control.mkdir(parents=True)
        inputs = self.tmp / 'inputs'
        inputs.mkdir()
        dummy = lambda name: binding(inputs / name, ('dummy ' + name).encode())
        self.tokens = {}
        seq = []
        for i, bid in enumerate(ORDER):
            if bid in ('dev-v1', B1):
                continue
            rec = ['%s-rec%d' % (bid[-4:], k) for k in range(3)]
            idx = ['%s-idx' % bid[-4:]]
            self.tokens[bid] = rec + idx
            src = binding(inputs / ('%s.dispatch.json' % bid), json.dumps(
                {'recordings': [{'token': t} for t in rec], 'index_reservations': [{'token': t} for t in idx]}).encode())
            seq.append({'batch_id': bid, 'kind': 'TRAIN', 'judgement': 'STAGE1_EXACT', 'anchors': 20 + i, 'targets': 100 + 10 * i,
                        'task_id': 'cl63-%s-autobot-full' % bid, 'component': 'cl63_full_autobot_h5',
                        'output_root': str(self.root / ('data/h5/%s-autobot-full' % bid)),
                        'a_targets': dummy('A.csv.gz'), 'scene_manifest': dummy(bid + '.scene_manifest.json'),
                        'conversion_binding': dummy(bid + '.cb.json'), 'dataset_mapping': dummy(bid + '.mapping.pkl'),
                        'scenario_root': '/p/%s/scenes/index' % bid, 'start_tokens': None,
                        'commit_tokens': {'source': src, 'recordings': rec, 'index': idx},
                        'sample': {'h5': dummy(bid + '.sample.h5'), 'file_list': dummy(bid + '.file_list.pkl'),
                                   'compare': True, 'targets': 7 + i, 'e_receipt': dummy(bid + '.e.json')}})
        scenes = [{'recording_id': 'rec-dev', 'actual_anchor_timestamp_us': 1000 + k, 'scenario_id': 'sid%d' % k,
                   'export_name': 'sd_nuplan_v1.1_sid%d.pkl' % k, 'path': '/p/dev/scenarios/sd_nuplan_v1.1_sid%d.pkl' % k,
                   'sha256': sha(b'scene%d' % k)} for k in range(DEV_SCENES)]
        self.dev_scenes = scenes
        self.tokens['dev-v1'] = ['devtoken']
        seq.append({'batch_id': 'dev-v1', 'kind': 'DEV', 'judgement': 'DEV_EGO_SUBSET', 'anchors': DEV_SCENES,
                    'targets': DEV_SCENES, 'reservation_targets': 30, 'reservation_basis': '5 x 6 (test)',
                    'task_id': 'cl63-dev-v1-autobot-full', 'component': 'cl63_full_autobot_h5',
                    'output_root': str(self.root / 'data/h5/dev-v1-autobot-full'),
                    'a_targets': dummy('dev_targets.csv.gz'),
                    'scene_manifest': binding(inputs / 'dev_scene_manifest.json',
                                              json.dumps({'batch_id': 'dev-v1', 'scenes': scenes}).encode()),
                    'conversion_binding': None, 'start_tokens': dummy('dev.cbound.json'),
                    'dataset_mapping': dummy('dev.mapping.pkl'), 'scenario_root': '/p/dev',
                    'commit_tokens': {'source': None, 'recordings': ['devtoken'], 'index': []},
                    'sample': None, 'section_1_1': 'NOT_APPLICABLE'})
        # batch 1 (CL v0.66): no sample-gate H5; one scenes reservation for 8 recordings + the batch index
        self.b1_root = str(self.root / 'data/scenarionet/train-s02-batch-0001')
        self.b1_ledger = {'task_id': 'task-d-train-s02-batch-0001', 'stage': 'scenes', 'output_root': self.b1_root}
        seq.append({'batch_id': B1, 'kind': 'TRAIN', 'judgement': 'STAGE1_EXACT', 'anchors': 14, 'targets': 150,
                    'task_id': 'cl63-%s-autobot-full' % B1, 'component': 'cl63_full_autobot_h5',
                    'output_root': str(self.root / ('data/h5/%s-autobot-full' % B1)),
                    'a_targets': dummy('A.csv.gz'), 'scene_manifest': dummy('batch1_scene_manifest.json'),
                    'conversion_binding': None, 'start_tokens': dummy('b1.cbound.json'),
                    'dataset_mapping': dummy('b1.mapping.pkl'), 'scenario_root': '/p/b1',
                    'commit_tokens': {'source': None, 'recordings': ['b1-scenes'], 'index': [],
                                      'expected_ledger': {'b1-scenes': dict(self.b1_ledger)}},
                    'sample': None, 'section_1_1': 'NOT_APPLICABLE'})
        seq = sorted(seq, key=lambda e: ORDER.index(e['batch_id']))
        self.cfg = {
            'schema': 'cl63-serial-config-v1', 'status': 'TEST', 'code_dir': str(code),
            'code_sha256': {n: sha_path(code / n) for n in S0_FILES + OWN_FILES + R2_FILES}, 'c_dir': str(C_DIR),
            'cross_stage_ledger_sha256': sha_path(C_DIR / 'cross_stage_ledger.py'), 'endpoint': {'kind': 'tcp', 'port': 1},
            'project_root': str(self.root), 'python': '/py', 'control_dir': str(self.control), 'e_dir': '/e',
            'e_sha256': {'run_dynamic_autobot_sample.py': 'w' * 64}, 'unitraj_root': '/u', 'unitraj_source_sha256': {},
            'provenance_base_dataset': dummy('prov.py'), 'read_config': dummy('read_config.json'),
            'tmpfs_bytes': 2 << 30, 'rlimit_as_bytes': 16 << 30, 'wall_seconds': 21600, 'memory_max_bytes': 12 << 30,
            'checker_timeout_seconds': 7200, 'devfilter_rlimit_fsize_bytes': 64 << 20, 'external_inflight_bytes': EXTERNAL,
            'signature_reference_batch6_sample': {'h5': dummy('b6.sample.h5'), 'file_list': dummy('b6.file_list.pkl')},
            'section_1_1_not_applicable': [B1], 'sequence': seq}
        self.by_id = {e['batch_id']: e for e in seq}
        self.write_config()
        self._ledger()

    def write_config(self):
        raw = json.dumps(self.cfg, sort_keys=True).encode()
        self.cfg_path = self.tmp / ('config_%d.json' % len(list(self.tmp.glob('config_*.json'))))
        self.cfg_path.write_bytes(raw)
        self.cfg_sha = sha(raw)

    def _ledger(self):
        sys.path[:0] = [str(self.code), str(C_DIR)]
        for mod in ('serial_driver', 'd_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client'):
            sys.modules.pop(mod, None)
        import cross_stage_ledger as C
        import d_parent as D
        self.C, self.D = C, D
        budgets = {n: C.Budget(n, cap, 4294967296) for n, cap in
                   (('scenes', 900_000_000_000), ('wayformer_h5', 2_250_000_000_000), ('autobot_h5', 1_100_000_000_000))}
        lcfg = C.LedgerConfig(self.root, self.root / 'ledger.sqlite3', 4_000_000_000_000, budgets, (), {'kind': 'tcp', 'port': 1}, 4096, 65536)
        self.ledger = C.LedgerScheduler(lcfg, disk_free=lambda p: self.free['v'], process_refs=lambda r, i: [],
                                        sleeper=lambda s: None)
        for toks in self.tokens.values():
            for tok in toks:
                self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                                       (tok, 'task-' + tok, 'scenes', 'c', str(self.root / ('r' + tok)), 4096, 4096, 'COMMITTED', 1, 1))
        self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                               (OLD_HELD, 'old-held', 'autobot_h5', 'c', str(self.root / 'old'), 1073741824, 0, 'HELD', 1, 1))
        self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                               ('b1-scenes', self.b1_ledger['task_id'], 'scenes', 'c', self.b1_ledger['output_root'],
                                8589934592, 4827504640, 'COMMITTED', 1, 1))
        original = self.ledger.authorize_write
        self.ledger.authorize_write = lambda **kw: self.authorize_calls.append(kw) or original(**kw)
        fake = types.ModuleType('ledger_client')
        fake.LedgerClient = lambda endpoint: self.ledger
        sys.modules['ledger_client'] = fake
        os.statvfs = lambda path: types.SimpleNamespace(f_bavail=self.free['v'], f_frsize=1)  # Windows test host only
        D.launch_shell = self.fake_launch
        D.exit_proof = lambda unit, outer, output_root, refs: {'ok': True}
        import serial_driver as S
        S.SLEEP = lambda s: None
        self.S = S

    def rx(self, plan_path, status='WORKER_EXIT_0', worker_exit=0):  # supervisor v2 receipt shape
        return {'schema': 'cl61-supervisor-receipt-v2', 'status': status, 'worker_exit': worker_exit, 'stop_reason': None,
                'plan_sha256': sha_path(plan_path),
                'sampled': {'memory.swap.current_max': 0}, 'worker_start_unix_ns': 10 ** 9, 'worker_end_unix_ns': 3 * 10 ** 9,
                'worker_rusage': {'ru_maxrss_kib': 1430532, 'ru_utime_s': 1.0, 'ru_stime_s': 0.5, 'ru_minflt': 1,
                                  'ru_majflt': 0, 'ru_inblock': 0, 'ru_oublock': 0}, 'other_reaped': None,
                'cgroup_final': {'memory.events': EVENTS, 'memory.swap.current': '0', 'memory.swap.peak': '0',
                                 'memory.peak': '123456'}}

    @staticmethod
    def verification(status, records, sample_targets=None, int_form=2, fail=False, v2_style_no_sample=False):
        """verify v2.1 output shape: sample_comparison dict when compare is true, explicit NOT_APPLICABLE otherwise."""
        doc = {'schema': 'cl61-verification-v2', 'version': 'v2.1', 'status': status,
               'census': {'ok': True, 'records': records, 'signature_allowed': records, 'collated': records,
                          'int_form_kalman': {'count': int_form, 'records': [{'group': 'g%d' % i, 'kalman_difficulty': [-1, -1, -1]}
                                                                              for i in range(int_form)]}}}
        if sample_targets is not None:
            doc['sample_comparison'] = {'sample_records': sample_targets, 'records_equal': sample_targets - int(fail),
                                        'records_differ': int(fail), 'ok': not fail}
        elif v2_style_no_sample:   # what unchanged v2 would write for a product without the sample's pairs
            doc['sample_comparison'] = {'sample_records': 859, 'records_equal': 0, 'no_counterpart': 859, 'ok': False}
        else:
            doc['sample_comparison'] = doc['section_1_1'] = 'NOT_APPLICABLE'
        return doc

    def fake_launch(self, unit, command, wall, stderr_path, on_line=None, kill_after=None):
        plan_path = Path(command[-1])
        plan = json.loads(plan_path.read_text())
        bid, role = plan['batch_id'], plan['role']
        out = Path(plan['shell']['product_dir'])
        behavior = self.behaviors.get((bid, role), 'ok')
        result = {'unit': unit, 'command': command, 'returncode': 0, 'outer': {'pid': 999999, 'start_ticks': 1},
                  'lines': [{'kind': 'heartbeat'}], 'stderr': '', 'killed_by_parent': None,
                  'started_unix_ns': 10 ** 18, 'ended_unix_ns': 10 ** 18 + 5 * 10 ** 9}  # as d_parent.launch_shell returns
        if on_line:
            on_line({'kind': 'heartbeat'})
        if behavior == 'write_killed':
            (out / '0.h5').write_bytes(b'partial')
            return dict(result, returncode=-9, killed_by_parent='outer_wall_timeout', lines=[])
        if role == 'DEVFILTER':
            verdicts = self.behaviors.get((bid, 'verdicts'), {})
            rows = [{'export_name': s['export_name'], 'scenario_id': s['scenario_id'], 'sdc_id': s['sdc_id'],
                     'verdict': verdicts.get(s['scenario_id'], 'EGO_DROPPED'),
                     'sdc_filter_input': {'moving_distance': 0.4}} for s in plan['devfilter']['scenes']]
            (out / 'dev_filter_result.json').write_text(json.dumps(
                {'plan_sha256': sha_path(plan_path), 'rows': rows, 'verdict_counts': {}}))
            (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path)))
            return result
        entry = self.by_id[bid]
        if entry['kind'] == 'DEV':
            return self.fake_dev(plan, plan_path, out, role, behavior, result)
        if role == 'WRITE':
            (out / '0.h5').write_bytes(b'h' * 10000)
            (out / 'provenance.jsonl').write_text('{}\n')
            (out / 'gate_report.json').write_text(json.dumps({'status': 'PASS'}))
        else:
            status = 'FAIL' if behavior == 'verify_fail' else 'PASS'
            compare = plan['verify']['sample']['compare']
            doc = self.verification(status, entry['targets'], entry['sample']['targets'] if compare else None,
                                    fail=status == 'FAIL')
            (out / 'verification.json').write_text(json.dumps(doc))
            if status == 'FAIL':  # verify_full_h5 exits 1 on FAIL; the supervisor then reports FAILED
                (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path, 'FAILED', 1)))
                return dict(result, returncode=1)
        rx = self.rx(plan_path)
        if behavior == 'oom_recorded':  # the writer finished, but the cgroup recorded an OOM kill
            rx['cgroup_final']['memory.events'] = EVENTS.replace('oom_kill 0', 'oom_kill 1')
        (out / plan['shell']['receipt_name']).write_text(json.dumps(rx))
        if behavior == 'shrink_free_after':
            self.free['v'] = 4_000_000_000_000 + 10 ** 9
        return result

    def fake_dev(self, plan, plan_path, out, role, behavior, result):
        if role == 'VERIFY':
            assert plan['verify']['sample']['compare'] is False
            doc = self.verification('PASS', 7, int_form=1, v2_style_no_sample=behavior == 'verify_v2_style')
            (out / 'verification.json').write_text(json.dumps(doc))
            (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path)))
            return result
        sc = self.dev_scenes
        records = {0: ['ego', 'v01', 'v02'], 1: ['v11'], 2: [], 3: ['ego'], 4: ['ego', 'v41']}
        prov, table = [], []
        for k, s in enumerate(sc):
            key = [s['recording_id'], s['actual_anchor_timestamp_us']]
            table.append({'identity': key + ['ego'], 'expected': 1, 'actual': int('ego' in records[k])})
            for t in records[k]:
                if t != 'ego':
                    table.append({'identity': key + [t], 'expected': 0, 'actual': 1})
                prov.append({'group_name': 'dev-v1_sample-0-%d-%d' % (k, len(prov)), 'scenario_id': s['scenario_id'],
                             'center_objects_id': t, 'slot_object_ids': [t] + [None] * 14, 'n_valid_slots': 1})
        unmapped = 1 if behavior == 'dev_unmapped' else 0
        checker = {'status': 'FAIL', 'checker_execution': {'code_sha256': CHECKER_SHA}, 'unmapped_count': unmapped,
                   'duplicate_identity_count': 0, 'targets_expected': DEV_SCENES, 'targets_actual': len(prov),
                   'expected_ego_training_targets': DEV_SCENES, 'expected_ego_training_targets_present': 3,
                   'scene_sdc_mappings_expected': DEV_SCENES, 'scene_sdc_mappings_passed': DEV_SCENES, 'scene_sdc_status': 'PASS',
                   'scene_sdc_evidence': [{'identity': [s['recording_id'], s['actual_anchor_timestamp_us']], 'sdc_id': 'ego',
                                           'pass': True} for s in sc],
                   'identity_count_table': table, 'missing_count': 2, 'unexpected_count': 4}
        log = ['0/5 data processed', 'Warning: no center objects at time step 20, scene_id=sid2']
        if behavior == 'dev_exception':
            log.append('Warning: boom in ' + sc[1]['export_name'])
        error = 'ValueError: unexpected' if behavior == 'dev_other_error' else 'RuntimeError: checker exited 1'
        (out / '0.h5').write_bytes(b'h' * 7000)
        (out / 'provenance.jsonl').write_text(''.join(json.dumps(p) + '\n' for p in prov))
        (out / 'native.log').write_text('\n'.join(log) + '\n')
        (out / 'checker.stdout.json').write_text(json.dumps(checker))
        (out / 'gate_report.json').write_text(json.dumps({
            'status': 'FAIL', 'exit_code': 1, 'error': error, 'checker_returncode': 1, 'provenance': {'status': 'PASS'},
            'scene_reads_verified': DEV_SCENES,
            'expected': {'anchor_count': DEV_SCENES, 'target_count': DEV_SCENES, 'expected_ego_training_targets': DEV_SCENES}}))
        (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path, 'FAILED', 1)))
        return dict(result, returncode=1)

    def run(self, start, through=None, mode='run'):
        argv = ['serial_driver.py', mode, str(self.cfg_path), self.cfg_sha, start] + ([through] if through else [])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = self.S.main(argv)
        return rc, [json.loads(l) for l in buf.getvalue().splitlines() if l.startswith('{')]

    def states(self):
        return {r['task_id'][5:-13]: r['state'] for r in self.ledger.db.execute(
            "SELECT task_id, state FROM reservations WHERE task_id LIKE 'cl63-%'")}

    def progress(self):
        p = self.control / 'progress.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def receipt(self, bid):
        found = sorted(self.control.glob('%s/*/BATCH_RECEIPT.json' % bid))
        return json.loads(found[-1].read_text()) if found else None

    def product(self, bid):
        return Path(self.by_id[bid]['output_root'])

    def close(self):
        self.ledger.close()
        for mod in ('serial_driver', 'd_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client'):
            sys.modules.pop(mod, None)
        sys.path[:] = [p for p in sys.path if not p.startswith(str(self.tmp)) and p != str(C_DIR)]
        shutil.rmtree(self.tmp, ignore_errors=True)


B7, B8, B9, B10 = ORDER[0], ORDER[1], ORDER[2], ORDER[3]


def expect_stop_after_second(env, rc, second_status):
    st = env.states()
    assert rc == 1, rc
    assert st.get('train-s02-batch-0007') == 'COMMITTED', st
    assert st.get('train-s02-batch-0008') == second_status, st
    assert 'train-s02-batch-0009' not in st, st                       # third batch never reserved
    assert not env.product(B9).exists() and not (env.control / B9).exists()
    assert [p['batch_id'] for p in env.progress()] == [B7, B8]


def case_three_success():
    env = Env('three')
    try:
        rc, logs = env.run(B7, B9)
        st = env.states()
        progress = env.progress()
        res = {b: env.D.batch_reservation(env.by_id[b].get('reservation_targets', env.by_id[b]['targets'])) for b in ORDER}
        futures = [p['future_autobot_h5_bytes'] for p in progress]
        assert rc == 0 and st == {B7: 'COMMITTED', B8: 'COMMITTED', B9: 'COMMITTED'}, (rc, st)
        assert len(progress) == 3 and all(p['status'] == 'COMMITTED' for p in progress)
        assert futures == [sum(res[b] for b in ORDER[i + 1:]) for i in range(3)] and futures[0] > futures[1] > futures[2]
        assert [c['next_write_bytes'] for c in env.authorize_calls] == [res[B7], res[B8], res[B9]]
        assert all(c['actual_written_bytes'] == 0 for c in env.authorize_calls)
        gates = [next(s for s in env.receipt(b)['steps'] if s['step'] == 'budget_four_gates')['result'] for b in (B7, B8, B9)]
        assert all(g['all_unique_unwritten'] == 1073741824 + EXTERNAL for g in gates)
        assert [g['future'] for g in gates] == futures
        r7 = env.receipt(B7)
        assert r7['section_1_1']['scope'] == '7/100' and r7['section_1_1']['registered_sample_targets'] == 7
        assert r7['serial']['commit_tokens']['ok'] and r7['serial']['commit_tokens']['source_matches'] is True
        assert not env.product(B10).exists()
        plans = [p for b in (B7, B8, B9) for p in env.control.glob('%s/*/plan_*.json' % b)]
        units = [u for b in (B7, B8, B9) for u in env.receipt(b)['serial']['scope_units']]
        return {'rc': rc, 'ledger': st, 'progress_lines': len(progress), 'future_by_batch': futures,
                'inflight_used': gates[0]['all_unique_unwritten'], 'authorize_write_calls': len(env.authorize_calls),
                'plans': len(plans), 'plan_sha_unique': len({sha_path(p) for p in plans}) == len(plans),
                'scope_units_unique': len(set(units)) == len(units) == 6, 'section_1_1_scope_batch7': r7['section_1_1']['scope']}
    finally:
        env.close()


def case_criterion_fail_second():
    out = {}
    files = ['0.h5', 'gate_report.json', 'provenance.jsonl', 'supervisor_receipt.json', 'supervisor_receipt_verify.json',
             'verification.json']
    for label, behaviors, failure in (('oom_kill_recorded', {(B8, 'WRITE'): 'oom_recorded'}, 'Stop: product checks failed'),
                                      ('section_1_1_mismatch', {(B8, 'VERIFY'): 'verify_fail'}, 'Stop: VERIFY shell returned 1')):
        env = Env('crit', behaviors)
        try:
            rc, _ = env.run(B7, B9)
            expect_stop_after_second(env, rc, 'CLOSED_RESIDUAL')
            r8 = env.receipt(B8)
            assert r8['status'] == 'FAILED_HELD_CLOSED' and r8['failure'] == failure, r8.get('failure')
            assert sorted(p.name for p in env.product(B8).iterdir()) == files      # nothing deleted
            close = next(s for s in r8['steps'] if s['step'] == 'close_held')['result']
            assert close['worker_exit_proof']['mode'] == 'PID_START_IDENTITY_EXITED' and close['files_modified_or_deleted'] is False
            out[label] = {'rc': rc, 'ledger': env.states(), 'batch8': r8['status'], 'failure': r8['failure'],
                          'progress_lines': len(env.progress()), 'batch9_reserved': False, 'batch8_files_retained': True,
                          'section_1_1_receipt': r8['section_1_1']['scope']}
        finally:
            env.close()
    return out


def case_shell_abnormal_second():
    env = Env('shell', {(B8, 'WRITE'): 'write_killed'})
    try:
        rc, _ = env.run(B7, B9)
        expect_stop_after_second(env, rc, 'CLOSED_RESIDUAL')
        r8 = env.receipt(B8)
        assert r8['status'] == 'FAILED_HELD_CLOSED' and 'after WRITE' in r8['failure']
        assert sorted(p.name for p in env.product(B8).iterdir()) == ['0.h5']
        return {'rc': rc, 'ledger': env.states(), 'batch8': r8['status'], 'failure': r8['failure'],
                'progress_lines': len(env.progress())}
    finally:
        env.close()


def case_gates_fail_second():
    env = Env('gates', {(B7, 'WRITE'): 'shrink_free_after'})
    try:
        rc, _ = env.run(B7, B9)
        st = env.states()
        r8 = env.receipt(B8)
        assert rc == 1 and st == {B7: 'COMMITTED'}, st
        assert r8['status'] == 'STOPPED_BEFORE_RESERVE' and r8['budget_rejected'] is True
        assert not env.product(B8).exists() and not env.product(B9).exists() and not (env.control / B9).exists()
        assert [p['status'] for p in env.progress()] == ['COMMITTED', 'STOPPED_BEFORE_RESERVE']
        return {'rc': rc, 'ledger': st, 'batch8': r8['status'], 'budget_rejected': True, 'batch8_dir_created': False}
    finally:
        env.close()


def resume_env(name, behaviors=None):
    env = Env(name, behaviors)
    rc, _ = env.run(B7, B8)
    return env, rc


def case_resume():
    out = {}
    env, rc = resume_env('resume_ok')
    try:
        assert rc == 0 and env.states() == {B7: 'COMMITTED', B8: 'COMMITTED'}
        rc_gap, logs = env.run(B10, B10)                      # batch 9 not done: refused
        assert rc_gap == 3 and 'train-s02-batch-0010' not in env.states() and not (env.control / B10).exists()
        out['start_10_without_9'] = next(l for l in logs if l.get('event') == 'start_refused')['problems']
        rc9, _ = env.run(B9, B9)                              # 7 and 8 COMMITTED with equal trees: normal
        assert rc9 == 0 and env.states()[B9] == 'COMMITTED'
        out['start_9_after_7_8_committed'] = env.receipt(B9)['status']
        rc_again, logs = env.run(B9, B9)                      # 9 already committed: refused, nothing redone
        assert rc_again == 3
        out['start_9_again'] = next(l for l in logs if l.get('event') == 'start_refused')['problems']
        for b in (B7, B8, B9):                                # committed trees untouched by every later run
            r = env.receipt(b)
            second = next(s for s in r['steps'] if s['step'] == 'two_snapshots')['second']
            manifest = next(s for s in r['steps'] if s['step'] == 'commit')['manifest_sha256']
            assert env.C._tree_state(env.product(b)) == second and env.D.sha256_manifest(env.product(b)) == manifest
        out['committed_trees_unchanged_after_later_runs'] = [B7, B8, B9]
    finally:
        env.close()
    env, rc = resume_env('resume_tree')
    try:
        os.utime(env.product(B7) / 'gate_report.json', ns=(1, 1))   # test-only tamper of a committed tree
        rc3, logs = env.run(B9, B9)
        assert rc3 == 3 and B9 not in env.states() and not env.product(B9).exists()
        out['tree_changed_batch7'] = next(l for l in logs if l.get('event') == 'start_refused')['problems']
        assert len(list(env.control.glob('START_REFUSED_*.json'))) == 1
    finally:
        env.close()
    env, rc = resume_env('resume_ledger')
    try:
        tok = env.receipt(B8)['token']
        env.ledger.db.execute("UPDATE reservations SET state='HELD' WHERE token=?", (tok,))  # test-only ledger divergence
        rc3, logs = env.run(B9, B9)
        assert rc3 == 3 and B9 not in env.states()
        out['ledger_not_committed_batch8'] = next(l for l in logs if l.get('event') == 'start_refused')['problems']
    finally:
        env.close()
    env = Env('resume_failed', {(B8, 'VERIFY'): 'verify_fail'})
    try:
        env.run(B7, B9)
        rc9, logs9 = env.run(B9, B9)
        rc8, logs8 = env.run(B8, B9)
        assert rc9 == 3 and rc8 == 3 and B9 not in env.states()
        out['batch8_held_start_9'] = next(l for l in logs9 if l.get('event') == 'start_refused')['problems']
        out['batch8_held_start_8'] = next(l for l in logs8 if l.get('event') == 'start_refused')['problems']
    finally:
        env.close()
    return out


def run_dev(name, behaviors=None):
    env = Env(name, behaviors)
    rc, _ = env.run(B7, 'dev-v1')
    return env, rc


def case_dev():
    out = {}
    env, rc = run_dev('dev_ok')
    try:
        st = env.states()
        assert rc == 0 and len(st) == 15 and set(st.values()) == {'COMMITTED'}, (rc, st)
        r = env.receipt('dev-v1')
        dev = r['dev']
        assert r['section_1_1'] == 'NOT_APPLICABLE' and dev['section_1_1'].startswith('NOT_APPLICABLE')
        for key in ('ego_expected', 'ego_records', 'ego_missing_count', 'ego_missing', 'ego_missing_by_category',
                    'non_ego_records', 'registered_evaluation_population', 'scoring_window_rule'):
            assert key in dev, key
        assert (dev['ego_expected'], dev['ego_records'], dev['ego_missing_count'], dev['non_ego_records'], dev['records_total']) == (5, 3, 2, 4, 7)
        assert dev['ego_missing_by_category'] == {'FILTER_CONFIRMED': 1, 'NO_CENTER_OBJECTS_FILTER_CONFIRMED': 1}
        assert [e['scenario_id'] for e in dev['ego_missing']] == ['sid1', 'sid2'] and all(e['allowed'] for e in dev['ego_missing'])
        steps = [s['step'] for s in r['steps']]
        assert steps == ['budget_four_gates', 'reserve', 'authorize_write', 'mkdir', 'shell_WRITE', 'exit_proof_WRITE',
                         'dev_write_accept', 'shell_VERIFY', 'exit_proof_VERIFY', 'product_checks', 'shell_DEVFILTER',
                         'exit_proof_DEVFILTER', 'dev_judgement', 'two_snapshots', 'commit'], steps
        rdir = next(env.control.glob('dev-v1/*'))
        vplan = json.loads((rdir / 'plan_verify.json').read_text())['verify']['sample']
        assert vplan['compare'] is False and vplan['h5'] == env.cfg['signature_reference_batch6_sample']['h5']
        fplan = json.loads((rdir / 'plan_devfilter.json').read_text())
        assert [s['scenario_id'] for s in fplan['devfilter']['scenes']] == ['sid1', 'sid2']
        assert {s['mapping_dir'] for s in fplan['devfilter']['scenes']} == {'scenarios'}
        assert fplan['shell']['writable_dirs'] == [str(rdir / 'devfilter')] and fplan['shell']['product_dir'] == str(rdir / 'devfilter')
        assert r['reservation_bytes'] == env.D.batch_reservation(30)
        r20 = env.receipt('train-s02-batch-0020')
        assert r20['serial']['future_obligations']['items'][0]['basis'].startswith('ESTIMATE')
        plans = list(env.control.glob('*/*/plan_*.json'))
        units = [u for b in ORDER[:15] for u in env.receipt(b)['serial']['scope_units']]
        out['dev_ok'] = {'rc': rc, 'committed': len(st), 'section_1_1': r['section_1_1'],
                         'ego': {k: dev[k] for k in ('ego_expected', 'ego_records', 'ego_missing_count', 'non_ego_records',
                                                     'ego_missing_by_category')},
                         'ego_missing_list': [(e['scenario_id'], e['category']) for e in dev['ego_missing']],
                         'verify_signature_reference': 'batch-6 sample, compare=False', 'devfilter_scenes': 2,
                         'plans': len(plans), 'plan_sha_unique': len({sha_path(p) for p in plans}) == len(plans) == 31,
                         'scope_units_unique': len(set(units)) == len(units) == 31}
    finally:
        env.close()
    env, rc = run_dev('dev_kept', {('dev-v1', 'verdicts'): {'sid1': 'EGO_KEPT'}})
    try:
        r = env.receipt('dev-v1')
        assert rc == 1 and env.states()['dev-v1'] == 'CLOSED_RESIDUAL' and r['status'] == 'FAILED_HELD_CLOSED'
        cats = {e['scenario_id']: e['category'] for e in r['dev']['ego_missing']}
        assert cats == {'sid1': 'NOT_CONFIRMED_EGO_KEPT', 'sid2': 'NO_CENTER_OBJECTS_FILTER_CONFIRMED'}, cats
        out['dev_filter_kept_ego'] = {'status': r['status'], 'ledger': 'CLOSED_RESIDUAL', 'categories': cats, 'failure': r['failure']}
    finally:
        env.close()
    env, rc = run_dev('dev_exc', {('dev-v1', 'WRITE'): 'dev_exception'})
    try:
        r = env.receipt('dev-v1')
        rdir = next(env.control.glob('dev-v1/*'))
        assert rc == 1 and r['status'] == 'FAILED_HELD_CLOSED' and not (rdir / 'plan_devfilter.json').exists()
        cats = {e['scenario_id']: e['category'] for e in r['dev']['ego_missing']}
        assert cats['sid1'] == 'EXCEPTION_IN_NATIVE_LOG'
        out['dev_exception_in_log'] = {'status': r['status'], 'categories': cats, 'devfilter_shell_run': False}
    finally:
        env.close()
    env, rc = run_dev('dev_err', {('dev-v1', 'WRITE'): 'dev_other_error'})
    try:
        r = env.receipt('dev-v1')
        assert rc == 1 and r['status'] == 'FAILED_HELD_CLOSED' and r['failure'] == 'Stop: WRITE shell returned 1'
        out['dev_write_other_error'] = {'status': r['status'], 'failure': r['failure']}
    finally:
        env.close()
    env, rc = run_dev('dev_unmapped', {('dev-v1', 'WRITE'): 'dev_unmapped'})
    try:
        r = env.receipt('dev-v1')
        assert rc == 1 and r['status'] == 'FAILED_HELD_CLOSED' and 'unmapped_count' in json.dumps(r['dev']['problems'])
        out['dev_unmapped_record'] = {'status': r['status'], 'problems': r['dev']['problems']}
    finally:
        env.close()
    env, rc = run_dev('dev_v2_style', {('dev-v1', 'VERIFY'): 'verify_v2_style'})
    try:  # a verification without an explicit §1.1 NOT_APPLICABLE (unchanged v2 output) must hold
        r = env.receipt('dev-v1')
        proof = next(s for s in r['steps'] if s['step'] == 'exit_proof_VERIFY')['result']
        assert rc == 1 and r['status'] == 'FAILED_HELD_CLOSED' and r['failure'] == 'Stop: exit proof failed after VERIFY'
        assert proof['section_1_1_scope_ok'] is False and env.states()['dev-v1'] == 'CLOSED_RESIDUAL'
        out['dev_verification_without_not_applicable'] = {'status': r['status'], 'failure': r['failure']}
    finally:
        env.close()
    return out


def case_config_refusals():
    env = Env('cfg')
    try:
        out = {}
        base = json.loads(json.dumps(env.cfg))
        env.cfg['sequence'][3]['sample']['file_list']['sha256'] = 'PREFLIGHT_REQUIRED'
        env.write_config()
        try:
            env.run(B7, B7)
            raise AssertionError('unbound preflight item must refuse')
        except SystemExit as exc:
            out['unbound_preflight'] = str(exc)
        env.cfg['sequence'][3]['sample']['file_list']['sha256'] = sha(b'x')
        env.cfg['sequence'] = env.cfg['sequence'][:3] + env.cfg['sequence'][4:]   # a skipped batch
        env.write_config()
        try:
            env.run(B7, B7)
            raise AssertionError('a sequence without batch 10 must refuse')
        except SystemExit as exc:
            out['sequence_not_fixed_order'] = str(exc)[:80]
        env.cfg = json.loads(json.dumps(base))

        def refuse(label, mutate):  # CL v0.66 constraints on section_1_1 NOT_APPLICABLE
            cfg = json.loads(json.dumps(base))
            mutate(cfg, {e['batch_id']: e for e in cfg['sequence']})
            env.cfg = cfg
            env.write_config()
            try:
                env.run(B7, B7)
                raise AssertionError(label + ' must refuse')
            except SystemExit as exc:
                out[label] = str(exc)[:100]
        refuse('sample_bound_batch_marked_not_applicable',
               lambda c, e: e['train-s02-batch-0002'].update(section_1_1='NOT_APPLICABLE'))
        refuse('batch1_sample_less_but_not_listed', lambda c, e: c.update(section_1_1_not_applicable=[]))
        refuse('list_names_a_batch_other_than_1',
               lambda c, e: (c.update(section_1_1_not_applicable=[B1, 'train-s02-batch-0002']),
                             e['train-s02-batch-0002'].update(sample=None, section_1_1='NOT_APPLICABLE')))
        refuse('batch1_listed_but_given_a_sample',
               lambda c, e: e[B1].update(sample=dict(e['train-s02-batch-0002']['sample'])))
        refuse('batch1_listed_without_not_applicable_mark', lambda c, e: e[B1].pop('section_1_1'))
        assert env.states() == {} and not any(env.root.glob('data/h5/*'))
        return out
    finally:
        env.close()


def case_full_sequence_with_batches_1_5():
    """7..20, dev, 2..5, 1: 20 COMMITTED; batch 1 runs with §1.1 NOT_APPLICABLE and no hold; future obligations
    include batches 1-5 and fall to 0; every plan SHA and scope name differs."""
    env = Env('full20')
    try:
        rc, _ = env.run(B7, B1)
        st = env.states()
        assert rc == 0 and len(st) == 20 and set(st.values()) == {'COMMITTED'}, (rc, st)
        progress = env.progress()
        res = {b: env.D.batch_reservation(env.by_id[b].get('reservation_targets', env.by_id[b]['targets'])) for b in ORDER}
        futures = [p['future_autobot_h5_bytes'] for p in progress]
        assert [p['batch_id'] for p in progress] == ORDER and all(p['status'] == 'COMMITTED' for p in progress)
        assert futures == [sum(res[b] for b in ORDER[i + 1:]) for i in range(20)]
        assert all(a > b for a, b in zip(futures, futures[1:])) and futures[-1] == 0
        items7 = [i['batch_id'] for i in env.receipt(B7)['serial']['future_obligations']['items']]
        assert items7 == ORDER[1:] and {'train-s02-batch-0002', B1} <= set(items7)
        r1 = env.receipt(B1)
        steps = [s['step'] for s in r1['steps']]
        assert r1['status'] == 'COMMITTED' and r1['section_1_1'] == 'NOT_APPLICABLE' and 'hold' not in steps
        assert 'dev' not in r1
        proof = next(s for s in r1['steps'] if s['step'] == 'exit_proof_VERIFY')['result']
        assert proof['section_1_1_scope'] == 'NOT_APPLICABLE' and proof['section_1_1_scope_ok'] is True
        vplan = json.loads(next(env.control.glob(B1 + '/*/plan_verify.json')).read_text())['verify']['sample']
        assert vplan['compare'] is False and vplan['h5'] == env.cfg['signature_reference_batch6_sample']['h5']
        tok = r1['serial']['commit_tokens']
        assert tok['states'] == {'b1-scenes': 'COMMITTED'} and tok['expected_ledger_mismatch'] == [] and tok['ok']
        # CL v0.72: v2 receipt fields reach every batch receipt and progress line
        for p in progress:
            assert p['write_ru_maxrss_kib'] == p['verify_ru_maxrss_kib'] == 1430532 and p['h5_bytes'] in (10000, 7000)
            assert p['int_form_kalman_count'] in (1, 2) and p['verification_version'] == 'v2.1'
            assert p['write_shell_seconds'] is not None and p['verify_shell_seconds'] is not None
        assert r1['int_form_kalman']['count'] == 2 and len(r1['int_form_kalman']['records']) == 2
        assert r1['driver_version'] == 'cl63-serial-v3' and r1['measured']['WRITE']['receipt_schema'] == 'cl61-supervisor-receipt-v2'
        r2 = env.receipt('train-s02-batch-0002')
        assert r2['section_1_1']['scope'] == '%d/%d' % (env.by_id['train-s02-batch-0002']['sample']['targets'],
                                                         env.by_id['train-s02-batch-0002']['targets'])
        plans = list(env.control.glob('*/*/plan_*.json'))
        units = [u for b in ORDER for u in env.receipt(b)['serial']['scope_units']]
        per_batch_plans = {b: sorted(sha_path(p) for p in env.control.glob(b + '/*/plan_*.json')) for b in ORDER}
        assert len(plans) == 41 and len({sha_path(p) for p in plans}) == 41
        assert len(units) == 41 and len(set(units)) == 41
        return {'rc': rc, 'committed': len(st), 'order': [p['batch_id'].replace('train-s02-batch-', '') for p in progress],
                'future_by_batch': dict(zip([b.replace('train-s02-batch-', '') for b in ORDER], futures)),
                'batch1': {'status': r1['status'], 'section_1_1': r1['section_1_1'], 'hold_step': False,
                           'verify_compare': False, 'commit_tokens': tok['states'], 'expected_ledger_mismatch': []},
                'plans': len(plans), 'plan_sha_unique': True, 'scope_units': len(units), 'scope_units_unique': True,
                'batches_with_distinct_plan_sets': len({tuple(v) for v in per_batch_plans.values()})}
    finally:
        env.close()


def case_batch1_token_record():
    """Batch 1's single scenes token is checked against its recorded ledger identity; any difference stops batch 1
    before reserve (all 19 earlier batches COMMITTED, batch 1 never reserved)."""
    out = {}
    env = Env('b1tok')
    try:
        entry = env.by_id[B1]
        base_status = env.ledger.status()
        out['recorded'] = env.S.commit_tokens(entry, base_status)['ok']
        for label, change in (('state_held', {'state': 'HELD'}), ('task_id_differs', {'task_id': 'other-task'}),
                              ('output_root_differs', {'output_root': env.b1_root + '-x'}), ('stage_differs', {'stage': 'autobot_h5'})):
            status = json.loads(json.dumps(base_status))
            next(r for r in status['reservations'] if r['token'] == 'b1-scenes').update(change)
            res = env.S.commit_tokens(entry, status)
            assert res['ok'] is False, label
            out[label] = {'not_committed': res['not_committed'], 'expected_ledger_mismatch': res['expected_ledger_mismatch']}
        assert out['recorded'] is True
        env.ledger.db.execute("UPDATE reservations SET task_id='other-task' WHERE token='b1-scenes'")  # test-only divergence
        rc, _ = env.run(B7, B1)
        st = env.states()
        r1 = env.receipt(B1)
        assert rc == 1 and len(st) == 19 and B1 not in st and r1['status'] == 'STOPPED_BEFORE_RESERVE'
        assert not Path(entry['output_root']).exists() and "expected_ledger_mismatch=['b1-scenes']" in r1['failure']
        out['run'] = {'committed_before_batch1': len(st), 'batch1': r1['status'], 'failure': r1['failure']}
        return out
    finally:
        env.close()


def case_launch_detached():
    env = Env('launch')
    try:
        seen = {}

        class FakePopen:
            def __init__(self, argv, **kw):
                seen.update(argv=argv, **{k: kw[k] for k in ('stdin', 'start_new_session', 'cwd', 'close_fds')})
                seen['stdout'], seen['stderr'] = kw['stdout'].name, kw['stderr'].name
                self.pid = 4242
        env.S.subprocess.Popen, original = FakePopen, env.S.subprocess.Popen
        try:
            rc, logs = env.run(B7, B9, mode='launch')
        finally:
            env.S.subprocess.Popen = original
        import subprocess
        assert rc == 0 and seen['start_new_session'] is True and seen['stdin'] == subprocess.DEVNULL and seen['close_fds'] is True
        assert seen['argv'][-5:] == ['run', str(env.cfg_path), env.cfg_sha, B7, B9] and seen['argv'][1:3] == ['-B', '-I']
        assert Path(seen['stdout']).parent == env.control and Path(seen['cwd']) == env.control
        assert env.states() == {}
        return {'start_new_session': True, 'stdin': 'DEVNULL', 'logs_in_control_dir': True, 'argv_tail': seen['argv'][-5:-2] + ['<start>', '<through>']}
    finally:
        env.close()


FORBIDDEN_CALLS = {'remove', 'unlink', 'rmtree', 'rename', 'replace', 'renames', 'truncate', 'rmdir', 'removedirs',
                   'write_text', 'write_bytes', 'chmod', 'utime', 'move', 'copy', 'copyfile', 'symlink', 'link'}


def case_static_no_destructive_paths():
    """No code path in the new files deletes, renames, truncates or rewrites a file; every open() is read-only,
    exclusive-create ('xb') or the single append to progress.jsonl."""
    out = {}
    for name in OWN_FILES:
        tree = ast.parse((ROOT / name).read_text(encoding='utf-8'))
        bad, modes = [], []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                fn = node.func
                fname = fn.attr if isinstance(fn, ast.Attribute) else fn.id if isinstance(fn, ast.Name) else None
                if fname in FORBIDDEN_CALLS:
                    bad.append((fname, node.lineno))
                if fname == 'open':
                    mode = node.args[1].value if len(node.args) > 1 and isinstance(node.args[1], ast.Constant) else 'r'
                    modes.append(mode)
                    if mode not in ('rb', 'r', 'xb', 'ab'):
                        bad.append(('open:' + mode, node.lineno))
                    if mode == 'ab' and 'progress.jsonl' not in ast.unparse(node.args[0]):
                        bad.append(('append outside progress.jsonl', node.lineno))
                if fname in ('mkdir',) and any(k.arg == 'exist_ok' for k in node.keywords):
                    bad.append(('mkdir exist_ok', node.lineno))
        assert not bad, (name, bad)
        out[name] = {'open_modes': sorted(set(modes)), 'forbidden_calls': 0}
    src = (ROOT / 'serial_driver.py').read_text(encoding='utf-8')
    assert src.count("'ab'") == 1 and 'shutil' not in src
    return out


def main():
    results = {}
    for name, fn in (('three_success', case_three_success), ('criterion_fail_second', case_criterion_fail_second),
                     ('shell_abnormal_second', case_shell_abnormal_second), ('gates_fail_second', case_gates_fail_second),
                     ('resume', case_resume), ('dev', case_dev), ('config_refusals', case_config_refusals),
                     ('full_sequence_with_batches_1_5', case_full_sequence_with_batches_1_5),
                     ('batch1_token_record', case_batch1_token_record),
                     ('launch_detached', case_launch_detached), ('static_no_destructive_paths', case_static_no_destructive_paths)):
        results[name] = fn()
    results['status'] = 'PASS'
    print(json.dumps(results, sort_keys=True, indent=1, default=str))


if __name__ == '__main__':
    main()
