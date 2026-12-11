"""CL v0.76.2 stage A flow tests of supplement_committed.py (local; no server, no socket).

As the v0.75 stage A flow tests: the real ledger code cross_stage_ledger.py (81af7620) as an in-process
LedgerScheduler on a temp SQLite behind a fake client (seen by the tool only through serial_driver.StatusOnly), the
real d_parent / serial_driver v4 / v4_rules (byte copies of the deployment set), and a fake SUPP_EXPECT shell that
writes what the real supervisor + expected_set.py would (expected_set.json in the worker's format, with the
S-derived checker inputs and their SHA-256, and a checker output whose H is set per case).  Only launch_shell /
exit_proof (Linux /proc + systemd) and _processes_referencing are replaced.
Run with python -B (no bytecode is written next to any source)."""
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

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
CL76 = HERE.parent  # CL v0.81 B-0 copy: the B-0 folder (cl81_b0_supplement)
T5 = Path(r'D:\Codex\2026-10-23\task-5')
V4 = T5 / 'cl75_driver_v4'
S0_CODE = T5 / r'cl61_h5_contract\stage0\code'
S1R2_CODE = T5 / r'cl61_h5_contract\stage1r2\code'
C_DIR = T5 / r'task_D_batch6_index_gate_native_v0_6\package\C'
S0_FILES = ['d_parent.py', 'run_full_autobot_h5.py', 'base_dataset_provenance.py', 'shared_budget.py', 'ledger_client.py']
V4_FILES = ['serial_driver.py', 'expected_set.py', 'v4_rules.py', 'verify_full_h5.py', 'dev_filter_confirm.py']
EVENTS = 'low 0\nhigh 0\nmax 0\noom 0\noom_kill 0\noom_group_kill 0'
B6, B7 = 'train-s02-batch-0006', 'train-s02-batch-0007'
CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
MD_SHA = 'f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf'
A_IDS = [['v1', 'v2'], ['v3'], ['v4', 'ego'], ['ego']]
A_FIELDS = ['vehicle_day', 'recording_id', 'anchor_id', 'nominal_grid_timestamp_us', 'actual_anchor_timestamp_us',
            'actual_anchor_token', 'member_path', 'eligible_vehicle_target_count', 'eligible_vehicle_track_ids_json',
            'cache_key', 'cache_namespace_sha256', 'model_timestamps_sha256']
