"""Local flow tests of serial_driver.py v4.  As for v3: the real ledger code cross_stage_ledger.py 81af7620 as an
in-process LedgerScheduler on a temp SQLite behind a fake client, the real stage-0 d_parent / shared_budget
(unchanged), fake shells that write what the real supervisor / writer / expected_set.py / verifier would.  Only
launch_shell / exit_proof (Linux /proc + systemd) and os.statvfs are replaced.  No server, no socket.
The fake EXPECT shell writes expected_set.json in the worker's format, including the S-derived checker inputs and
their SHA-256, so the driver's binding / order checks run on real bytes."""
import ast
import base64
import contextlib
import csv
import gzip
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
V4 = HERE.parent
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
S1R2_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\code')
C_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C')
S0_FILES = ['d_parent.py', 'run_full_autobot_h5.py', 'base_dataset_provenance.py', 'shared_budget.py', 'ledger_client.py']
V4_FILES = ['serial_driver.py', 'expected_set.py', 'v4_rules.py', 'verify_full_h5.py', 'dev_filter_confirm.py']
EVENTS = 'low 0\nhigh 0\nmax 0\noom 0\noom_kill 0\noom_group_kill 0'
ORDER = (['train-s02-batch-%04d' % n for n in range(7, 21)] + ['dev-v1']
         + ['train-s02-batch-%04d' % n for n in range(2, 6)] + ['train-s02-batch-0001'])
B1, B6, B7, B8, B9, B10, B11 = 'train-s02-batch-0001', 'train-s02-batch-0006', ORDER[0], ORDER[1], ORDER[2], ORDER[3], ORDER[4]
OLD_HELD = '973eb53b534e4845af2ae608751484f2'
EXTERNAL = 42_422_243_329
CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
MD_SHA = 'f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf'
A_IDS = [['v1', 'v2'], ['v3'], ['v4', 'ego'], ['ego']]   # A per anchor (4 anchors per train batch)
A_FIELDS = ['vehicle_day', 'recording_id', 'anchor_id', 'nominal_grid_timestamp_us', 'actual_anchor_timestamp_us',
            'actual_anchor_token', 'member_path', 'eligible_vehicle_target_count', 'eligible_vehicle_track_ids_json',
            'cache_key', 'cache_namespace_sha256', 'model_timestamps_sha256']
DEV_SCENES = 5
MOVING_DISTANCE_ONLY = ['trajectory_filter_vehicle_moving_distance_lt_2m']


def sha(b): return hashlib.sha256(b).hexdigest()


def sha_path(p): return sha(Path(p).read_bytes())


def binding(path, data):
    Path(path).write_bytes(data)
    return {'path': str(path), 'sha256': sha(data)}


