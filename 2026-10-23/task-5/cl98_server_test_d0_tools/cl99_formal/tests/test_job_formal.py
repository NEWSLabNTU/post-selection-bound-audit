# -*- coding: utf-8 -*-
"""CL v0.99 formal job tools on the rev10 entry: the real launcher, config checks, train_entry, budget path, publisher, controlled stop and
ledger semantics on loopback, with the rev10 stand-ins for the model and Lightning; then the job's own readers, from its text, over what the
entry wrote; the decision and F8(2) parent checks; the runners' local checks.  20 synthetic roots of 66 samples (11 steps, tail 40) stand
for the real list in shape only.  Nothing here reaches a server.
Run: python -B -W ignore tests/test_job_formal.py -v"""
import ast
import copy
import hashlib
import json
import math
import os
import shutil
import stat
import struct
import sys
import threading
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TOOLS = HERE.parent
REV10 = HERE / 'rev10'
sys.path.insert(0, str(REV10 / 'tests'))
sys.path.insert(1, str(TOOLS))
sys.path.insert(2, str(HERE))
sys.dont_write_bytecode = True
import fixture_factory as ff  # noqa: E402
import entry_config as ec  # noqa: E402
import entry_stop  # noqa: E402
import lineage_check as lc  # noqa: E402
import runner_common_cl98 as C  # noqa: E402
import test_launcher_spec as ls  # noqa: E402
import train_entry  # noqa: E402
import run_formal as R  # noqa: E402
import run_formal_status as RS  # noqa: E402

ROOTS, PER_ROOT = 20, 66
SAMPLES = ROOTS * PER_ROOT
JOB_TEXT = (HERE / 'job_formal.py').read_bytes().decode('utf-8')
READERS = {'jsonl_rows', 'jsonl_of', 'hash_file', 'environment_problem', 'epochs_of', 'step_problems', 'exposure_problems', 'identity_problems', 'event_problems', 'lineage_problems',
           'budget_problems', 'end_record_problems', 'measure', 'affected_epochs', 'acceptance', 'decision_problems', 'parent_problems', 'run_config', 'check_components', 'present'}
DECIDED = {'others_on_card_policy': 'continue_disclose', 'run_wait_s': 7 * 86400, 'load_num_workers': 0, 'gpu_allocator_limit_mib': None, 'formal_stage_cap_bytes': ec.STAGE_TEST_CAP_BYTES, 'memory_constraint_f8_3': None}  # SYNTHETIC test values, no proposal


def job_namespace(payload, ddir):
    """The job's own functions from its text, with its module-level names set by hand."""
    tree = ast.parse(JOB_TEXT)
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in READERS) or (isinstance(n, ast.Assign) and any(getattr(t, 'id', None) in ('DECISIONS', 'OTHERS_POLICIES', 'TERMINAL_BY_RC') for t in n.targets))]
    ns = {'PAYLOAD': payload, 'DDIR': ddir, 'WD': payload.get('write_domain'), 'ROOTS': payload['roots'], 'LEDGER': payload.get('ledger', {}), 'json': json, 'math': math, 'struct': struct, 'os': os, 'stat': stat, 'hashlib': hashlib, 'CHUNK': 1 << 20, 'Refused': ValueError}
    exec(compile(ast.Module(keep, []), 'job_readers', 'exec'), ns)
    if os.name == 'nt':  # the job walks '/'-separated components on the server; here only the link check of each file is kept
        def components(path):
            s = os.lstat(path)
            if stat.S_ISLNK(s.st_mode):
                raise ValueError('unauthorized symlink component: %s' % path)
            return s
        ns['check_components'] = components
    return ns