MOVING = ['trajectory_filter_vehicle_moving_distance_lt_2m']
TOKENS = {B6: 'c8f9bda2' + 'e' * 24, B7: '12840f22' + 'f' * 24}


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
    """One isolated project; behaviors[batch_id] = case name of the fake SUPP_EXPECT shell."""

    def __init__(self, name, behaviors=None):
        self.tmp = Path(tempfile.mkdtemp(prefix='cl76_%s_' % name)).resolve()
        self.behaviors = dict(behaviors or {})
        self.calls, self.shell_log = [], []
        code = self.tmp / 'code'
        code.mkdir()
        for n in S0_FILES:
            shutil.copy(S0_CODE / n, code / n)
        shutil.copy(S1R2_CODE / 'supervisor.py', code / 'supervisor.py')
        for n in V4_FILES:
            shutil.copy(V4 / n, code / n)
        shutil.copy(CL76 / 'supplement_committed.py', code / 'supplement_committed.py')
        self.code = code
        self.root = self.tmp / 'project'
        (self.root / 'data/h5').mkdir(parents=True)
        self.control = self.root / 'runtime/task_CL75_h5_serial'
        self.control.mkdir(parents=True)
        inputs = self.tmp / 'inputs'
        inputs.mkdir()
        self.inputs = inputs
        a_rows, ego_rows = [], []
        for bid in (B6, B7):
            for k, key in enumerate(keys_of(bid)):
                a_rows.append({'vehicle_day': 'd', 'recording_id': key[0], 'anchor_id': 'a', 'nominal_grid_timestamp_us': key[1],
                               'actual_anchor_timestamp_us': key[1], 'actual_anchor_token': 'tok%d' % k, 'member_path': 'm',
                               'eligible_vehicle_target_count': len(A_IDS[k]), 'eligible_vehicle_track_ids_json': ids_json(A_IDS[k]),
                               'cache_key': 'c', 'cache_namespace_sha256': 'n', 'model_timestamps_sha256': 'ts%d' % k})
                if 'ego' not in A_IDS[k]:
                    ego_rows.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                                     'all_reasons': MOVING if k == 0 else ['trajectory_filter_valid_ratio_lt_0_5'],
                                     'moving_distance_m': '0.41' if k == 0 else '7.5'})
        self.a_list = binding(inputs / 'A.csv.gz', gz_csv(A_FIELDS, a_rows))
        self.ego_exc = binding(inputs / 'a_ego_exclusions.json', json.dumps({'rows': ego_rows}).encode())
        self._modules()
        D = self.D
        batches, prior, seq = [], [], []
        for bid in (B6, B7):
            scenes = [{'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': 's%s%d' % (bid[-4:], k),
                       'export_name': 'sd_nuplan_v1.1_s%s%d.pkl' % (bid[-4:], k), 'path': '/p/%s/%d.pkl' % (bid, k),
                       'sha256': sha(b'%s%d' % (bid.encode(), k))} for k, key in enumerate(keys_of(bid))]
            ident = {'batch_id': bid, 'schema': 'task-d-train-c-bound-v0.1',
                     'rows': [{'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'start_token': 's%s%d' % (bid[-4:], k),
                               'expected_timestamps_sha256': 'ts%d' % k, 'actual_anchor_token': 'tok%d' % k}
                              for k, key in enumerate(keys_of(bid))]}
            targets = sum(len(x) for x in A_IDS)
            out = self.root / ('data/h5/%s-autobot-full%s' % (bid, '-r2' if bid == B6 else ''))
            out.mkdir()
            for n, data in (('0.h5', b'h' * 5000), ('provenance.jsonl', b'{}\n'), ('gate_report.json', b'{}')):
                (out / n).write_bytes(data)
            (out / 'checker_plan.json').write_text(json.dumps({'mode': 'READ_ONLY_PRODUCTION', 'batches': [
                {'identities': {'path': 'x', 'sha256': 'y'}, 'target_artifact': {'path': 'z', 'sha256': 'w'},
                 'a_targets': self.a_list}]}))
            tree = self.C._tree_state(out)
            tok = TOKENS[bid]
            task = ('cl65-%s-autobot-full-r2' if bid == B6 else 'cl63-%s-autobot-full') % bid
            R = D.batch_reservation(targets)
            self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                                   (tok, task, 'autobot_h5', 'c', str(out.resolve()), R, tree['actual_allocated_bytes'],
                                    'COMMITTED', 1, 1))
            manifest_sha = D.sha256_manifest(out)
            rx = {'status': 'COMMITTED', 'token': tok, 'reservation_bytes': R, 'steps': [
                {'step': 'two_snapshots', 'first': tree, 'second': tree},
                {'step': 'commit', 'manifest_sha256': manifest_sha, 'post_commit_tree_equal': True,
                 'result': {'committed_bytes': tree['actual_allocated_bytes'], 'artifact_id': 'art' + bid[-1]}}]}
            receipt = binding(inputs / (bid + '.receipt.json'), json.dumps(rx).encode())
            prior.append({'batch_id': bid, 'token': tok, 'task_id': task, 'output_root': str(out), 'receipt': receipt})
            own = {'task_id': task, 'component': 'c', 'output_root': str(out), 'targets': targets, 'anchors': len(A_IDS),
                   'scene_manifest': binding(inputs / (bid + '.scene_manifest.json'), json.dumps({'batch_id': bid, 'scenes': scenes}).encode()),
                   'a_targets': self.a_list, 'conversion_binding': binding(inputs / (bid + '.cb.json'), json.dumps(ident).encode()),
                   'start_tokens': None, 'dataset_mapping': binding(inputs / (bid + '.mapping.pkl'), b'm' + bid.encode()),
                   'scenario_root': '/p/%s/scenes/index' % bid}
            if bid == B7:
                seq.append({'batch_id': bid, 'kind': 'TRAIN', **own})
            batches.append({'batch_id': bid, 'label': bid, 'token': tok, 'receipt': receipt, 'committed_tree_state': tree,
                            'committed_actual_bytes': tree['actual_allocated_bytes'], 'commit_manifest_sha256': manifest_sha,
                            'artifact_id': 'art' + bid[-1], 'reservation_bytes': R, **own})
        self.by_id = {b['batch_id']: b for b in batches}
        R4 = self.R
        dummy = lambda n: binding(inputs / n, ('dummy ' + n).encode())
        self.cfg = {
            'schema': 'cl76-supplement-config-v1', 'status': 'TEST', 'code_dir': str(code),
            'code_sha256': {n: sha_path(code / n) for n in S0_FILES + ['supervisor.py'] + V4_FILES + ['supplement_committed.py']},
            'c_dir': str(C_DIR), 'cross_stage_ledger_sha256': sha_path(C_DIR / 'cross_stage_ledger.py'),
            'endpoint': {'kind': 'tcp', 'port': 1}, 'project_root': str(self.root), 'python': '/py',
            'control_dir': str(self.control), 'e_dir': '/e', 'e_sha256': {'run_dynamic_autobot_sample.py': 'w' * 64},
            'unitraj_root': '/u', 'unitraj_source_sha256': {}, 'provenance_base_dataset': dummy('prov.py'),
            'read_config': dummy('read_config.json'), 'tmpfs_bytes': 2 << 30, 'rlimit_as_bytes': 16 << 30,
            'wall_seconds': 21600, 'memory_max_bytes': 12 << 30, 'checker_timeout_seconds': 7200,
            'devfilter_rlimit_fsize_bytes': 64 << 20, 'external_inflight_bytes': 0, 'sequence': seq,
            'approved_contract_sha256': R4.APPROVED_CONTRACT_SHA256, 'rule_version': R4.RULE_VERSION,
            'checker_sha256': CHECKER_SHA, 'metadrive_sha256': MD_SHA, 'a_ego_exclusions': self.ego_exc,
            'resume': {'start': 'train-s02-batch-0009', 'prior_committed': prior, 'accepted': []}, 'acceptance': [],
            'supplement': {'schema': 'cl76-supplement-section-v1', 'order': [B6, B7], 'batches': batches}}
        self.write_config()

    def _modules(self):
        for mod in ('serial_driver', 'd_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client', 'v4_rules',
                    'supplement_committed'):
            sys.modules.pop(mod, None)
        sys.path[:0] = [str(self.code), str(C_DIR)]
        import cross_stage_ledger as C
        import d_parent as D
        import v4_rules as R
        self.C, self.D, self.R = C, D, R
        budgets = {n: C.Budget(n, cap, 4294967296) for n, cap in
                   (('scenes', 900_000_000_000), ('wayformer_h5', 2_250_000_000_000), ('autobot_h5', 1_100_000_000_000))}
        lcfg = C.LedgerConfig(self.root, self.root / 'ledger.sqlite3', 4_000_000_000_000, budgets, (), {'kind': 'tcp', 'port': 1}, 4096, 65536)
        self.ledger = C.LedgerScheduler(lcfg, disk_free=lambda p: 8 * 10 ** 12, process_refs=lambda r, i: [],
                                        sleeper=lambda s: None)
        for name in ('reserve', 'authorize_write', 'commit', 'hold', 'close_held', 'extend'):
            original = getattr(self.ledger, name)
            setattr(self.ledger, name, (lambda n, f: (lambda **kw: self.calls.append(n) or f(**kw)))(name, original))
        fake = types.ModuleType('ledger_client')
        fake.LedgerClient = lambda endpoint: self.ledger
        sys.modules['ledger_client'] = fake
        D.launch_shell = self.fake_launch
        D.exit_proof = lambda unit, outer, output_root, refs: {'ok': True}
        C._processes_referencing = lambda root, ignore: []
        import serial_driver as S
        import supplement_committed as SC
        self.S, self.SC = S, SC

    def write_config(self):
        raw = json.dumps(self.cfg, sort_keys=True).encode()
        self.cfg_path = self.tmp / ('config_%d.json' % len(list(self.tmp.glob('config_*.json'))))
        self.cfg_path.write_bytes(raw)
        self.cfg_sha = sha(raw)

    # ---------- fake SUPP_EXPECT shell ----------
    def rx(self, plan_path):
        return {'schema': 'cl61-supervisor-receipt-v2', 'status': 'WORKER_EXIT_0', 'worker_exit': 0, 'stop_reason': None,
                'plan_sha256': sha_path(plan_path), 'sampled': {'memory.swap.current_max': 0},
                'worker_start_unix_ns': 10 ** 9, 'worker_end_unix_ns': 3 * 10 ** 9, 'worker_rusage': {'ru_maxrss_kib': 1},
                'other_reaped': None,
                'cgroup_final': {'memory.events': EVENTS, 'memory.swap.current': '0', 'memory.swap.peak': '0', 'memory.peak': '1'}}

    def expected_set(self, plan, plan_path, behavior):
        ex = plan['expect']
        bid = ex['batch_id']
        keys = keys_of(bid)
        s = [list(x) for x in A_IDS]
        ident = [{'in_a': True, 'a_ids_absent_from_scene': [], 'in_identity_binding': True, 'start_token_matches': True,
                  'timestamps_sha_matches': True, 'anchor_token_matches': True} for _ in keys]
        numeric_out, er = [], None
        parts = behavior.split('+')
        if 'diff' in parts or behavior == 'h_eq_s_d':
            s[0].append('ego')                       # one class I entry (anchor 0: ego excluded by A for moving distance)
        if 'reverse' in parts:
            s[2].remove('v4')
        if 'membership' in parts:
            er = [list(x) for x in s]
            er[1].append('v8')
        if 'int' in parts:
            numeric_out = [{'recording_id': keys[1][0], 'actual_anchor_timestamp_us': keys[1][1], 'scenario_id': 's',
                            'export_name': 'e', 'track_id': 'v3', 'field': 'valid_length', 'kind': 'int_mismatch',
                            'stored': {'int': 81}, 'recalc': {'int': 80}}]
        if behavior == 'unclassified':
            s[1].append('ego')                       # anchor 1: A excluded ego for another reason -> unclassified
        er = er or [list(x) for x in s]
        anchors = [{'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': 's%s%d' % (bid[-4:], k),
                    'export_name': 'n', 'sdc_id': 'ego', 's_ids': sorted(s[k]), 'erecalc_ids': sorted(er[k]),
                    'filter_returned_count': len(s[k]), 'identity': ident[k]} for k, key in enumerate(keys)]
        mism = [{'recording_id': a['recording_id'], 'actual_anchor_timestamp_us': a['actual_anchor_timestamp_us'], 'same': False}
                for a in anchors if a['s_ids'] != a['erecalc_ids']]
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
        s_set = {(key[0], key[1], t) for k, key in enumerate(keys) for t in s[k]}
        a_set = {(key[0], key[1], t) for k, key in enumerate(keys) for t in A_IDS[k]}
        h = set(s_set) if behavior == 'h_eq_s_d' else set(a_set)   # v3 registered H = A for both batches
        if 'h_extra' in parts:
            h.add((keys[1][0], keys[1][1], 'v9'))
        table = [{'identity': list(t), 'expected': int(t in s_set), 'actual': int(t in h)} for t in sorted(s_set | h)]
        passed = h == s_set
        out = {'status': 'PASS' if passed else 'FAIL', 'targets_expected': len(s_set), 'targets_actual': len(h),
               'missing_count': len(s_set - h), 'unexpected_count': len(h - s_set), 'duplicate_identity_count': 0,
               'unmapped_count': 0, 'identity_count_table': table, 'scene_sdc_status': 'PASS',
               'scene_sdc_mappings_expected': len(keys), 'scene_sdc_mappings_passed': len(keys),
               'scene_sdc_evidence': [{'identity': list(key), 'sdc_id': 'ego', 'pass': True} for key in keys],
               'a_sha256': self.a_list['sha256'] if 'checker_A' in parts else tsha, 'sample_sha256': ssha,
               'checker_execution': {'code_sha256': CHECKER_SHA, 'plan_sha256': psha}}
        t0 = 10 ** 18
        order = {'s_scan_done_unix_ns': t0, 's_inputs_bound_unix_ns': t0 + 10, 'checker_started_unix_ns': t0 + 20,
                 'checker_ended_unix_ns': t0 + 30}
        if 'order' in parts:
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
                'S': {'anchors': len(keys), 'triples': len(s_set)}, 'anchors': anchors,
                'membership': {'mismatch_count': len(mism), 'mismatches': mism},
                'numeric': {'tracks_compared': 40, 'fields_seen': {'moving_distance': 40},
                            'within_tolerance': {'moving_distance': {'count': 2, 'max_abs_diff': 4.4e-16}},
                            'out_of_rule_count': len(numeric_out), 'out_of_rule': numeric_out, 'track_set_mismatches': []},
                'stored_summary_untouched': {'ok': True, 'failures': []}, 'preprocess_errors': {'stored': [], 'recalc': []},
                'checker': {'code_sha256': CHECKER_SHA, 'returncode': 0 if passed else 1, 'stdout_json': out,
                            'inputs': {'expected_targets': {'sha256': tsha, 'b64': base64.b64encode(targets_raw).decode()},
                                       'expected_sample': {'sha256': ssha, 'json': sample_raw.decode()},
                                       'plan': {'sha256': psha, 'json': plan_raw.decode()}}},
                'order': order, 'timing': {'scan_seconds': 1.0}}

    def fake_launch(self, unit, command, wall, stderr_path, on_line=None, kill_after=None):
        plan_path = Path(command[-1])
        plan = json.loads(plan_path.read_text())
        bid, role = plan['batch_id'], plan['role']
        behavior = self.behaviors.get(bid, 'consistent')
        self.shell_log.append({'batch_id': bid, 'role': role, 'shell': plan['shell'], 'expect': plan['expect'],
                               'command': command})
        out = Path(plan['shell']['product_dir'])
        (out / 'expected_set.json').write_text(json.dumps(self.expected_set(plan, plan_path, behavior)))
        (out / plan['shell']['receipt_name']).write_text(json.dumps(self.rx(plan_path)))
        if behavior == 'mutate_product':  # simulated product change during the shell -> (c7) must fail
            with open(Path(plan['expect']['product_dir']) / 'provenance.jsonl', 'ab') as h:
                h.write(b'x')
        return {'unit': unit, 'command': command, 'returncode': 0, 'outer': {'pid': 999999, 'start_ticks': 1},
                'lines': [{'kind': 'heartbeat'}], 'stderr': '', 'killed_by_parent': None,
                'started_unix_ns': 10 ** 18, 'ended_unix_ns': 10 ** 18 + 5 * 10 ** 9}

    # ---------- helpers ----------
    def run(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = self.SC.main(['supplement_committed.py', 'run', str(self.cfg_path), self.cfg_sha])
        return rc, [json.loads(l) for l in buf.getvalue().splitlines() if l.startswith('{')]

    def record(self, bid):
        p = self.control / 'supplement' / ('SUPPLEMENT_%s.json' % TOKENS[bid])
        return (json.loads(p.read_text(encoding='utf-8')), p.read_bytes()) if p.exists() else (None, None)

    def run_reports(self, bid):
        return [json.loads(p.read_text(encoding='utf-8'))
                for p in sorted((self.control / 'supplement' / TOKENS[bid]).glob('run-*/SUPPLEMENT_RUN_REPORT.json'))]

    def close(self):
        self.ledger.close()
        for mod in ('serial_driver', 'd_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client', 'v4_rules',
                    'supplement_committed'):
            sys.modules.pop(mod, None)
        sys.path[:] = [p for p in sys.path if not p.startswith(str(self.tmp)) and p != str(C_DIR)]
        shutil.rmtree(self.tmp, ignore_errors=True)


RESULTS, DETAILS = {}, {}


def case(fn):
    try:
        DETAILS[fn.__name__] = fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        import traceback
        RESULTS[fn.__name__] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-800:])