def gz_csv(fields, rows):
    buf = io.BytesIO()
    with gzip.GzipFile(filename='', mode='wb', fileobj=buf, mtime=0) as gz:
        text = io.TextIOWrapper(gz, encoding='utf-8', newline='')
        w = csv.DictWriter(text, fieldnames=fields, extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
        text.flush()
        text.detach()
    return buf.getvalue()


def ids_json(ids):
    return json.dumps(sorted(ids, key=lambda x: x.encode()), separators=(',', ':'))


def keys_of(bid):
    return [('rec-%s' % bid[-4:], 1600000000000000 + k * 2000000) for k in range(len(A_IDS))]


class Env:
    """One isolated project.  behaviors[(batch_id, role)] = name."""

    def __init__(self, name, behaviors=None, process_refs=None):
        self.tmp = Path(tempfile.mkdtemp(prefix='cl75_%s_' % name)).resolve()
        self.behaviors = dict(behaviors or {})
        self.refs = process_refs or (lambda r, i: [])
        self.free = {'v': 8_108_787_752_960}
        self.calls = []
        code = self.tmp / 'code'
        code.mkdir()
        for n in S0_FILES:
            shutil.copy(S0_CODE / n, code / n)
        shutil.copy(S1R2_CODE / 'supervisor.py', code / 'supervisor.py')
        for n in V4_FILES:
            shutil.copy(V4 / n, code / n)
        self.code = code
        self.root = self.tmp / 'project'
        (self.root / 'data/h5').mkdir(parents=True)
        self.control = self.root / 'runtime/task_CL75_h5_serial'
        self.control.mkdir(parents=True)
        inputs = self.tmp / 'inputs'
        inputs.mkdir()
        self.inputs = inputs
        dummy = lambda n: binding(inputs / n, ('dummy ' + n).encode())
        self.tokens, seq, a_rows, ego_rows = {}, [], [], []
        for i, bid in enumerate(ORDER + [B6]):
            if bid in ('dev-v1',):
                continue
            for k, key in enumerate(keys_of(bid)):
                a_rows.append({'vehicle_day': 'd', 'recording_id': key[0], 'anchor_id': 'a', 'nominal_grid_timestamp_us': key[1],
                               'actual_anchor_timestamp_us': key[1], 'actual_anchor_token': 'tok%d' % k, 'member_path': 'm',
                               'eligible_vehicle_target_count': len(A_IDS[k]), 'eligible_vehicle_track_ids_json': ids_json(A_IDS[k]),
                               'cache_key': 'c', 'cache_namespace_sha256': 'n', 'model_timestamps_sha256': 'ts%d' % k})
                if 'ego' not in A_IDS[k]:
                    ego_rows.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                                     'all_reasons': MOVING_DISTANCE_ONLY if k == 0 else ['trajectory_filter_valid_ratio_lt_0_5']})
        self.a_list = binding(inputs / 'A.csv.gz', gz_csv(A_FIELDS, a_rows))
        self.ego_exc = binding(inputs / 'a_ego_exclusions.json', json.dumps({'rows': ego_rows}).encode())
        for i, bid in enumerate(ORDER):
            if bid == 'dev-v1':
                continue
            rec = ['%s-rec%d' % (bid[-4:], k) for k in range(3)]
            idx = ['%s-idx' % bid[-4:]]
            self.tokens[bid] = rec + idx
            src = binding(inputs / ('%s.dispatch.json' % bid), json.dumps(
                {'recordings': [{'token': t} for t in rec], 'index_reservations': [{'token': t} for t in idx]}).encode())
            scenes = [{'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': 's%s%d' % (bid[-4:], k),
                       'export_name': 'sd_nuplan_v1.1_s%s%d.pkl' % (bid[-4:], k), 'path': '/p/%s/%d.pkl' % (bid, k),
                       'sha256': sha(b'%s%d' % (bid.encode(), k))} for k, key in enumerate(keys_of(bid))]
            ident = {'batch_id': bid, 'schema': 'task-d-train-c-bound-v0.1',
                     'rows': [{'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'start_token': 's%s%d' % (bid[-4:], k),
                               'expected_timestamps_sha256': 'ts%d' % k, 'actual_anchor_token': 'tok%d' % k}
                              for k, key in enumerate(keys_of(bid))]}
            ib = binding(inputs / (bid + '.cb.json'), json.dumps(ident).encode())
            e = {'batch_id': bid, 'kind': 'TRAIN', 'judgement': 'STAGE1_EXACT', 'anchors': len(A_IDS),
                 'targets': sum(len(x) for x in A_IDS), 'task_id': 'cl63-%s-autobot-full' % bid,
                 'component': 'cl63_full_autobot_h5', 'output_root': str(self.root / ('data/h5/%s-autobot-full' % bid)),
                 'a_targets': self.a_list,
                 'scene_manifest': binding(inputs / (bid + '.scene_manifest.json'), json.dumps({'batch_id': bid, 'scenes': scenes}).encode()),
                 'conversion_binding': ib if bid != B1 else None, 'start_tokens': ib if bid == B1 else None,
                 'dataset_mapping': dummy(bid + '.mapping.pkl'), 'scenario_root': '/p/%s/scenes/index' % bid,
                 'commit_tokens': {'source': src, 'recordings': rec, 'index': idx},
                 'sample': None if bid == B1 else {'h5': dummy(bid + '.sample.h5'), 'file_list': dummy(bid + '.file_list.pkl'),
                                                   'compare': True, 'targets': 3, 'e_receipt': dummy(bid + '.e.json')}}
            if bid == B1:
                e['section_1_1'] = 'NOT_APPLICABLE'
            seq.append(e)
        scenes = [{'recording_id': 'rec-dev', 'actual_anchor_timestamp_us': 1000 + k, 'scenario_id': 'sid%d' % k,
                   'export_name': 'sd_nuplan_v1.1_sid%d.pkl' % k, 'path': '/p/dev/scenarios/sd_nuplan_v1.1_sid%d.pkl' % k,
                   'sha256': sha(b'scene%d' % k)} for k in range(DEV_SCENES)]
        self.dev_scenes = scenes
        self.tokens['dev-v1'] = ['devtoken']
        seq.append({'batch_id': 'dev-v1', 'kind': 'DEV', 'judgement': 'DEV_EGO_SUBSET', 'anchors': DEV_SCENES,
                    'targets': DEV_SCENES, 'reservation_targets': 30, 'reservation_basis': '5 x 6 (test)',
                    'task_id': 'cl63-dev-v1-autobot-full', 'component': 'cl63_full_autobot_h5',
                    'output_root': str(self.root / 'data/h5/dev-v1-autobot-full'), 'a_targets': dummy('dev_targets.csv.gz'),
                    'scene_manifest': binding(inputs / 'dev_scene_manifest.json', json.dumps({'batch_id': 'dev-v1', 'scenes': scenes}).encode()),
                    'conversion_binding': None, 'start_tokens': dummy('dev.cbound.json'),
                    'dataset_mapping': dummy('dev.mapping.pkl'), 'scenario_root': '/p/dev',
                    'commit_tokens': {'source': None, 'recordings': ['devtoken'], 'index': []},
                    'sample': None, 'section_1_1': 'NOT_APPLICABLE'})
        seq = sorted(seq, key=lambda e: ORDER.index(e['batch_id']))
        self.by_id = {e['batch_id']: e for e in seq}
        sys.path[:0] = [str(code), str(C_DIR)]
        import v4_rules as R
        self.R = R
        self.cfg = {
            'schema': 'cl75-serial-config-v4', 'status': 'TEST', 'code_dir': str(code),
            'code_sha256': {n: sha_path(code / n) for n in S0_FILES + ['supervisor.py'] + V4_FILES}, 'c_dir': str(C_DIR),
            'cross_stage_ledger_sha256': sha_path(C_DIR / 'cross_stage_ledger.py'), 'endpoint': {'kind': 'tcp', 'port': 1},
            'project_root': str(self.root), 'python': '/py', 'control_dir': str(self.control), 'e_dir': '/e',
            'e_sha256': {'run_dynamic_autobot_sample.py': 'w' * 64}, 'unitraj_root': '/u', 'unitraj_source_sha256': {},
            'provenance_base_dataset': dummy('prov.py'), 'read_config': dummy('read_config.json'),
            'tmpfs_bytes': 2 << 30, 'rlimit_as_bytes': 16 << 30, 'wall_seconds': 21600, 'memory_max_bytes': 12 << 30,
            'checker_timeout_seconds': 7200, 'devfilter_rlimit_fsize_bytes': 64 << 20, 'external_inflight_bytes': EXTERNAL,
            'signature_reference_batch6_sample': {'h5': dummy('b6.sample.h5'), 'file_list': dummy('b6.file_list.pkl')},
            'section_1_1_not_applicable': [B1], 'sequence': seq,
            'approved_contract_sha256': R.APPROVED_CONTRACT_SHA256, 'rule_version': R.RULE_VERSION,
            'checker_sha256': CHECKER_SHA, 'metadrive_sha256': MD_SHA, 'a_ego_exclusions': self.ego_exc,
            'resume': {'start': 'train-s02-batch-0009', 'prior_committed': [], 'accepted': []}, 'acceptance': []}
        self._ledger()
        self._priors()
        self.write_config()

    def write_config(self):
        raw = json.dumps(self.cfg, sort_keys=True).encode()
        self.cfg_path = self.tmp / ('config_%d.json' % len(list(self.tmp.glob('config_*.json'))))
        self.cfg_path.write_bytes(raw)
        self.cfg_sha = sha(raw)

    def _ledger(self):
        for mod in ('serial_driver', 'd_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client'):
            sys.modules.pop(mod, None)
        import cross_stage_ledger as C
        import d_parent as D
        self.C, self.D = C, D
        budgets = {n: C.Budget(n, cap, 4294967296) for n, cap in
                   (('scenes', 900_000_000_000), ('wayformer_h5', 2_250_000_000_000), ('autobot_h5', 1_100_000_000_000))}
        lcfg = C.LedgerConfig(self.root, self.root / 'ledger.sqlite3', 4_000_000_000_000, budgets, (), {'kind': 'tcp', 'port': 1}, 4096, 65536)
        self.ledger = C.LedgerScheduler(lcfg, disk_free=lambda p: self.free['v'], process_refs=lambda r, i: self.refs(r, i),
                                        sleeper=lambda s: None)
        for toks in self.tokens.values():
            for tok in toks:
                self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                                       (tok, 'task-' + tok, 'scenes', 'c', str(self.root / ('r' + tok)), 4096, 4096, 'COMMITTED', 1, 1))
        self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                               (OLD_HELD, 'old-held', 'autobot_h5', 'c', str(self.root / 'old'), 1073741824, 0, 'HELD', 1, 1))
        for name in ('reserve', 'authorize_write', 'commit', 'hold', 'close_held', 'extend'):
            original = getattr(self.ledger, name)
            setattr(self.ledger, name, (lambda n, f: (lambda **kw: self.calls.append(n) or f(**kw)))(name, original))
        fake = types.ModuleType('ledger_client')
        fake.LedgerClient = lambda endpoint: self.ledger
        sys.modules['ledger_client'] = fake
        os.statvfs = lambda path: types.SimpleNamespace(f_bavail=self.free['v'], f_frsize=1)  # Windows test host only
        D.launch_shell = self.fake_launch
        D.exit_proof = lambda unit, outer, output_root, refs: {'ok': True}
        C._processes_referencing = lambda root, ignore: []
        import serial_driver as S
        S.SLEEP = lambda s: None
        self.S = S

    def _product(self, bid, extra=b''):
        out = self.root / ('data/h5/%s-autobot-full' % bid)
        out.mkdir()
        for n, data in (('0.h5', b'h' * 5000 + extra), ('provenance.jsonl', b'{}\n'), ('gate_report.json', b'{}')):
            (out / n).write_bytes(data)
        return out

    def _priors(self):
        """batch 6 and 7 COMMITTED (product + receipt + ledger), batch 8 CLOSED_RESIDUAL with its close receipt."""
        for bid in (B6, B7):
            out = self._product(bid)
            tok = 'tok-' + bid[-4:] + 'c' * 24
            tree = self.C._tree_state(out)
            self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                                   (tok, 'cl63-%s-autobot-full' % bid, 'autobot_h5', 'c', str(out.resolve()), 10 ** 9,
                                    tree['actual_allocated_bytes'], 'COMMITTED', 1, 1))
            rx = {'status': 'COMMITTED', 'token': tok, 'steps': [
                {'step': 'two_snapshots', 'first': tree, 'second': tree},
                {'step': 'commit', 'manifest_sha256': self.D.sha256_manifest(out), 'post_commit_tree_equal': True}]}
            self.cfg['resume']['prior_committed'].append({'batch_id': bid, 'token': tok, 'task_id': 'cl63-%s-autobot-full' % bid,
                                                          'output_root': str(out),
                                                          'receipt': binding(self.inputs / (bid + '.receipt.json'), json.dumps(rx).encode())})
        out = self._product(B8)
        (out / 'checker_plan.json').write_text(json.dumps({'batches': [{'identities': {'path': 'x', 'sha256': 'y'},
                                                                         'target_artifact': {'path': 'z', 'sha256': 'w'}}]}))
        self.b8_token = 'b7e7505a' + 'a' * 24
        self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                               (self.b8_token, 'cl63-%s-autobot-full' % B8, 'autobot_h5', 'c', str(out.resolve()),
                                29266132992, 0, 'HELD', 1, 1))
        close = self.ledger.close_held(token=self.b8_token, expected_task_id='cl63-%s-autobot-full' % B8,
                                       expected_output_root=str(out), worker_pid=999999, worker_start_ticks=1)
        self.calls.clear()
        self.b8_tree = close['residual']['tree_state_sha256']
        rx = {'status': 'FAILED_HELD_CLOSED', 'token': self.b8_token, 'steps': [{'step': 'close_held', 'result': close}]}
        self.cfg['acceptance'].append({'batch_id': B8, 'token': self.b8_token, 'output_root': str(out),
                                       'expected_tree_state_sha256': self.b8_tree,
                                       'close_receipt': binding(self.inputs / 'b8.close_receipt.json', json.dumps(rx).encode())})
        self.cfg['resume']['accepted'].append({'batch_id': B8, 'token': self.b8_token, 'output_root': str(out),
                                               'acceptance_record': str(self.control / 'acceptance' / ('ACCEPTANCE_%s.json' % self.b8_token))})

    # ---------- fake shells ----------
    def rx(self, plan_path, status='WORKER_EXIT_0', worker_exit=0):
        return {'schema': 'cl61-supervisor-receipt-v2', 'status': status, 'worker_exit': worker_exit, 'stop_reason': None,
                'plan_sha256': sha_path(plan_path), 'sampled': {'memory.swap.current_max': 0},
                'worker_start_unix_ns': 10 ** 9, 'worker_end_unix_ns': 3 * 10 ** 9,
                'worker_rusage': {'ru_maxrss_kib': 1430532}, 'other_reaped': None,
                'cgroup_final': {'memory.events': EVENTS, 'memory.swap.current': '0', 'memory.swap.peak': '0', 'memory.peak': '1'}}

    @staticmethod
    def verification(records, sample_targets=None):
        doc = {'schema': 'cl61-verification-v2', 'version': 'v2.2', 'status': 'PASS',
               'census': {'ok': True, 'records': records, 'int_form_kalman': {'count': 1, 'records': []}}}
        if sample_targets is not None:
            doc['sample_comparison'] = {'sample_records': sample_targets, 'records_equal': sample_targets, 'ok': True}
        else:
            doc['sample_comparison'] = doc['section_1_1'] = 'NOT_APPLICABLE'
        return doc

    def expected_set(self, plan, plan_path, behavior):
        ex = plan['expect']
        bid = ex['batch_id']
        keys = keys_of(bid)
        s = [list(x) for x in A_IDS]
        er = None
        ident = [{'in_a': True, 'a_ids_absent_from_scene': [], 'in_identity_binding': True, 'start_token_matches': True,
                  'timestamps_sha_matches': True, 'anchor_token_matches': True} for _ in keys]
        numeric_out, within = [], {}
        if behavior == 'class_I':
            s[0].append('ego')
        elif behavior == 'class_I_other_reason':
            s[1].append('ego')
        elif behavior == 'unclassified':
            s[1].append('v9')
        elif behavior == 'reverse':
            s[2].remove('v4')
        elif behavior == 'class_II':
            ident[3]['timestamps_sha_matches'] = False
        elif behavior == 'membership':  # 1-ulp field difference within tolerance, but membership differs
            er = [list(x) for x in s]
            er[0].remove('v1')
            within = {'moving_distance': {'count': 1, 'max_abs_diff': 4.440892098500626e-16}}
        elif behavior in ('numeric', 'numeric_changed'):
            stored, recalc = (81, 80) if behavior == 'numeric' else (81, 79)
            numeric_out = [{'recording_id': keys[1][0], 'actual_anchor_timestamp_us': keys[1][1], 'scenario_id': 's',
                            'export_name': 'e', 'track_id': 'v3', 'field': 'valid_length', 'kind': 'int_mismatch',
                            'stored': {'int': stored}, 'recalc': {'int': recalc}}]
        er = er or [list(x) for x in s]
        anchors = [{'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': 's%s%d' % (bid[-4:], k),
                    'export_name': 'n', 'sdc_id': 'ego', 's_ids': sorted(s[k]), 'erecalc_ids': sorted(er[k]),
                    'filter_returned_count': len(s[k]), 'identity': ident[k]} for k, key in enumerate(keys)]
        mism = [{'recording_id': a['recording_id'], 'actual_anchor_timestamp_us': a['actual_anchor_timestamp_us'],
                 'same': False} for a in anchors if a['s_ids'] != a['erecalc_ids']]
        trows = [{f: '' for f in A_FIELDS} | {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                                              'eligible_vehicle_target_count': len(s[k]),
                                              'eligible_vehicle_track_ids_json': ids_json(s[k])} for k, key in enumerate(keys)]
        targets_raw = gz_csv(A_FIELDS, trows)
        sample_raw = json.dumps({'batch_id': bid, 'anchors': [{'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                                                               'eligible_vehicle_track_ids_json': ids_json(s[k]),
                                                               'eligible_vehicle_target_count': len(s[k]), 'start_token': 's'}
                                                              for k, key in enumerate(keys)]}, sort_keys=True).encode()
        tsha, ssha = sha(targets_raw), sha(sample_raw)
        plan_raw = json.dumps({'mode': 'READ_ONLY_PRODUCTION', 'batches': [{'a_targets': {'path': 't', 'sha256': tsha},
                                                                              'sample': {'path': 's', 'sha256': ssha},
                                                                              'scene_manifest': ex['scene_manifest']}]},
                              sort_keys=True).encode()
        psha = sha(plan_raw)
        triples = sorted((key[0], key[1], t) for k, key in enumerate(keys) for t in s[k])
        h = list(triples)
        if behavior == 's_ne_h':
            h = h[1:]
        table = [{'identity': list(t), 'expected': 1, 'actual': int(t in h)} for t in triples]
        out = {'status': 'PASS' if h == triples else 'FAIL', 'targets_expected': len(triples), 'targets_actual': len(h),
               'missing_count': len(triples) - len(h), 'unexpected_count': 0, 'duplicate_identity_count': 0, 'unmapped_count': 0,
               'identity_count_table': table, 'scene_sdc_status': 'PASS', 'scene_sdc_mappings_expected': len(keys),
               'scene_sdc_mappings_passed': len(keys),
               'scene_sdc_evidence': [{'identity': list(key), 'sdc_id': 'ego', 'pass': True} for key in keys],
               'a_sha256': self.a_list['sha256'] if behavior == 'checker_consumed_A' else tsha, 'sample_sha256': ssha,
               'checker_execution': {'code_sha256': CHECKER_SHA, 'plan_sha256': psha}}
        t0 = 10 ** 18
        order = {'s_scan_done_unix_ns': t0, 's_inputs_bound_unix_ns': t0 + 10, 'checker_started_unix_ns': t0 + 20,
                 'checker_ended_unix_ns': t0 + 30}
        if behavior == 'order_violation':
            order['checker_started_unix_ns'] = t0 + 5
        return {'schema': 'cl75-expected-set-v1', 'role': plan['role'], 'batch_id': bid, 'plan_sha256': sha_path(plan_path),
                'rule_version': self.R.RULE_VERSION, 'approved_contract_sha256': self.R.APPROVED_CONTRACT_SHA256,
                'inputs': {'scene_manifest': ex['scene_manifest'], 'dataset_mapping': ex['dataset_mapping'],
                           'a_targets': ex['a_targets'], 'identity_binding': ex['identity_binding'],
                           'base_dataset_sha256': BASE_SHA, 'metadrive_scenario_description_sha256': ex['metadrive_sha256'],
                           'dev_filter_confirm_sha256': ex['code_sha256']['dev_filter_confirm.py'],
                           'v4_rules_sha256': ex['code_sha256']['v4_rules.py'], 'worker_sha256': ex['code_sha256']['expected_set.py'],
                           'config': {'past_len': 21, 'future_len': 60, 'trajectory_sample_interval': 1,
                                      'only_train_on_ego': False, 'object_type': ['VEHICLE']}},
                'scenes': {'manifest': len(keys), 'read': len(keys), 'failures': []},
                'S': {'anchors': len(keys), 'triples': len(triples)}, 'anchors': anchors,
                'membership': {'mismatch_count': len(mism), 'mismatches': mism},
                'numeric': {'tracks_compared': 40, 'fields_seen': {'moving_distance': 40}, 'within_tolerance': within,
                            'out_of_rule_count': len(numeric_out), 'out_of_rule': numeric_out, 'track_set_mismatches': []},
                'stored_summary_untouched': {'ok': True, 'failures': []}, 'preprocess_errors': {'stored': [], 'recalc': []},
                'checker': {'code_sha256': CHECKER_SHA, 'returncode': 0 if h == triples else 1, 'stdout_json': out,
                            'inputs': {'expected_targets': {'sha256': tsha, 'b64': base64.b64encode(targets_raw).decode()},
                                       'expected_sample': {'sha256': ssha, 'json': sample_raw.decode()},
                                       'plan': {'sha256': psha, 'json': plan_raw.decode()}}},
                'order': order, 'timing': {'scan_seconds': 1.0}}

    def fake_launch(self, unit, command, wall, stderr_path, on_line=None, kill_after=None):
        plan_path = Path(command[-1])
        plan = json.loads(plan_path.read_text())
        bid, role = plan['batch_id'], plan['role']
        out = Path(plan['shell']['product_dir'])
        behavior = self.behaviors.get((bid, role), self.behaviors.get((bid, 'EXPECT' if role == 'ACCEPT_EXPECT' else role), 'ok'))
        self.shell_log = getattr(self, 'shell_log', []) + [(bid, role, plan['shell']['writable_dirs'])]
        result = {'unit': unit, 'command': command, 'returncode': 0, 'outer': {'pid': 999999, 'start_ticks': 1},
                  'lines': [{'kind': 'heartbeat'}], 'stderr': '', 'killed_by_parent': None,
                  'started_unix_ns': 10 ** 18, 'ended_unix_ns': 10 ** 18 + 5 * 10 ** 9}
        entry = self.by_id[bid]
        if role == 'DEVFILTER':
            rows = [{'export_name': s['export_name'], 'scenario_id': s['scenario_id'], 'sdc_id': s['sdc_id'],
                     'verdict': 'EGO_DROPPED', 'sdc_filter_input': {'moving_distance': 0.4}} for s in plan['devfilter']['scenes']]
            (out / 'dev_filter_result.json').write_text(json.dumps({'plan_sha256': sha_path(plan_path), 'rows': rows, 'verdict_counts': {}}))
            (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path)))
            return result
        if entry['kind'] == 'DEV':
            return self.fake_dev(plan, plan_path, out, role, result)
        if role == 'WRITE':
            size = 5000 if behavior != 'oversize' else None
            with open(out / '0.h5', 'wb') as h:
                if size:
                    h.write(b'h' * size)
                else:  # logical size above the reservation (sparse on this host)
                    h.truncate(self.D.batch_reservation(entry['targets']) + 4096)
            (out / 'provenance.jsonl').write_text('{}\n')
            fail = behavior in ('write_checker_fail', 'write_other_fail')
            gate = {'status': 'FAIL' if fail else 'PASS', 'provenance': {'status': 'PASS'}, 'scene_reads_verified': entry['anchors'],
                    'expected': {'anchor_count': entry['anchors'], 'target_count': entry['targets'], 'expected_ego_training_targets': 2}}
            if fail:
                gate.update(error='RuntimeError: checker exited 1' if behavior == 'write_checker_fail' else 'ValueError: x',
                            checker_returncode=1, exit_code=1)
            (out / 'gate_report.json').write_text(json.dumps(gate))
            (out / 'checker.stdout.json').write_text(json.dumps({'checker_execution': {'code_sha256': CHECKER_SHA}}))
            (out / 'checker_plan.json').write_text(json.dumps({'batches': [{'identities': {}, 'target_artifact': {}}]}))
            (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path, 'FAILED' if fail else 'WORKER_EXIT_0', int(fail))))
            return dict(result, returncode=int(fail))
        if role in ('EXPECT', 'ACCEPT_EXPECT'):
            (out / 'expected_set.json').write_text(json.dumps(self.expected_set(plan, plan_path, behavior)))
            (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path)))
            return result
        # VERIFY / ACCEPT_VERIFY
        report = Path(plan['verify'].get('report_path') or (out / 'verification.json'))
        report.write_text(json.dumps(self.verification(entry['targets'], 3 if entry['sample'] else None)))
        (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path)))
        return result

    def fake_dev(self, plan, plan_path, out, role, result):
        if role == 'VERIFY':
            (out / 'verification.json').write_text(json.dumps(self.verification(7)))
            (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path)))
            return result
        sc = self.dev_scenes
        records = {0: ['ego', 'v01'], 1: ['v11'], 2: [], 3: ['ego'], 4: ['ego', 'v41']}
        prov, table = [], []
        for k, s in enumerate(sc):
            key = [s['recording_id'], s['actual_anchor_timestamp_us']]
            table.append({'identity': key + ['ego'], 'expected': 1, 'actual': int('ego' in records[k])})
            for t in records[k]:
                if t != 'ego':
                    table.append({'identity': key + [t], 'expected': 0, 'actual': 1})
                prov.append({'group_name': 'g%d' % len(prov), 'scenario_id': s['scenario_id'], 'center_objects_id': t,
                             'slot_object_ids': [t] + [None] * 14, 'n_valid_slots': 1})
        checker = {'status': 'FAIL', 'checker_execution': {'code_sha256': CHECKER_SHA}, 'unmapped_count': 0,
                   'duplicate_identity_count': 0, 'targets_expected': DEV_SCENES, 'targets_actual': len(prov),
                   'expected_ego_training_targets': DEV_SCENES, 'expected_ego_training_targets_present': 3,
                   'scene_sdc_mappings_expected': DEV_SCENES, 'scene_sdc_mappings_passed': DEV_SCENES, 'scene_sdc_status': 'PASS',
                   'scene_sdc_evidence': [{'identity': [s['recording_id'], s['actual_anchor_timestamp_us']], 'sdc_id': 'ego',
                                           'pass': True} for s in sc], 'identity_count_table': table}
        (out / '0.h5').write_bytes(b'h' * 7000)
        (out / 'provenance.jsonl').write_text(''.join(json.dumps(p) + '\n' for p in prov))
        (out / 'native.log').write_text('0/5 data processed\nWarning: no center objects at time step 20, scene_id=sid2\n')
        (out / 'checker.stdout.json').write_text(json.dumps(checker))
        (out / 'gate_report.json').write_text(json.dumps({
            'status': 'FAIL', 'exit_code': 1, 'error': 'RuntimeError: checker exited 1', 'checker_returncode': 1,
            'provenance': {'status': 'PASS'}, 'scene_reads_verified': DEV_SCENES,
            'expected': {'anchor_count': DEV_SCENES, 'target_count': DEV_SCENES, 'expected_ego_training_targets': DEV_SCENES}}))
        (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path, 'FAILED', 1)))
        return dict(result, returncode=1)

    # ---------- helpers ----------
    def main(self, argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = self.S.main(argv)
        return rc, [json.loads(l) for l in buf.getvalue().splitlines() if l.startswith('{')]

    def run(self, start='train-s02-batch-0009', through=None):
        return self.main(['serial_driver.py', 'run', str(self.cfg_path), self.cfg_sha, start] + ([through] if through else []))

    def accept(self, tree=None, ruling=None):
        a = self.cfg['acceptance'][0]
        argv = ['serial_driver.py', 'accept-residual', str(self.cfg_path), self.cfg_sha, B8, a['token'], a['output_root'],
                tree or a['expected_tree_state_sha256'], self.by_id[B8]['scene_manifest']['sha256']]
        if ruling:
            p = self.tmp / ('ruling_%d.json' % len(list(self.tmp.glob('ruling_*.json'))))
            p.write_text(json.dumps(ruling))
            argv += ['--ruling', str(p)]
        return self.main(argv)

    def states(self):
        return {r['task_id'][5:-13]: r['state'] for r in self.ledger.db.execute(
            "SELECT task_id, state FROM reservations WHERE task_id LIKE 'cl63-%'")}

    def progress(self):
        p = self.control / 'progress.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def receipt(self, bid):
        found = sorted(self.control.glob('%s/*/BATCH_RECEIPT.json' % bid))
        return json.loads(found[-1].read_text()) if found else None

    def close(self):
        self.ledger.close()
        for mod in ('serial_driver', 'd_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client', 'v4_rules'):
            sys.modules.pop(mod, None)
        sys.path[:] = [p for p in sys.path if not p.startswith(str(self.tmp)) and p != str(C_DIR)]
        shutil.rmtree(self.tmp, ignore_errors=True)


def accepted_env(name, behaviors=None, process_refs=None):
    env = Env(name, behaviors, process_refs)
    rc, rows = env.accept()
    assert rc == 0, rows[-3:]
    return env


RESULTS, DETAILS = {}, {}


def case(fn):
    try:
        DETAILS[fn.__name__] = fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        import traceback
        RESULTS[fn.__name__] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-600:])