class Base(unittest.TestCase):
    launch = ls.ServerPhaseFlowTests.launch
    tearDown = ls.ServerPhaseFlowTests.tearDown

    def setUp(self):
        ls.ServerPhaseFlowTests.setUp(self)
        self.fx = ff.Fixture(os.path.join(self.project, 'fxfull'), roots=ROOTS, samples=PER_ROOT, shuffle=False)
        self.row_values = dict(self.row_values, devices=[0])
        self.ddir = os.path.join(self.project, 'deploy')
        os.makedirs(os.path.join(self.ddir, 'frozen'))
        shutil.copy(self.fx.frozen_path, os.path.join(self.ddir, 'frozen', 'frozen_h_manifest.jsonl'))

    def formal_config(self, name, resume=None, control=None, **over):
        values = dict(self.row_values, run_identity=name, ledger_endpoint=self.endpoint, accelerator='gpu', train_batch_size=128, exp_name='fixed', write_domain=self.fx.base,
                      gpu_allocator_limit_mib=None, train_shuffle=False, drop_last=False, float32_matmul_precision='medium', learning_rate=0.01)
        values.update(over)
        values = self.fx.formal_values(output_name=name, control_name=control or ('control_' + name), overrides=values)
        values.update(resume or {})
        doc = ec.template()
        for key, value in values.items():
            if key in doc['fields'] and key != 'test_application':
                doc['fields'][key]['value'] = value
        if not resume:
            for key in ('parent_roots', 'verification_roots', 'approved_verification_rule_version'):
                doc['fields'][key]['value'] = ec.PENDING
        path = ff.write_json(os.path.join(self.fx.base, name + '.json'), doc)
        return path, ff.sha_file(path), values

    def payload(self, parent=None):
        return {'samples': SAMPLES, 'batch': 128, 'target_epochs': ec.FIXED_MAX_EPOCHS, 'parent': parent, 'roots': [{'root_id': r['root_id'], 'h_count': r['h_count']} for r in self.fx.roots],
                'common': {'seed': 20261006, 'load_num_workers': 0, 'approved_environment_exceptions': [], 'gpu_allocator_limit_mib': None, 'formal_stage_cap_bytes': ec.STAGE_TEST_CAP_BYTES, 'entry_code_sha256': None},
                'ledger': {'cap_bytes': ec.STAGE_TEST_CAP_BYTES}, 'decisions': dict(DECIDED)}

    def run_with_stop(self, name, after_epoch=1, **over):
        """An external request, as the separately approved write would come: after the first complete epoch is on disk, naming this run."""
        path, sha, values = self.formal_config(name, **over)
        result = {}
        thread = threading.Thread(target=lambda: result.update(out=self.launch('train', path, sha)))
        thread.start()
        lineage = os.path.join(values['output_dir'], lc.LINEAGE_FILE)
        deadline = time.monotonic() + 300
        while time.monotonic() < deadline:
            rows = lc.load_lines(lineage) if os.path.exists(lineage) else []
            if len([r for r in rows if r['kind'] == 'checkpoint_complete']) >= after_epoch:
                break
            time.sleep(0.02)
        start = [r for r in rows if r['kind'] == 'run_start'][0]
        with open(values['controlled_stop']['control_path'], 'xb') as handle:
            handle.write(json.dumps({'schema': entry_stop.SCHEMA, 'run_identity': name, 'run_id': start['run_id'], 'branch_id': start['branch_id'], 'request_id': 'req-1'}).encode('utf-8'))
        thread.join(900)
        return result['out'], values