def blocked_at_6(env, rc):
    """batch 6 BLOCKED: rc 1, record result BLOCKED (c7 passed), batch 7 never started, no ledger write."""
    assert rc == 1, rc
    rec, raw = env.record(B6)
    assert rec is not None and rec['result'] == 'BLOCKED', rec and rec['result']
    assert [x['batch_id'] for x in env.shell_log] == [B6], env.shell_log
    assert not (env.control / 'supplement' / TOKENS[B7]).exists() and env.record(B7)[0] is None
    assert env.calls == [], env.calls
    return rec


def test_consistent_both_batches_and_step_order():
    env = Env('consistent')
    try:
        rc, rows = env.run()
        assert rc == 0, rows[-3:]
        out = {}
        for bid in (B6, B7):
            rec, raw = env.record(bid)
            assert rec['result'] == 'CONSISTENT', rec['result_reasons']
            assert rec['step_order'] == list(env.SC.STEP_ORDER), rec['step_order']
            assert all(v['ok'] for v in rec['checks'].values()), rec['checks']
            assert rec['H_vs_S'] == {'missing': 0, 'extra': 0, 'duplicates': 0, 'unmapped': 0}
            assert rec['H_vs_A'] == {'H_minus_A': 0, 'A_minus_H': 0, 'duplicates': 0, 'unmapped': 0}
            assert rec['identity_before'] == rec['identity_after'] and rec['S_minus_H'] == []
            tp = rec['time_points']
            assert tp['s_scan_done_unix_ns'] <= tp['s_inputs_bound_unix_ns'] <= tp['checker_started_unix_ns'] <= tp['checker_ended_unix_ns']
            out[bid] = {'counts': rec['counts'], 'verification_status': rec['verification_status']}
        assert env.calls == [], env.calls
        printed = [r for r in rows if r.get('event') == 'supplement_written']
        assert [r['record']['batch_id'] for r in printed] == [B6, B7]
        return out
    finally:
        env.close()