def stopped_at_9(env, rc, want_vs, want_ledger):
    st = env.states()
    r = env.receipt(B9)
    assert rc == 1, rc
    assert r['verification_status'] == want_vs, (r.get('verification_status'), r.get('failure'))
    assert st.get(B9) == want_ledger and r['ledger_state'] == want_ledger, (st, r.get('ledger_state'))
    assert B10 not in st and not (env.control / B10).exists()                 # next batch never reserved
    assert [p['batch_id'] for p in env.progress()] == [B9]
    return r


def test_flow_s_bound_before_checker_three_batches():
    env = accepted_env('flow')
    try:
        rc, rows = env.run(through=B11)
        assert rc == 0, rows[-3:]
        st = env.states()
        assert all(st[b] == 'COMMITTED' for b in (B9, B10, B11)), st
        r = env.receipt(B9)
        names = [s['step'] for s in r['steps']]
        order = ['reserve', 'authorize_write', 'shell_WRITE', 'exit_proof_WRITE', 'shell_EXPECT', 'exit_proof_EXPECT',
                 'expected_set_judgement', 'shell_VERIFY', 'exit_proof_VERIFY', 'product_checks', 'two_snapshots', 'commit']
        assert [n for n in names if n in order] == order, names
        es = json.loads((Path(env.by_id[B9]['output_root']) / 'expected_set.json').read_text())
        o = es['order']
        assert o['s_inputs_bound_unix_ns'] <= o['checker_started_unix_ns']
        v = r['verification']
        assert r['verification_status'] == 'PASS' and v['S_count'] == 6 and v['H_vs_S']['missing'] == 0
        assert r['summary']['S_count'] == 6 and r['summary']['A_count'] == 6 and r['summary']['class_I_count'] == 0
        assert r['status_label'] == 'PASS + COMMITTED'
        roles = [(b, ro) for b, ro, _ in env.shell_log if b == B9]
        assert roles == [(B9, 'WRITE'), (B9, 'EXPECT'), (B9, 'VERIFY')], roles
        files = sorted(p.name for p in Path(env.by_id[B9]['output_root']).iterdir())
        assert len(files) <= 16
        return {'steps': [n for n in names if n in order], 'product_files': len(files)}
    finally:
        env.close()