class JobReadersOnTheEntry(Base):
    def test_finished_run_passes_the_job_acceptance(self):
        path, sha, values = self.formal_config('main')
        code, report = self.launch('train', path, sha)
        self.assertEqual(code, 0, report)
        self.assertEqual((report['status'], report['completed_epochs']), ('finished', 100))
        ns = job_namespace(self.payload(), self.ddir)
        run = {'reservation': self.row_values['budget_reservation_bytes']}
        why, record, row, start = ns['acceptance'](run, report, 'finished')
        self.assertEqual([w for w in why if not w.startswith('environment')], [], record)
        self.assertEqual(row['epoch'], 100)
        self.assertEqual(record['exposure']['facts']['rows'], 100 * 11)
        measured, windows = ns['measure'](report, [], {'stdout_bytes': 1, 'stderr_bytes': 1})
        self.assertEqual(sorted(windows), list(range(1, 101)))
        self.assertEqual(sum(w['samples'] for w in windows.values()), 100 * SAMPLES)
        self.assertEqual(self.sched.status()['reservations'][0]['state'], 'COMMITTED')
        # a finished report checked as a stop, and a tampered record, fail
        self.assertTrue(ns['acceptance'](run, report, 'controlled_stopped')[0])
        steps = os.path.join(report['run_dir'], 'step_log_rank0.jsonl')
        data = open(steps, 'rb').read().splitlines(keepends=True)
        os.chmod(steps, 0o644)
        with open(steps, 'wb') as handle:
            handle.write(b''.join(data[:-1]))
        self.assertTrue(ns['step_problems'](report['run_dir'], 1, 100))
        exposure = os.path.join(report['run_dir'], 'exposure_rank0.jsonl')
        rows = [json.loads(x) for x in open(exposure, 'rb').read().splitlines()]
        rows[500]['indices'] = list(reversed(rows[500]['indices']))
        os.chmod(exposure, 0o644)
        with open(exposure, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(''.join(json.dumps(r) + '\n' for r in rows))
        self.assertTrue(ns['exposure_problems'](report['run_dir'], 1, 100)[0])

    def test_controlled_stop_passes_as_such_and_only_as_such(self):
        (code, report), values = self.run_with_stop('stopped')
        self.assertEqual(code, train_entry.EXIT_CONTROLLED_STOP, report)
        k = report['completed_epochs']
        self.assertTrue(1 <= k < 100)
        ns = job_namespace(self.payload(), self.ddir)
        run = {'reservation': self.row_values['budget_reservation_bytes']}
        why, record, row, start = ns['acceptance'](run, report, 'controlled_stopped')
        self.assertEqual([w for w in why if not w.startswith('environment')], [], record)
        self.assertEqual(row['epoch'], k)
        self.assertEqual(len(record['events']['facts']['stop_accepted']), 1)
        self.assertTrue(ns['acceptance'](run, report, 'finished')[0], 'a prefix is never accepted as finished')
        self.assertEqual(ns['TERMINAL_BY_RC'], {0: 'finished', 12: 'controlled_stopped'})
        self.assertTrue(os.path.exists(values['controlled_stop']['control_path']))

    def test_early_return_is_no_terminal_state_of_the_job(self):
        ns = job_namespace(self.payload(), self.ddir)
        self.assertNotIn(train_entry.EXIT_EARLY_RETURN, ns['TERMINAL_BY_RC'])
        self.assertEqual(train_entry.EXIT_CONTROLLED_STOP, 12)


class DecisionsAndParent(Base):
    def test_decisions_have_no_default(self):
        payload = self.payload()
        payload['decisions'] = {}
        ns = job_namespace(payload, self.ddir)
        problems = ns['decision_problems']()
        for key in ns['DECISIONS']:
            self.assertTrue([p for p in problems if key in p], key)
        for bad in ({'others_on_card_policy': 'stop_the_run'}, {'run_wait_s': 0}, {'load_num_workers': 2}, {'formal_stage_cap_bytes': 1}):
            payload = self.payload()
            payload['decisions'].update(bad)
            self.assertTrue(job_namespace(payload, self.ddir)['decision_problems'](), bad)
        self.assertEqual(job_namespace(self.payload(), self.ddir)['decision_problems'](), [])
        self.assertEqual(ns['OTHERS_POLICIES'], ('continue_disclose', 'mark_disturbed'))

    def parent_spec(self, report, values, config_path):
        rows = lc.load_lines(report['lineage'])
        done = [r for r in rows if r['kind'] == 'checkpoint_complete'][-1]
        out = values['output_dir']
        record = os.path.join(report['run_dir'], 'run_record.json')
        resume = self.fx.resume_values([(values['run_identity'], out)])
        return {'root_id': values['run_identity'], 'output_dir': out, 'lineage_sha256': lc.sha256_file(report['lineage']), 'config': ff.binding(config_path), 'run_record': ff.binding(record),
                'checkpoint': {'path': done['checkpoint_path'], 'sha256': done['checkpoint_sha256'], 'epoch': done['epoch'], 'run_id': done['run_id']}, 'config_fields': resume}

    def test_parent_check_f8_2(self):
        (code, report), values = self.run_with_stop('parent')
        self.assertEqual(code, train_entry.EXIT_CONTROLLED_STOP, report)
        config_path = os.path.join(self.fx.base, 'parent.json')
        spec = self.parent_spec(report, values, config_path)
        payload = self.payload(spec)
        entry_sha = values['entry_code_sha256']
        ns = job_namespace(payload, self.ddir)
        self.assertEqual(ns['parent_problems'](entry_sha), [])
        self.assertTrue([p for p in ns['parent_problems']({'train_entry.py': '0' * 64}) if 'cross-entry resume' in p], 'another entry stops')
        for key in ('config', 'run_record', 'checkpoint', 'config_fields', 'lineage_sha256'):
            broken = copy.deepcopy(spec)
            broken.pop(key)
            self.assertTrue(job_namespace(self.payload(broken), self.ddir)['parent_problems'](entry_sha), key)
        for key, value in (('lineage_sha256', '0' * 64), ('config', {'path': config_path, 'sha256': '1' * 64}), ('checkpoint', dict(spec['checkpoint'], epoch=spec['checkpoint']['epoch'] + 1)),
                           ('root_id', 'another'), ('config_fields', dict(spec['config_fields'], parent_roots=[]))):
            broken = dict(spec, **{key: value})
            self.assertTrue(job_namespace(self.payload(broken), self.ddir)['parent_problems'](entry_sha), key)
        other = os.path.join(self.fx.base, 'other_config.json')
        shutil.copy(self.formal_config('decoy')[0], other)
        self.assertTrue([p for p in job_namespace(self.payload(dict(spec, config=ff.binding(other))), self.ddir)['parent_problems'](entry_sha) if 'another config' in p], 'any JSON is not the parent config')
        self.assertEqual(job_namespace(self.payload(None), self.ddir)['parent_problems'](entry_sha), ['a resume names no registered parent'])

    def test_affected_epochs(self):
        ns = job_namespace(self.payload(), self.ddir)
        windows = {1: {'first_batch_start_s': 10.0, 'last_batch_end_s': 20.0}, 2: {'first_batch_start_s': 21.0, 'last_batch_end_s': 30.0}}
        placed = ns['affected_epochs']([{'pid': '7', 'perf_s': 15.0}, {'pid': '8', 'perf_s': 20.5}, {'pid': '7', 'perf_s': 29.0}], windows)
        self.assertEqual(placed, {'1': ['7'], '2': ['7'], 'between_or_outside_epochs': ['8']})


class Runners(unittest.TestCase):
    def test_start_runner_refuses_without_written_decisions(self):
        problems, step2, stdin, sha, payload = C.prepare(R.GATE, C.T5)
        self.assertIsNone(sha)
        self.assertTrue([p for p in problems if 'has not written' in p])
        self.assertEqual(R.EXPECTED_STDIN_SHA, 'PENDING')
        self.assertEqual(R.DECISIONS, {'others_on_card_policy': 'continue_disclose', 'run_wait_s': R.PENDING, 'load_num_workers': R.PENDING, 'gpu_allocator_limit_mib': None, 'formal_stage_cap_bytes': 17179869184, 'memory_constraint_f8_3': '无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理'})  # RULINGS_2026-11-03_1758; workers and the run wait after B
        self.assertEqual((R.RESERVATION, R.SUB_RESERVES['budget_log_reserve_bytes']), (4 << 30, 1280 << 20))

    def test_start_payload_with_synthetic_decisions(self):
        src = C.T5 / R.SRC_REL
        saved = (dict(R.DECISIONS), dict(R.REV10_SHA))
        try:
            R.DECISIONS.update(DECIDED)
            R.REV10_SHA.clear()
            R.REV10_SHA.update({n: C.sha((src / n).read_bytes()) for n in R.import_closure(src)})
            problems, step2, stdin, sha, payload = C.prepare(R.GATE, C.T5)
        finally:
            R.DECISIONS.clear()
            R.DECISIONS.update(saved[0])
            R.REV10_SHA.clear()
            R.REV10_SHA.update(saved[1])
        self.assertEqual(problems, [])
        self.assertTrue(sha)
        import base64
        job = json.loads(base64.b64decode(payload['static']['job_payload.json']['b64']))
        app = json.loads(base64.b64decode(payload['static']['formal_application.json']['b64']))
        common = job['common']
        self.assertEqual(common['run_phase'], 'formal')
        self.assertEqual(common['preregistered_recovery_reasons'], ec.F7_RECOVERY_REASONS)
        self.assertNotIn('test_application', common)
        self.assertNotIn('segment', common)
        self.assertEqual(job['runs'][0]['mode'], 'train')
        self.assertTrue(job['runs'][0]['control_path'].startswith(R.PATHS['deploy_dir'] + '/control/'))
        self.assertFalse(job['runs'][0]['control_path'].startswith(R.PATHS['write_domain']))
        self.assertEqual(app['runs'][0]['controlled_stop'], {'control_path': job['runs'][0]['control_path']})
        self.assertEqual(app['formal_stage_cap_bytes'], DECIDED['formal_stage_cap_bytes'])
        self.assertEqual(job['decisions'], DECIDED)
        self.assertEqual(sorted(payload['deploy']['files']), sorted(R.import_closure(src) + ['job_formal.py']))
        self.assertIn('entry_stop.py', payload['deploy']['files'])
        for name in ('remote_formal_start.py', 'job_formal.py'):
            text = (HERE / name).read_bytes().decode('utf-8')
            self.assertNotIn('stop_request', text, 'no tool writes or names a request file')
            self.assertTrue(text.isascii())

    def test_status_runner_prepares_read_only(self):
        problems, step2, stdin, sha, payload = C.prepare(RS.GATE, C.T5)
        self.assertEqual(problems, [])
        self.assertIn('run_end_record.json', payload['record_names'])
        self.assertEqual(payload['run_ids'], [R.RUN_ID])
        self.assertEqual(step2['token_scan']['counts'].get('os.open('), 0)


if __name__ == '__main__':
    unittest.main()