def test_supp_shell_is_accept_expect_shell():
    env = Env('shell')
    try:
        rc, rows = env.run()
        assert rc == 0, rows[-3:]
        out = {}
        for x in env.shell_log:
            b = env.by_id[x['batch_id']]
            rundir = Path(x['shell']['product_dir'])
            assert x['role'] == 'SUPP_EXPECT' and x['shell']['receipt_name'] == 'supervisor_receipt_supp_expect.json'
            assert x['shell']['writable_dirs'] == [str(rundir)]
            assert rundir.parent.parent == env.control / 'supplement' and rundir.parent.name == b['token']
            assert rundir.name.startswith('run-')
            assert x['shell']['rlimit_fsize_bytes'] == b['reservation_bytes'] == env.D.batch_reservation(b['targets'])
            assert x['expect']['product_dir'] == b['output_root'] and x['expect']['output'] == str(rundir / 'expected_set.json')
            bcfg = env.SC.batch_cfg(env.cfg, b)
            ref, worker = env.S.expect_plan(bcfg, 'ACCEPT_EXPECT', rundir, b['reservation_bytes'])
            mine = dict(x['shell'])
            mine.pop('worker_argv')
            assert {k: v for k, v in mine.items() if k != 'receipt_name'} == {k: v for k, v in ref['shell'].items() if k != 'receipt_name'}
            assert x['expect'] == ref['expect']
            assert x['command'][-1].endswith('plan_supp_expect.json') and 'supervisor.py' in x['command'][-2]
            out[x['batch_id']] = {'writable_dirs': x['shell']['writable_dirs'], 'fsize': x['shell']['rlimit_fsize_bytes'],
                                  'tmpfs_bytes': x['shell']['tmpfs_bytes'], 'max_files': x['shell']['max_files']}
        return out
    finally:
        env.close()