def test_order_violation_blocked():
    env = accepted_env('order', {(B9, 'EXPECT'): 'order_violation'})
    try:
        rc, _ = env.run(through=B11)
        stopped_at_9(env, rc, 'ORDER_VIOLATION', 'CLOSED_RESIDUAL')
    finally:
        env.close()


def test_checker_consumed_A_not_S_blocked():
    env = accepted_env('consumedA', {(B9, 'EXPECT'): 'checker_consumed_A'})
    try:
        rc, _ = env.run(through=B11)
        r = stopped_at_9(env, rc, 'S_NE_H', 'CLOSED_RESIDUAL')
        assert any('checker consumed the S targets' in p for p in r['verification']['problems']['S_NE_H'])
    finally:
        env.close()


def test_class_I_passes_and_registered():
    env = accepted_env('classI', {(B9, 'EXPECT'): 'class_I'})
    try:
        rc, _ = env.run(through=B10)
        assert rc == 0
        r = env.receipt(B9)
        d = r['verification']['difference_report']
        assert d['counts']['class_I'] == 1 and d['details']['class_I'][0]['track_id'] == 'ego'
        assert env.progress()[0]['class_I_count'] == 1 and env.progress()[0]['S_count'] == 7
        return {'counts': d['counts']}
    finally:
        env.close()


def test_blocked_classes():
    out = {}
    for behavior, status in (('class_II', 'D_BLOCKED'), ('reverse', 'D_BLOCKED'), ('unclassified', 'D_BLOCKED'),
                             ('class_I_other_reason', 'D_BLOCKED'), ('s_ne_h', 'S_NE_H')):
        env = accepted_env('blk_' + behavior, {(B9, 'EXPECT'): behavior})
        try:
            rc, _ = env.run(through=B11)
            r = stopped_at_9(env, rc, status, 'CLOSED_RESIDUAL')
            out[behavior] = (r['verification'].get('difference_report') or {}).get('counts')
        finally:
            env.close()
    assert out['class_II']['class_II'] == 1 and out['reverse']['reverse'] == 1 and out['unclassified']['unclassified'] == 1
    assert out['class_I_other_reason']['unclassified'] == 1
    return out


def test_membership_mismatch_stops_even_within_tolerance():
    env = accepted_env('member', {(B9, 'EXPECT'): 'membership'})
    try:
        rc, _ = env.run(through=B11)
        r = stopped_at_9(env, rc, 'MEMBERSHIP_MISMATCH', 'CLOSED_RESIDUAL')
        assert r['verification']['numeric']['out_of_rule_count'] == 0           # the field difference itself is within tolerance
        assert r['status_label'] == 'MEMBERSHIP_MISMATCH + CLOSED_RESIDUAL'
    finally:
        env.close()