def test_differences_registered_one_class_I():
    env = Env('diff', {B6: 'diff'})
    try:
        rc, rows = env.run()
        assert rc == 0, rows[-3:]
        rec, raw = env.record(B6)
        assert rec['result'] == 'DIFFERENCES_REGISTERED', rec['result_reasons']
        assert rec['H_vs_S'] == {'missing': 1, 'extra': 0, 'duplicates': 0, 'unmapped': 0}
        assert rec['counts']['class_I'] == 1 and rec['counts']['class_II'] == rec['counts']['reverse'] == rec['counts']['unclassified'] == 0
        (item,) = rec['S_minus_H']
        k0 = keys_of(B6)[0]
        assert (item['recording_id'], item['actual_anchor_timestamp_us'], item['scenario_id'], item['track_id']) == (k0[0], k0[1], 's00060', 'ego')
        assert item['a_exclusion_reasons'] == MOVING and item['a_moving_distance_m'] == '0.41'
        assert set(item) == {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'track_id', 'a_exclusion_reasons',
                             'a_moving_distance_m', 's_moving_distance', 's_moving_distance_note'}
        text = raw.decode('utf-8')
        assert '接受' not in text and 'accept' not in text.lower(), 'record mentions acceptance'
        assert env.record(B7)[0]['result'] == 'CONSISTENT'      # batch 7 still runs after a registered difference
        return {'S_minus_H': rec['S_minus_H'], 'statuses_for_report_only': rec['statuses']}
    finally:
        env.close()