def test_numeric_pending_review_no_next_batch():
    env = accepted_env('pending', {(B9, 'EXPECT'): 'numeric'})
    try:
        rc, _ = env.run(through=B11)
        r = stopped_at_9(env, rc, 'PENDING_REVIEW', 'CLOSED_RESIDUAL')
        assert r['status_label'] == 'PENDING_REVIEW + CLOSED_RESIDUAL'
    finally:
        env.close()


def test_pending_review_and_unsettled_recorded_separately():
    refs = lambda root, ignore: [{'pid': 4242, 'path': str(root)}] if 'batch-0009' in str(root) else []
    env = accepted_env('unsettled', {(B9, 'EXPECT'): 'numeric'}, process_refs=refs)
    try:
        rc, _ = env.run(through=B11)
        r = stopped_at_9(env, rc, 'PENDING_REVIEW', 'HELD')
        assert r['ledger_unsettled'] is True and r['status_label'] == 'PENDING_REVIEW + 未结清'
        assert r['status'] == 'FAILED_HOLD_OR_CLOSE_UNCONFIRMED'
        assert 'process still references HELD output root' in r['ledger_errors'][0]['text']
        return {'label': r['status_label'], 'ledger_error': r['ledger_errors'][0]}
    finally:
        env.close()


def test_oversize_hold_rejected_stays_active():
    env = accepted_env('oversize', {(B9, 'WRITE'): 'oversize'})
    try:
        rc, _ = env.run(through=B11)
        r = env.receipt(B9)
        assert rc == 1 and env.states()[B9] == 'ACTIVE' and r['ledger_state'] == 'ACTIVE' and r['ledger_unsettled']
        assert r['ledger_errors'][0]['text'] == 'invalid held-byte checkpoint', r['ledger_errors']
        assert 'close_held' not in env.calls and B10 not in env.states()
        assert 'extend' not in env.calls
        return {'failure': r['failure'], 'ledger_error': r['ledger_errors'][0], 'label': r['status_label']}
    finally:
        env.close()