def test_mixed_errors_each_blocked():
    out = {}
    for behavior, expect_failed in (('diff+reverse', 'reverse'), ('diff+membership', 'c2'), ('diff+int', 'c3'),
                                    ('diff+h_extra', 'c4'), ('diff+checker_A', 'c1'), ('diff+order', 'c1'),
                                    ('unclassified', 'unclassified'), ('h_eq_s_d', 'c4')):
        env = Env(behavior.replace('+', '_'), {B6: behavior})
        try:
            rc, rows = env.run()
            rec = blocked_at_6(env, rc)
            failed = [k for k, v in rec['checks'].items() if not v['ok']]
            text = ' '.join(rec['result_reasons'])
            if expect_failed.startswith('c'):
                assert expect_failed in failed, (behavior, failed)
            else:
                assert expect_failed in text, (behavior, rec['result_reasons'])
            if behavior == 'diff+checker_A':
                assert rec['c1']['s_binding']['checker consumed the S targets'] is False
            if behavior == 'diff+order':
                assert rec['c1']['order']['ok'] is False
            if behavior == 'h_eq_s_d':
                assert rec['H_vs_S']['missing'] == rec['H_vs_S']['extra'] == 0 and rec['counts']['class_I'] == 1
            out[behavior] = {'failed_checks': failed, 'reasons': rec['result_reasons'], 'H_vs_S': rec['H_vs_S'],
                             'H_vs_A': rec['H_vs_A'], 'counts': {k: rec['counts'][k] for k in ('class_I', 'class_II', 'reverse', 'unclassified')}}
        finally:
            env.close()
    return out


def test_layer_a_refusals_never_enter_shell():
    out = {}
    for label in ('ledger_not_committed', 'tree_state_differs', 'actual_differs'):
        env = Env('la_' + label)
        try:
            b = env.by_id[B6]
            if label == 'ledger_not_committed':
                env.ledger.db.execute("UPDATE reservations SET state='HELD' WHERE token=?", (b['token'],))
            elif label == 'tree_state_differs':
                (Path(b['output_root']) / 'extra.txt').write_text('x')
            else:
                env.ledger.db.execute("UPDATE reservations SET actual_written_bytes=actual_written_bytes+1 WHERE token=?", (b['token'],))
            rc, rows = env.run()
            assert rc == 1 and env.shell_log == [], (label, env.shell_log)
            assert env.record(B6)[0] is None and not (env.control / 'supplement' / TOKENS[B7]).exists()
            (rep,) = env.run_reports(B6)
            assert rep['steps'] == ['a_files'] and 'result' not in rep and rep['layer_a']['problems']
            assert env.calls == []
            out[label] = rep['layer_a']['problems']
        finally:
            env.close()
    return out