def test_write_checker_only_failure_accepted_other_failure_stops():
    env = accepted_env('wacc', {(B9, 'WRITE'): 'write_checker_fail'})
    try:
        rc, _ = env.run(through=B10)
        assert rc == 0 and env.states()[B9] == 'COMMITTED'
        assert next(s for s in env.receipt(B9)['steps'] if s['step'] == 'write_accept')['result']['ok']
    finally:
        env.close()
    env = accepted_env('wother', {(B9, 'WRITE'): 'write_other_fail'})
    try:
        rc, _ = env.run(through=B10)
        assert rc == 1 and env.states()[B9] == 'CLOSED_RESIDUAL'
        assert 'shell_EXPECT' not in [s['step'] for s in env.receipt(B9)['steps']]
    finally:
        env.close()


def test_accept_residual_pass_and_resume():
    env = Env('accept')
    try:
        before = env.C._tree_state(Path(env.cfg['acceptance'][0]['output_root']))
        rc, rows = env.accept()
        assert rc == 0, rows[-3:]
        rec = json.loads((env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % env.b8_token)).read_text())
        assert rec['result'] == 'PASS' and rec['tree_state_sha256'] == env.b8_tree and rec['rule_version'] == env.R.RULE_VERSION
        assert rec['approved_contract_sha256'] == env.R.APPROVED_CONTRACT_SHA256 and rec['approved_contract_label'] == '修订版 12:00'
        assert rec['counts']['S'] == 6 and rec['verification_version'] == 'v2.2'
        assert env.calls == [], env.calls                               # no ledger write interface was called
        acc = [w for b, ro, w in env.shell_log if ro.startswith('ACCEPT_')]
        assert len(acc) == 2 and all(len(w) == 1 and '/acceptance/' in w[0].replace('\\', '/') for w in acc), acc
        assert env.C._tree_state(Path(env.cfg['acceptance'][0]['output_root'])) == before
        rc, rows = env.run(through=B9)
        assert rc == 0, rows[-3:]
        return {'record_keys': sorted(rec), 'acceptance_write_domains': acc}
    finally:
        env.close()


def test_accept_residual_tree_state_mismatch_refused():
    env = Env('acc_tree')
    try:
        (Path(env.cfg['acceptance'][0]['output_root']) / 'extra.txt').write_text('x')  # product changed after close_held
        rc, rows = env.accept()
        assert rc == 1 and not (env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % env.b8_token)).exists()
        assert any('tree_state' in p for p in rows[-1]['problems']), rows[-1]
    finally:
        env.close()
    env = Env('acc_tree2')
    try:
        try:
            env.accept(tree='0' * 64)
            raise AssertionError('accepted a different tree_state argument')
        except SystemExit as exc:
            assert 'differ' in str(exc)
    finally:
        env.close()


def test_accept_residual_ledger_state_not_closed_refused():
    env = Env('acc_state')
    try:
        env.ledger.db.execute("UPDATE reservations SET state='HELD' WHERE token=?", (env.b8_token,))
        rc, rows = env.accept()
        assert rc == 1 and any('CLOSED_RESIDUAL' in p for p in rows[-1]['problems'])
    finally:
        env.close()


def ruling_for(env, recalc):
    import d_parent  # noqa: F401  (env already imported)
    out = Path(env.cfg['acceptance'][0]['output_root'])
    k = keys_of(B8)[1]
    return {'ruling_id': 'R-1', 'token': env.b8_token, 'h5_sha256': sha_path(out / '0.h5'),
            'provenance_sha256': sha_path(out / 'provenance.jsonl'), 'tree_state_sha256': env.b8_tree,
            'scene_manifest_sha256': env.by_id[B8]['scene_manifest']['sha256'], 'rule_version': env.R.RULE_VERSION,
            'entries': [{'recording_id': k[0], 'actual_anchor_timestamp_us': k[1], 'track_id': 'v3', 'field': 'valid_length',
                         'kind': 'int_mismatch', 'stored': {'int': 81}, 'recalc': {'int': recalc}}],
            'reason': 'test', 'classification': env.R.CLASSIFICATIONS[0], 'ruled_at': '2026-10-28T12:00:00+08:00', 'ruled_by': 'tester'}