def test_identity_after_differs_no_result_anywhere():
    env = Env('c7', {B6: 'mutate_product'})
    try:
        rc, rows = env.run()
        assert rc == 1
        assert env.record(B6)[0] is None, 'a SUPPLEMENT record was written although (c7) failed'
        with_result = []
        for p in (env.control / 'supplement').rglob('*.json'):
            doc = json.loads(p.read_text(encoding='utf-8'))
            if isinstance(doc, dict) and 'result' in doc:
                with_result.append(str(p))
        assert with_result == [], with_result
        assert not any(r.get('event') == 'supplement_written' for r in rows)
        (rep,) = env.run_reports(B6)
        assert rep['record_status'] == 'INVALID' and rep['checks']['c7']['ok'] is False
        assert rep['steps'] == ['a_files', 'b_shell', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7'], rep['steps']
        assert not (env.control / 'supplement' / TOKENS[B7]).exists()
        return {'steps': rep['steps'], 'identity_before_h5': rep['checks']['c7']['identity_before']['provenance_sha256'],
                'identity_after_h5': rep['checks']['c7']['identity_after']['provenance_sha256']}
    finally:
        env.close()


def test_mapping_pure_function_table():
    env = Env('map')
    try:
        SC = env.SC
        ok = {'ok': True}
        k = ('r', 1, 'ego')
        c6 = lambda ci, **kw: {'ok': True, 'counts': {'class_I': len(ci), 'class_II': kw.get('ii', 0), 'reverse': kw.get('rev', 0),
                                                      'unclassified': kw.get('un', 0)},
                               'details': {'class_I': [{'recording_id': x[0], 'actual_anchor_timestamp_us': x[1], 'track_id': x[2]} for x in ci]}}
        c5 = lambda miss, extra=0: {'ok': True, 'missing': len(miss), 'extra': extra, 'missing_items': [list(x) for x in miss]}
        base = {'c1': ok, 'c2': ok, 'c3': ok, 'c4': ok, 'c7': ok}
        table = {
            'consistent': ({**base, 'c5': c5([]), 'c6': c6([])}, 'CONSISTENT'),
            'registered': ({**base, 'c5': c5([k]), 'c6': c6([k])}, 'DIFFERENCES_REGISTERED'),
            'H=S but D': ({**base, 'c5': c5([]), 'c6': c6([k])}, 'BLOCKED'),
            'extra': ({**base, 'c5': c5([k], 1), 'c6': c6([k])}, 'BLOCKED'),
            'class II': ({**base, 'c5': c5([k]), 'c6': c6([k], ii=1)}, 'BLOCKED'),
            'S\\H not class I': ({**base, 'c5': c5([('r', 2, 'ego')]), 'c6': c6([k])}, 'BLOCKED'),
            'c7 false': ({**base, 'c7': {'ok': False}, 'c5': c5([]), 'c6': c6([])}, 'BLOCKED'),
        }
        got = {name: SC.map_result(c)[0] for name, (c, _) in table.items()}
        assert got == {name: want for name, (_, want) in table.items()}, got
        return got
    finally:
        env.close()


def test_committed_check_is_the_v4_resume_code():
    """committed_problems == serial_driver v4 start_problems L968-L990 (batch 6 r2 / 7 block), line by line."""
    src = (V4 / 'serial_driver.py').read_text(encoding='utf-8').splitlines()
    start = next(i for i, l in enumerate(src) if l.strip() == "for p in cfg['resume']['prior_committed']:")
    end = next(i for i, l in enumerate(src) if l.strip() == "for a in cfg['resume']['accepted']:")
    v4 = [l.strip() for l in src[start + 1:end] if l.strip() and l.strip() != 'covered.add(bid)']
    mine_src = (CL76 / 'supplement_committed.py').read_text(encoding='utf-8').splitlines()
    m0 = next(i for i, l in enumerate(mine_src) if l.startswith('def committed_problems'))
    m1 = next(i for i, l in enumerate(mine_src) if l.startswith('def layer_a'))
    body = [l.strip() for l in mine_src[m0 + 1:m1] if l.strip()]
    body = body[body.index('problems = []') + 1:]
    body = [l for l in body if l != 'return problems, rx']
    v4 = ['return problems, None' if l == 'continue' else l for l in v4]
    assert body == v4, '\n'.join('%r | %r' % x for x in zip(body, v4) if x[0] != x[1])
    return {'v4_lines': '%d-%d' % (start + 2, end), 'compared_lines': len(v4)}


def test_static_no_ledger_write_no_destructive():
    tree = ast.parse((CL76 / 'supplement_committed.py').read_text(encoding='utf-8'))
    write = {'reserve', 'authorize_write', 'commit', 'hold', 'close_held', 'extend'}
    bad = {'remove', 'unlink', 'rmtree', 'rmdir', 'truncate', 'rename', 'replace', 'kill', 'killpg'}
    calls = sorted({n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                    and n.func.attr in write})
    attrs = sorted({n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr in bad})
    assert calls == [] and attrs == [], (calls, attrs)
    text = (CL76 / 'supplement_committed.py').read_text(encoding='utf-8')
    assert 'client = S.StatusOnly(LedgerClient(' in text and text.count('LedgerClient(') == 1
    return {'ledger_write_calls': calls, 'destructive_attributes': attrs}


def test_config_derivation_and_load():
    base = json.loads((V4 / r'stage_b\SERIAL_CONFIG_v4_BOUND.json').read_bytes())
    raw = (CL76 / r'config\SUPPLEMENT_CONFIG_v1_B0.json').read_bytes()
    cfg = json.loads(raw)
    changed = sorted(k for k in base if base[k] != cfg.get(k))
    added = sorted(set(cfg) - set(base))
    assert changed == ['code_dir', 'code_sha256', 'schema'] and added == ['supplement'], (changed, added)
    assert {k: v for k, v in cfg['code_sha256'].items() if k != 'supplement_committed.py'} == base['code_sha256']
    deploy = CL76 / r'deploy\task_CL76_supplement_v1'
    for name, digest in cfg['code_sha256'].items():
        assert sha_path(deploy / name) == digest, name
    for b in cfg['supplement']['batches']:
        rx_local = {B6: T5 / r'cl61_h5_contract\stage1r2\evidence\final\files\control\D_PARENT_RECEIPT.json',
                    B7: T5 / r'cl63_serial_driver\launch_v0_72\evidence\final\files\runtime\task_CL72_h5_serial'
                             r'\train-s02-batch-0007\run-1793119436212479036\BATCH_RECEIPT.json'}[b['batch_id']]
        assert sha_path(rx_local) == b['receipt']['sha256']
    for mod in ('serial_driver', 'v4_rules', 'supplement_committed'):
        sys.modules.pop(mod, None)
    sys.path.insert(0, str(deploy))
    try:
        import supplement_committed as SC
        import d_parent as D
        loaded = SC.load_config(CL76 / r'config\SUPPLEMENT_CONFIG_v1_B0.json', sha(raw))
        assert all(b['reservation_bytes'] == D.batch_reservation(b['targets']) for b in loaded['supplement']['batches'])
        try:
            SC.check_code(loaded)
            raise AssertionError('check_code passed outside the server code dir')
        except SystemExit as exc:
            refused = str(exc)
    finally:
        sys.path.remove(str(deploy))
        for mod in ('serial_driver', 'v4_rules', 'supplement_committed', 'd_parent'):
            sys.modules.pop(mod, None)
    return {'config_sha256': sha(raw), 'changed': changed, 'added': added, 'check_code_off_server': refused}


def test_b0_product_referenced_refuses_before_shell():
    """B-0: layer (a) passes, a process references the product (the /proc scan is replaced, as for every case here; the
    real scan is covered by test_b0_product_reference_wsl.py) -> no SUPP_EXPECT shell, no record, exit 4 (not 1)."""
    env = Env('b0_refs')
    try:
        b = env.by_id[B6]
        hit = [{'pid': 4242, 'reasons': ['fd:3']}]
        seen = []
        env.C._processes_referencing = lambda root, ignore: seen.append((str(root), sorted(ignore))) or hit
        rc, rows = env.run()
        assert rc == env.SC.EXIT_PRODUCT_REFERENCED == 4, rc
        assert env.shell_log == [], env.shell_log
        assert env.record(B6)[0] is None and not (env.control / 'supplement' / TOKENS[B7]).exists()
        (rep,) = env.run_reports(B6)
        assert rep['steps'] == ['a_files'] and 'result' not in rep, rep['steps']
        assert rep['outcome'] == 'REFUSED_BEFORE_SHELL_PRODUCT_REFERENCED (BLOCKED)'
        assert rep['layer_a']['product_references'] == hit
        assert rep['layer_a']['problems'] == ['a process references the product dir']
        assert seen == [(str(Path(b['output_root'])), [os.getpid()])], seen
        assert env.calls == []
        assert any(r.get('event') == 'supplement_refused_product_referenced' for r in rows)
        return {'returncode': rc, 'outcome': rep['outcome'], 'problems': rep['layer_a']['problems'], 'scan_args': seen}
    finally:
        env.close()


def test_b0_no_reference_proceeds_and_records_empty_list():
    env = Env('b0_norefs')
    try:
        rc, rows = env.run()
        assert rc == 0, rows[-3:]
        for bid in (B6, B7):
            (rep,) = env.run_reports(bid)
            assert rep['layer_a']['product_references'] == [] and rep['result'] == 'CONSISTENT'
        return {'returncode': rc}
    finally:
        env.close()


def test_b0_check_is_the_accept_residual_code():
    """The two B-0 lines are serial_driver v4 accept_residual L1254 (expression) and L1263-L1264 (verbatim), placed after
    layer (a) and before the shell launch."""
    src = (V4 / 'serial_driver.py').read_text(encoding='utf-8').splitlines()
    expr = "C._processes_referencing(out, {os.getpid()}) if out.is_dir() else None"
    assert expr in src[1253], src[1253]
    assert src[1262].strip() == "if layer_b['product_references']:"
    assert src[1263].strip() == "problems.append('a process references the product dir')"
    mine = (CL76 / 'supplement_committed.py').read_text(encoding='utf-8').splitlines()
    i = next(k for k, l in enumerate(mine) if l.strip() == "layer_b = {'product_references': %s}" % expr)
    assert mine[i + 1].strip() == src[1262].strip() and mine[i + 2].strip() == src[1263].strip()
    a = next(k for k, l in enumerate(mine) if 'layer, problems, ident = layer_a(b, client, D, C)' in l)
    s = next(k for k, l in enumerate(mine) if 'run, plan_sha = launch_supp(' in l)
    assert a < i < s
    return {'v4_lines': [1254, 1263, 1264], 'b0_lines': [i + 1, i + 2, i + 3], 'after_layer_a_line': a + 1, 'before_shell_line': s + 1}


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