def test_ruling_releases_only_exact_match():
    env = Env('rul_none', {(B8, 'EXPECT'): 'numeric'})
    try:
        rc, rows = env.accept()
        assert rc == 1 and any('PENDING_REVIEW' in p for p in rows[-1]['problems'])
    finally:
        env.close()
    env = Env('rul_exact', {(B8, 'EXPECT'): 'numeric'})
    try:
        rc, rows = env.accept(ruling=ruling_for(env, 80))
        assert rc == 0, rows[-1]
        rec = json.loads((env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % env.b8_token)).read_text())
        assert rec['ruling_id'] == 'R-1' and rec['counts']['numeric_released_by_ruling'] == 1
    finally:
        env.close()
    env = Env('rul_changed', {(B8, 'EXPECT'): 'numeric_changed'})
    try:
        rc, rows = env.accept(ruling=ruling_for(env, 80))
        assert rc == 1 and any('PENDING_REVIEW' in p for p in rows[-1]['problems'])
    finally:
        env.close()


def test_ruling_never_exempts_membership():
    env = Env('rul_member', {(B8, 'EXPECT'): 'membership'})
    try:
        rc, rows = env.accept(ruling=ruling_for(env, 80))
        assert rc == 1 and any('MEMBERSHIP_MISMATCH' in p for p in rows[-1]['problems'])
    finally:
        env.close()


def test_resume_refusals():
    out = {}
    env = accepted_env('res_start')
    try:
        rc, rows = env.run(start=B10)
        assert rc == 3 and B10 not in env.states() and any('resume start' in p for p in rows[-1]['problems'])
        rc, rows = env.run(start=B7)
        assert rc == 3 and any('resume start' in p for p in rows[-1]['problems'])
        out['wrong_start'] = rows[-1]['problems'][:1]
    finally:
        env.close()
    for field, value in (('result', 'REFUSED'), ('h5_sha256', '0' * 64), ('rule_version', 'other'), ('token', 'x' * 32)):
        env = accepted_env('res_' + field)
        try:
            p = env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % env.b8_token)
            rec = json.loads(p.read_text())
            rec[field] = value
            p.chmod(0o666)
            p.write_text(json.dumps(rec))
            rc, rows = env.run(through=B9)
            assert rc == 3 and B9 not in env.states(), (field, rc)
            out[field] = rows[-1]['problems'][:2]
        finally:
            env.close()
    env = accepted_env('res_b7')
    try:
        env.ledger.db.execute("UPDATE reservations SET state='HELD' WHERE task_id=?", ('cl63-%s-autobot-full' % B7,))
        rc, rows = env.run(through=B9)
        assert rc == 3 and any(B7 in p for p in rows[-1]['problems'])
        out['b7_not_committed'] = rows[-1]['problems'][:1]
    finally:
        env.close()
    env = Env('res_no_acceptance')
    try:
        rc, rows = env.run(through=B9)
        assert rc == 3 and any('ACCEPTANCE record missing' in p for p in rows[-1]['problems'])
    finally:
        env.close()
    return out


def test_full_sequence_with_dev_unified_report():
    env = accepted_env('full')
    try:
        rc, rows = env.run()
        assert rc == 0, rows[-3:]
        assert [p['batch_id'] for p in env.progress()] == list(ORDER[2:])
        dev = env.receipt('dev-v1')
        dr = dev['verification']['difference_report']
        assert set(dr) == {'expected_source', 'S_count', 'A_count', 'counts', 'details', 'passed'}
        tr = env.receipt(B9)['verification']['difference_report']
        assert set(tr) >= {'expected_source', 'S_count', 'A_count', 'counts', 'details', 'passed'}
        assert dev['dev']['ego_missing_by_category'] == {'FILTER_CONFIRMED': 1, 'NO_CENTER_OBJECTS_FILTER_CONFIRMED': 1}
        assert env.receipt(B1)['section_1_1'] == 'NOT_APPLICABLE'
        return {'batches': len(env.progress()), 'dev_counts': dr['counts']}
    finally:
        env.close()


def test_config_refusals():
    env = Env('cfg')
    try:
        for mutate, text in ((lambda c: c.__setitem__('rule_version', 'x'), 'approved contract'),
                             (lambda c: c.__setitem__('approved_contract_sha256', '0' * 64), 'approved contract'),
                             (lambda c: c['resume'].__setitem__('start', B10), 'resume start'),
                             (lambda c: c['code_sha256'].pop('expected_set.py'), 'code_sha256'),
                             (lambda c: c['sequence'][2].__setitem__('start_tokens', c['sequence'][2]['conversion_binding']), 'invalid sequence')):
            saved = json.loads(json.dumps(env.cfg))
            mutate(env.cfg)
            env.write_config()
            try:
                env.run(through=B9)
                raise AssertionError('accepted: ' + text)
            except SystemExit as exc:
                assert text in str(exc), (text, str(exc))
            env.cfg = saved
            env.write_config()
    finally:
        env.close()


def test_static_no_destructive_paths():
    bad = {'remove', 'unlink', 'rmtree', 'rmdir', 'truncate', 'rename', 'replace', 'kill', 'killpg'}
    found = {}
    for n in ('serial_driver.py', 'expected_set.py', 'v4_rules.py', 'verify_full_h5.py'):
        tree = ast.parse((V4 / n).read_text(encoding='utf-8'))
        hits = sorted({node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute) and node.attr in bad})
        found[n] = hits
    assert all(not v for v in found.values()), found
    driver = (V4 / 'serial_driver.py').read_text(encoding='utf-8')
    accept = driver[driver.index('def accept_residual'):driver.index('def detach')]
    for op in ('reserve(', 'commit(', 'hold(', 'close_held(', 'extend(', 'authorize_write('):
        assert 'client.' + op not in accept and 'ledger.' + op not in accept, op
    assert 'client = StatusOnly(' in accept  # the only ledger handle in accept_residual exposes status() alone
    return found


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
