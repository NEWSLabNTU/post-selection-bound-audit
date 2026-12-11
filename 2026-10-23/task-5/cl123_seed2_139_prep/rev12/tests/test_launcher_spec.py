"""CL94 sections 4.5-4.10: launcher order, what gets registered after import, short-segment spec, H5 read binding, S-field refusals."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

import fixture_factory as ff
import compare_runs as cr
import entry_config as ec
import entry_env as env
import entry_launcher as launcher
import entry_samples as es
import train_entry
from test_flow_standin import SEGMENT, lines, run

GOOD_ENV = {'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}


def startup(**over):
    base = {'executable': sys.executable, 'orig_argv': None, 'argv': [], 'heavy_modules_at_first_line': [], 'pth_modules_at_first_line': [],
            'flags': {'no_site': 0, 'isolated': 0, 'ignore_environment': 0, 'no_user_site': 0, 'dont_write_bytecode': 1},
            'env': {'CUBLAS_WORKSPACE_CONFIG': {'state': 'set', 'value': ':4096:8'}},
            'launch_record_raw': json.dumps({'schema': env.RECORD_SCHEMA, 'config_sha256': 'c', 'mode': 'segment', 'interpreter_realpath': os.path.realpath(sys.executable),
                                             'interpreter_args': ['-B'], 'required_process_env': {'CUBLAS_WORKSPACE_CONFIG': {'value': ':4096:8', 'action': 'set'}}})}
    base.update(over)
    return base


class StartupCheckTests(unittest.TestCase):
    def check(self, st):
        return env.check_startup(st, 'c', GOOD_ENV, 'segment')

    def refused(self, st, text):
        with self.assertRaises(env.LauncherMismatch) as caught:
            self.check(st)
        self.assertIn(text, ' | '.join(caught.exception.problems))

    def test_good_passes(self):
        self.assertEqual(self.check(startup())['interpreter_args'], ['-B'])

    def test_launcher_absent_refused(self):
        self.refused(startup(launch_record_raw=None), 'launcher did not run')

    def test_variable_changed_after_launcher_refused(self):
        self.refused(startup(env={'CUBLAS_WORKSPACE_CONFIG': {'state': 'set', 'value': ':16:8'}}), 'differs at the first line')
        self.refused(startup(env={'CUBLAS_WORKSPACE_CONFIG': {'state': 'unset'}}), 'differs at the first line')

    def test_config_requires_more_than_launcher_handled_refused(self):
        with self.assertRaises(env.LauncherMismatch):
            env.check_startup(startup(), 'c', dict(GOOD_ENV, PYTHONHASHSEED='0'), 'segment')

    def test_no_site_flag_refused(self):
        flags = dict(startup()['flags'], no_site=1)
        self.refused(startup(flags=flags), 'no_site')

    def test_isolated_flag_refused(self):
        flags = dict(startup()['flags'], isolated=1)
        self.refused(startup(flags=flags), 'isolated')

    def test_missing_b_flag_refused(self):
        flags = dict(startup()['flags'], dont_write_bytecode=0)
        self.refused(startup(flags=flags), 'without -B')

    def test_other_interpreter_refused(self):
        self.refused(startup(executable=os.path.join(os.path.dirname(sys.executable), 'other-python')), 'differs from the launcher record')

    def test_extra_interpreter_argument_refused(self):
        self.refused(startup(orig_argv=['python', '-B', '-S', 'train_entry.py']), 'interpreter arguments')
        self.refused(startup(orig_argv=['python', '-S', 'train_entry.py']), 'interpreter arguments')
        self.check(startup(orig_argv=['python', '-B', 'train_entry.py', '--mode', 'segment']))

    def test_other_config_or_mode_refused(self):
        with self.assertRaises(env.LauncherMismatch):
            env.check_startup(startup(), 'other', GOOD_ENV, 'segment')
        with self.assertRaises(env.LauncherMismatch):
            env.check_startup(startup(), 'c', GOOD_ENV, 'train')

    def test_heavy_modules_at_first_line_recorded_not_hidden(self):
        """Normal site may already have loaded something: that is reported at the first line, not treated as clean."""
        st = env.capture_startup()
        self.assertIn('heavy_modules_at_first_line', st)
        self.assertIn('pth_modules_at_first_line', st)
        self.assertEqual(set(st['env']), set(train_entry.entry_determinism.ENV_WHITELIST), 'named variables only')


class LauncherBuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def argv(self, **over):
        path, sha = self.fx.write_config(overrides=over)
        return ['--mode', 'test', '--test-submode', 'train', '--config', path, '--config-sha256', sha]

    def build(self, argv, environ=None):
        return launcher.build(argv, {} if environ is None else environ, ff.ROOT)

    def test_child_is_normal_site_with_b_only(self):
        child, _env, record = self.build(self.argv())
        self.assertEqual(child[:3], [sys.executable, '-B', os.path.join(ff.ROOT, 'train_entry.py')])
        for bad in ('-S', '-I', '-E', '-s'):
            self.assertNotIn(bad, child)
        self.assertEqual(record['site_pth']['policy'], 'normal_site')

    def test_launcher_interpreter_refusals(self):
        with self.assertRaises(launcher.LaunchRefused):
            self.build(self.argv(interpreter_path='relative/python'))
        with self.assertRaises(launcher.LaunchRefused):
            self.build(self.argv(interpreter_path=os.path.join(self.fx.base, 'no-such-python')))

    def test_launcher_sets_named_variable_and_leaves_the_rest(self):
        _child, child_env, record = self.build(self.argv(required_process_env=GOOD_ENV), {'KEEP_ME': 'yes'})
        self.assertEqual(child_env['CUBLAS_WORKSPACE_CONFIG'], ':4096:8')
        self.assertEqual(child_env['KEEP_ME'], 'yes')
        self.assertEqual(record['required_process_env']['CUBLAS_WORKSPACE_CONFIG'], {'value': ':4096:8', 'action': 'set'})
        self.assertNotIn('KEEP_ME', record['required_process_env'])
        self.assertNotIn('KEEP_ME', json.dumps(record), 'the record holds named variables only')

    def test_launcher_refuses_conflicting_variable(self):
        with self.assertRaises(launcher.LaunchRefused):
            self.build(self.argv(required_process_env=GOOD_ENV), {'CUBLAS_WORKSPACE_CONFIG': ':16:8'})
        _child, _env, record = self.build(self.argv(required_process_env=GOOD_ENV), dict(CUBLAS_WORKSPACE_CONFIG=':4096:8'))
        self.assertEqual(record['required_process_env']['CUBLAS_WORKSPACE_CONFIG']['action'], 'verified')

    def test_launcher_pth_refusals(self):
        argv = self.argv()
        with open(os.path.join(self.fx.purelib, ec.ACCEPTED_PTH[0]), 'a', encoding='utf-8') as handle:
            handle.write('# changed\n')
        with self.assertRaises(launcher.LaunchRefused):
            self.build(argv)

    def test_launcher_fifth_pth_refused(self):
        argv = self.argv()
        with open(os.path.join(self.fx.purelib, 'extra.pth'), 'w', encoding='utf-8') as handle:
            handle.write('# extra\n')
        with self.assertRaises(launcher.LaunchRefused) as caught:
            self.build(argv)
        self.assertIn('accepted four', str(caught.exception))

    def test_launcher_code_refused(self):
        with self.assertRaises(launcher.LaunchRefused):
            self.build(self.argv(entry_code_sha256={'train_entry.py': '0' * 64}))

    def test_launcher_config_sha_refused(self):
        argv = self.argv()
        argv[-1] = '0' * 64
        with self.assertRaises(launcher.LaunchRefused):
            self.build(argv)

    def test_launcher_pending_refused(self):
        path, sha = self.fx.write_formal_config(keep_pending=('interpreter_path',))
        with self.assertRaises(launcher.LaunchRefused) as caught:
            self.build(['--mode', 'segment', '--config', path, '--config-sha256', sha])
        self.assertIn('still pending', str(caught.exception))

    def test_launcher_writes_no_file(self):
        before = sorted(os.listdir(self.fx.base))
        argv = self.argv()
        created = set(os.listdir(self.fx.base)) - set(before)
        self.build(argv)
        self.assertEqual(set(os.listdir(self.fx.base)) - set(before), created)

    def test_end_to_end_through_launcher_in_a_real_process(self):
        """Launcher -> interpreter -> entry first line -> comparison -> stand-in run, as separate processes, -I -S for the launcher."""
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, required_process_env=GOOD_ENV))
        clean = {k: v for k, v in os.environ.items() if k != 'CUBLAS_WORKSPACE_CONFIG'}
        clean['CUDA_VISIBLE_DEVICES'] = ''
        done = subprocess.run([sys.executable, '-B', '-I', '-S', os.path.join(ff.ROOT, 'entry_launcher.py'), '--mode', 'test', '--test-submode', 'segment',
                               '--config', path, '--config-sha256', sha], capture_output=True, text=True, env=clean, timeout=300)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        out = json.loads([x for x in done.stdout.splitlines() if x.startswith('{')][-1])
        with open(os.path.join(out['run_dir'], 'run_record.json'), encoding='utf-8') as handle:
            record = json.load(handle)
        self.assertEqual(record['launch_record']['schema'], env.RECORD_SCHEMA)
        self.assertEqual(record['startup']['env']['CUBLAS_WORKSPACE_CONFIG']['value'], ':4096:8')
        self.assertEqual(record['startup']['heavy_modules_at_first_line'], [], 'this local interpreter has no such .pth')
        self.assertIn('torch', record['import_report']['modules'])
        self.assertEqual(record['import_report']['pth_modules'].keys(), {m: 0 for m in env.PTH_MODULES}.keys())

    def test_entry_alone_refuses_where_launcher_required(self):
        """Non-test mode without the launcher: refused before any heavy import or byte."""
        path, sha = self.fx.write_formal_config(overrides=dict(SEGMENT, run_phase='server_test'), keep_pending=ec.STAGE_F_ONLY)
        probe = 'import sys,runpy\nsys.argv=["train_entry.py","--mode","segment","--config",%r,"--config-sha256",%r]\ntry:\n    runpy.run_path(%r,run_name="__main__")\nexcept SystemExit as e:\n    print("HEAVY",[m for m in ("torch","numpy","pytorch_lightning") if m in sys.modules]);sys.exit(e.code)\n' % (path, sha, os.path.join(ff.ROOT, 'train_entry.py'))
        clean = {k: v for k, v in os.environ.items() if k != 'CL94_LAUNCH_RECORD'}
        clean['PYTHONPATH'] = ff.ROOT
        done = subprocess.run([sys.executable, '-B', '-c', probe], capture_output=True, text=True, timeout=120, env=clean)
        self.assertEqual(done.returncode, train_entry.EXIT_LAUNCH, done.stdout + done.stderr)
        self.assertIn('launcher did not run', done.stdout)
        self.assertIn("HEAVY []", done.stdout)
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 'out_formal')))


CLEARED_ENV = '''

_real_import_report = import_report


def import_report(*args, **kwargs):  # test double, temp copy only: stand-ins can never pass the real check
    report = _real_import_report(*args, **kwargs)
    report['conflicts'], report['missing'], report['issues'] = [], [], []
    return report
'''
FIXTURE_WORKER = '''

def read_worker_identity(proc_root='/proc'):  # test double, temp copy only: this runs on Windows, with no /proc
    return {'worker_pid': os.getpid(), 'worker_start_ticks': 1234, 'worker_boot_id': '11111111-2222-3333-4444-555555555555', 'worker_pid_namespace': 'pid:[4026531836]'}
'''


def eb_tree(path):
    return train_entry.entry_budget.tree_allocated_bytes(path)


class ServerPhaseFlowTests(unittest.TestCase):
    """A local walk of T4 and T5's shape: launcher, separate processes, the bound ledger's semantics on loopback, stand-ins for the
    rest.  Everything is synthetic and stays in a temporary directory.  It shows the pieces fit; it runs no real Lightning or GPU."""

    def setUp(self):
        import sqlite3
        import threading
        import test_ledger_contract as lt
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.project = os.path.realpath(self.tmp.name)
        self.fx = ff.Fixture(os.path.join(self.project, 'fx'))
        self.lt = lt
        self.sched = lt.scheduler(self.project)
        self.sched.db.close()
        self.sched.db = sqlite3.connect(self.sched.config.ledger_path, isolation_level=None, check_same_thread=False)
        self.sched.db.row_factory = sqlite3.Row
        self.server = lt.LEDGER._TCPServer(('127.0.0.1', 0), lt.LEDGER._RPCHandler)
        self.server.scheduler = self.sched
        threading.Thread(target=self.server.serve_forever, kwargs={'poll_interval': 0.05}, daemon=True).start()
        self.endpoint = {'kind': 'tcp', 'host': '127.0.0.1', 'port': self.server.server_address[1]}
        self.row_values = {'devices': 1, 'budget_reservation_bytes': 1 << 30, 'budget_save_hard_limit_bytes': 50_000_000,
                           'budget_log_reserve_bytes': 5_000_000, 'budget_recovery_copy_reserve_bytes': 1000,
                           'budget_failure_retention_reserve_bytes': 5_000_000, 'budget_verification_reserve_bytes': 5_000_000}
        rows = [dict(self.row_values, run_identity=n, output_dir=os.path.join(self.fx.base, n)) for n in ('whole', 'part', 'rest')]
        self.application = self.fx.application(rows, name='server_application.json')
        self.cleared = os.path.join(self.project, 'cleared_src')
        shutil.copytree(ff.ROOT, self.cleared, ignore=shutil.ignore_patterns('__pycache__'))
        with open(os.path.join(self.cleared, 'entry_env.py'), 'a', encoding='utf-8', newline='\n') as handle:
            handle.write(CLEARED_ENV)
        with open(os.path.join(self.cleared, 'entry_ledger.py'), 'a', encoding='utf-8', newline='\n') as handle:
            handle.write(FIXTURE_WORKER)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.sched.close()
        self.tmp.cleanup()

    def config(self, name, epochs, resume=None, **over):
        values = dict(SEGMENT, run_phase='server_test', run_identity=name, test_application=self.application, ledger_endpoint=self.endpoint, **self.row_values)
        segment = dict(self.fx.synthetic_values()['segment'], max_epochs=epochs, compare_checkpoint_epochs=[epochs])
        values['segment'] = segment
        values.update(resume or {})
        values.update(over)
        return self.fx.write_formal_config(name=name + '.json', overrides=values, output_name=name, keep_pending=ec.STAGE_F_ONLY)

    def launch(self, mode, path, sha, *extra, source=None):
        """The stand-ins can never satisfy the environment check, so by default this runs a temp copy that clears it; `source` picks the real code."""
        clean = {k: v for k, v in os.environ.items() if k != 'CL94_LAUNCH_RECORD'}
        clean['CUDA_VISIBLE_DEVICES'] = ''
        done = subprocess.run([sys.executable, '-B', '-I', '-S', os.path.join(source or self.cleared, 'entry_launcher.py'), '--mode', mode, '--config', path, '--config-sha256', sha] + list(extra),
                              capture_output=True, text=True, env=clean, timeout=300)
        lines_out = [x for x in done.stdout.splitlines() if x.startswith('{')]
        return done.returncode, (json.loads(lines_out[-1]) if lines_out else done.stdout + done.stderr)

    def test_full_flow_on_real_ledger_semantics(self):
        """Uninterrupted run, stopped run, then new identity + new root + new reservation resuming to the same epoch."""
        code, whole = self.launch('segment', *self.config('whole', 4))
        self.assertEqual(code, 0, whole)
        code, part = self.launch('segment', *self.config('part', 2))
        self.assertEqual(code, 0, part)
        origin = train_entry.lineage_check.checkpoints(train_entry.lineage_check.load_lines(part['lineage']))[-1]
        resume = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        code, rest = self.launch('resume', *self.config('rest', 4, resume=resume), '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'],
                                 '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        self.assertEqual(code, 0, rest)
        status = self.sched.status()
        self.assertEqual({r['task_id']: r['state'] for r in status['reservations']},
                         {'autobot_training:whole': 'COMMITTED', 'autobot_training:part': 'COMMITTED', 'autobot_training:rest': 'COMMITTED'})
        roots = [os.path.join(self.fx.base, n) for n in ('whole', 'part', 'rest')]
        self.assertEqual(status['stages']['autobot_training']['committed_bytes'], sum(train_entry.entry_budget.tree_allocated_bytes(r) for r in roots))
        self.assertEqual(status['stages']['autobot_training']['reserved_bytes'], 0)
        a = lines(whole['run_dir'], 'step_log_rank0.jsonl')
        b = lines(rest['run_dir'], 'step_log_rank0.jsonl')
        self.assertEqual([r for r in a if r['epoch'] > 2], b, 'stand-in: the resumed steps match bit for bit')
        self.assertEqual(cr.compare_lr_scheduler_by_step(a, b, from_epoch=3), [])
        with open(os.path.join(whole['run_dir'], 'run_record.json'), encoding='utf-8') as handle:
            record = json.load(handle)
        self.assertEqual(record['reservation']['stage'], 'autobot_training')
        self.assertEqual(record['launch_record']['mode'], 'segment')

    def test_config_change_on_resume_refused_and_held(self):
        """T5's config-change case, kept local by note e297b6a3...: the real refusal code of entry_checkpoint on a real checkpoint binding and the real ledger's semantics, with stand-ins only for third-party packages.  A changed float32_matmul_precision is in the binding.  Refused after the reservation exists, so it is HELD, and the parent is not touched."""
        code, part = self.launch('segment', *self.config('part', 2))
        self.assertEqual(code, 0, part)
        origin = train_entry.lineage_check.checkpoints(train_entry.lineage_check.load_lines(part['lineage']))[-1]
        before = train_entry.lineage_check.sha256_file(part['lineage'])
        resume = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        code, out = self.launch('resume', *self.config('rest', 4, resume=resume, float32_matmul_precision='high'), '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'],
                                '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('binding', json.dumps(out))
        states = {r['task_id']: r['state'] for r in self.sched.status()['reservations']}
        self.assertEqual(states['autobot_training:rest'], 'HELD')
        self.assertEqual(train_entry.lineage_check.sha256_file(part['lineage']), before)

    def test_second_use_of_identity_refused(self):
        code, whole = self.launch('segment', *self.config('whole', 1))
        self.assertEqual(code, 0, whole)
        os.rename(os.path.join(self.fx.base, 'whole'), os.path.join(self.fx.base, 'whole_moved'))
        code, again = self.launch('segment', *self.config('whole', 1))
        self.assertEqual(code, train_entry.EXIT_BUDGET, again)
        self.assertIn('already has a reservation', again['stopped'])

    def test_config_differing_from_application_row_refused(self):
        code, out = self.launch('segment', *self.config('whole', 1, budget_save_hard_limit_bytes=40_000_000))
        self.assertEqual(code, train_entry.EXIT_BUDGET, out)
        self.assertIn('budget_save_hard_limit_bytes', out['stopped'])
        self.assertEqual(self.sched.status()['reservations'], [])

    def test_gpu_id_must_be_the_application_one(self):
        code, out = self.launch('segment', *self.config('whole', 1, accelerator='gpu', devices=[ff.SYNTHETIC_TEST_GPU_ID + 1]))
        self.assertEqual(code, train_entry.EXIT_BUDGET, out)
        self.assertIn('devices', out['stopped'])

    def test_failed_run_is_held_and_billing_stays(self):
        code, out = self.launch('segment', *self.config('part', 1, budget_save_hard_limit_bytes=200, test_application=self.fx.application(
            [dict(self.row_values, run_identity='part', output_dir=os.path.join(self.fx.base, 'part'), budget_save_hard_limit_bytes=200)], name='a2.json')))
        self.assertEqual(code, train_entry.EXIT_BUDGET, out)
        self.assertEqual(out['settlement']['state'], 'HELD')
        row = self.sched.status()['reservations'][0]
        self.assertEqual(row['state'], 'HELD')
        with open(os.path.join(self.fx.base, 'part', 'reservation.json'), encoding='utf-8') as handle:
            self.assertEqual(json.load(handle)['token'], row['token'], 'the closing step outside the process can find the token')
        closed = self.sched.close_held(token=row['token'], expected_task_id=row['task_id'], expected_output_root=row['output_root'], worker_pid=999999, worker_start_ticks=1)
        self.assertEqual(closed['state'], 'CLOSED_RESIDUAL')
        self.assertEqual(self.sched.status()['stages']['autobot_training']['committed_bytes'], closed['committed_residual_bytes'])

    def test_parent_still_active_refuses_resume(self):
        code, part = self.launch('segment', *self.config('part', 1))
        self.assertEqual(code, 0, part)
        token = self.sched.status()['reservations'][0]['token']
        self.sched.db.execute("UPDATE reservations SET state='ACTIVE' WHERE token=?", (token,))
        origin = train_entry.lineage_check.checkpoints(train_entry.lineage_check.load_lines(part['lineage']))[-1]
        resume = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        code, out = self.launch('resume', *self.config('rest', 2, resume=resume), '--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'],
                                '--resume-run-id', origin['run_id'], '--resume-root-id', 'part')
        self.assertEqual(code, train_entry.EXIT_BUDGET, out)
        self.assertIn('not one settled reservation', out['stopped'])
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 'rest')))

    def test_t1_stop_after_imports_writes_and_reserves_nothing(self):
        """In a real process.  This fixture's stand-ins sit outside its purelib and have no metadata, so rev1's machine stop fires here."""
        code, out = self.launch('segment', *self.config('whole', 1), '--stop-after', 'imports', source=ff.ROOT)
        self.assertEqual(code, train_entry.EXIT_ENV_STOP, out)
        self.assertEqual(out['status'], 'not_continuable')
        kinds = {row['kind'] for row in out['stop_reasons']['unmatched']}
        self.assertTrue({'outside_purelib', 'version_attribute_missing', 'metadata_missing'} <= kinds, kinds)
        self.assertIn('torch', out['import_report']['modules'])
        self.assertEqual(out['launch_record']['interpreter_args'], ['-B'])
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 'whole')))
        self.assertEqual(self.sched.status()['reservations'], [])

    def assert_env_stopped(self, code, out, name):
        self.assertEqual(code, train_entry.EXIT_ENV_STOP, out)
        self.assertIs(out['not_continuable'], True)
        self.assertTrue(out['stop_reasons'])
        self.assertIn('torch', out['import_report']['modules'], 'diagnosis kept')
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, name)), 'no output root')
        self.assertEqual(self.sched.status()['reservations'], [], 'no reservation')

    def test_env_stop_in_every_real_runtime_flow(self):
        """Unpatched code.  Fixed segment, its stop points and resume all stop by themselves, with no T1 having run."""
        for extra in ((), ('--stop-after', 'trainer'), ('--stop-after', 'data')):
            code, out = self.launch('segment', *self.config('whole', 1), *extra, source=ff.ROOT)
            self.assert_env_stopped(code, out, 'whole')
        parent = os.path.join(self.fx.base, 'parent')
        os.makedirs(parent)
        with open(os.path.join(parent, 'RUN_LINEAGE.jsonl'), 'w', encoding='utf-8') as handle:
            handle.write('')
        resume = self.fx.resume_values([('parent', parent)])
        code, out = self.launch('resume', *self.config('rest', 2, resume=resume), '--resume-checkpoint', 'x', '--resume-sha256', '0' * 64,
                                '--resume-run-id', 'r', '--resume-root-id', 'parent', source=ff.ROOT)
        self.assert_env_stopped(code, out, 'rest')

    def test_train_flow_stops_too_when_a_real_phase_reaches_it(self):
        """The test phase refuses train outright and formal is refused, so this asks run_inner directly: mode train stops at the same check."""
        args = types.SimpleNamespace(stop_after=None, mode='train')
        values = dict(self.fx.synthetic_values(), segment=None, approved_environment_exceptions=[])
        startup = dict(train_entry.STARTUP, heavy_modules_at_first_line=[])
        report = dict(T1MachineStopTests.CLEAN, issues=[ISSUE])
        runtime = types.SimpleNamespace(torch=None, route_record={})
        with mock.patch.object(train_entry, 'load_runtime', return_value=runtime), mock.patch.object(train_entry, 'check_bound_sources', return_value={}), \
                mock.patch.object(env, 'import_report', return_value=report), mock.patch.object(train_entry, 'check_fresh_root', side_effect=AssertionError('went on')):
            out = train_entry.run_inner(args, values, 'c', 'train', None, startup, {})
        self.assertIs(out['not_continuable'], True)

    def test_binding_record_failure_leaves_reservation_open(self):
        """The reservation exists, the file cannot be saved: stop, keep it ACTIVE, and nothing holds or closes it on its own."""
        self.make_save_fail()
        code, out = self.launch('segment', *self.config('whole', 1))
        self.assertEqual(code, train_entry.EXIT_BINDING, out)
        self.assertIn('binding record not saved', out['stopped'])
        self.assertIn('left open', out['settlement'])
        row = self.sched.status()['reservations'][0]
        self.assertEqual(row['state'], 'ACTIVE')
        self.assertEqual(out['binding']['token'], row['token'], 'the only copy of the binding goes to the operator')

    def make_save_fail(self):
        with open(os.path.join(self.cleared, 'entry_budget.py'), 'a', encoding='utf-8', newline='\n') as handle:
            handle.write("\n\ndef _refuse(self, path, data, budget='log'):\n    raise OSError('injected: disk refused the record')\n\n\nControlledFiles.write_new = _refuse\n")

    def test_binding_record_holds_worker_identity_token_and_run(self):
        code, out = self.launch('segment', *self.config('whole', 1), '--stop-after', 'trainer')
        self.assertEqual(code, 0, out)
        with open(os.path.join(self.fx.base, 'whole', 'reservation.json'), encoding='utf-8') as handle:
            record = json.load(handle)
        row = self.sched.status()['reservations'][0]
        self.assertEqual(record['token'], row['token'])
        self.assertEqual((record['run_identity'], record['run_id']), ('whole', out['run_id']))
        for key in ('worker_pid', 'worker_start_ticks', 'worker_boot_id', 'worker_pid_namespace'):
            self.assertTrue(record[key], key)
        with open(os.path.join(out['run_dir'], 'run_record.json'), encoding='utf-8') as handle:
            self.assertEqual(json.load(handle)['reservation']['worker_boot_id'], record['worker_boot_id'])
        self.assertLessEqual(eb_tree(os.path.join(self.fx.base, 'whole')), row['reserved_bytes'], 'inside the reservation and billed with the root')
        self.assertGreaterEqual(row['actual_written_bytes'], os.path.getsize(os.path.join(self.fx.base, 'whole', 'reservation.json')))

    def test_t2_runs_the_optimizer_check_through_the_adapter(self):
        code, out = self.launch('segment', *self.config('whole', 1), '--stop-after', 'trainer')
        self.assertEqual(code, 0, out)
        checks = [r for r in lines(out['run_dir'], 'run_events.jsonl') if r['kind'] == 'optimizer_construction_check']
        self.assertEqual(len(checks), 1)
        self.assertEqual((checks[0]['problems'], checks[0]['scheduler_type'], checks[0]['last_epoch']), ([], 'torch.optim.lr_scheduler.MultiStepLR', 0))
        with open(os.path.join(out['run_dir'], 'run_record.json'), encoding='utf-8') as handle:
            route = json.load(handle)['import_report']['autobot_route']
        self.assertEqual(route['lr_adapter']['mode'], 'drop_verbose_keyword_v1')
        self.assertEqual(route['lr_adapter']['name'], 'unitraj.models.autobot.autobot.MultiStepLR')

    def test_t2_without_the_adapter_stops_before_any_reservation(self):
        code, out = self.launch('segment', *self.config('whole', 1, multistep_lr_adapter='none'), '--stop-after', 'trainer')
        self.assertEqual(code, train_entry.EXIT_CONFIG, out)
        self.assertIn('TypeError', out['refused'])
        self.assertIn('verbose', out['refused'])
        self.assertEqual(self.sched.status()['reservations'], [])
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 'whole')))

    def test_every_later_step_shares_the_adapter_and_skips_the_check(self):
        code, out = self.launch('segment', *self.config('whole', 1))
        self.assertEqual(code, 0, out)
        self.assertEqual([r for r in lines(out['run_dir'], 'run_events.jsonl') if r['kind'] == 'optimizer_construction_check'], [])
        with open(os.path.join(out['run_dir'], 'run_record.json'), encoding='utf-8') as handle:
            self.assertEqual(json.load(handle)['import_report']['autobot_route']['lr_adapter']['mode'], 'drop_verbose_keyword_v1')

    def test_t2_stop_after_trainer_reads_no_data_and_never_fits(self):
        code, out = self.launch('segment', *self.config('whole', 1), '--stop-after', 'trainer')
        self.assertEqual(code, 0, out)
        self.assertEqual(out['status'], 'stopped_after_trainer')
        events = lines(out['run_dir'], 'run_events.jsonl')
        self.assertEqual([r['samples'] for r in events if r['kind'] == 'dataset_built'], [0])
        resolved = [r for r in events if r['kind'] == 'trainer_resolved'][0]
        self.assertEqual((resolved['precision'], resolved['problems']), ('32-true', []))
        self.assertFalse(os.path.exists(os.path.join(out['run_dir'], 'step_log_rank0.jsonl')), 'no step ran')
        self.assertFalse(os.path.exists(os.path.join(out['run_dir'], 'initial_model_state.pt')))
        self.assertEqual(self.sched.status()['reservations'][0]['state'], 'COMMITTED')

    def test_t3_stop_after_data_checks_reads_and_never_fits(self):
        code, out = self.launch('segment', *self.config('whole', 1), '--stop-after', 'data')
        self.assertEqual(code, 0, out)
        self.assertEqual(out['status'], 'stopped_after_data')
        self.assertTrue(os.path.getsize(os.path.join(out['run_dir'], 'sample_manifest.jsonl')) > 0)
        self.assertFalse(os.path.exists(os.path.join(out['run_dir'], 'step_log_rank0.jsonl')), 'no step ran')
        self.assertEqual(self.sched.status()['reservations'][0]['state'], 'COMMITTED')

    def entries_from(self, rows):
        """What a person would write after reading a real report.  Test code only: the product has no way to approve itself."""
        out = []
        for row in rows:
            fields = env.MATCH_FIELDS + (env.VERSION_MATCH_FIELDS if row['kind'] in env.VERSION_KINDS else ())
            out.append({f: row[f] for f in fields})
        return out

    def test_real_process_stops_then_passes_only_on_exact_entries(self):
        """Unpatched code in a real process, the stand-ins supplying real differences: empty table 9, full table 0, one entry short 9."""
        code, first = self.launch('segment', *self.config('whole', 1), '--stop-after', 'imports', source=ff.ROOT)
        self.assertEqual(code, train_entry.EXIT_ENV_STOP, first)
        rows = first['environment']['unmatched']
        self.assertTrue(rows)
        rows = [r for r in rows if not env.evidence_gaps(r)]
        self.assertEqual(rows, first['environment']['unmatched'], 'every stand-in module has a readable file')
        table = self.entries_from(rows)
        code, out = self.launch('segment', *self.config('whole', 1, approved_environment_exceptions=table), '--stop-after', 'imports', source=ff.ROOT)
        self.assertEqual(code, 0, out)
        self.assertEqual(out['environment']['unmatched'], [])
        self.assertEqual(len(out['environment']['raw_issues']), len(rows), 'raw observations stay')
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 'whole')))
        code, out = self.launch('segment', *self.config('whole', 1, approved_environment_exceptions=table[1:]), '--stop-after', 'imports', source=ff.ROOT)
        self.assertEqual(code, train_entry.EXIT_ENV_STOP, out)
        self.assertEqual(len(out['environment']['unmatched']), 1)
        self.assertEqual(self.sched.status()['reservations'], [])

    def test_stop_after_only_in_segment_flow(self):
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, '--stop-after', 'imports')
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('--stop-after', payload['refused'])

    def test_constants_agree_across_independent_files(self):
        self.assertEqual(launcher.ACCEPTED_PTH, ec.ACCEPTED_PTH)
        self.assertEqual(self.lt.el.STAGE_NAME, ec.STAGE_NAME)
        self.assertEqual(self.lt.el.STAGE_TEST_CAP_BYTES, ec.STAGE_TEST_CAP_BYTES)
        self.assertEqual(launcher.RECORD_SCHEMA, env.RECORD_SCHEMA)
        self.assertEqual(launcher.RECORD_VARIABLE, env.RECORD_VARIABLE)


ISSUE = {'kind': 'outside_purelib', 'module': 'metadrive', 'raw_path': '/syn/x/__init__.py', 'real_path': '/syn/x/__init__.py', 'sha256': 'a' * 64,
         'version_attribute': None, 'metadata_version': '1'}
ENTRY = {'kind': 'outside_purelib', 'module': 'metadrive', 'real_path': '/syn/x/__init__.py', 'sha256': 'a' * 64}


class T1MachineStopTests(unittest.TestCase):
    """Rev1 item 2.  A group runner goes by the exit code, so the stop must be in the exit code, with the report still whole."""

    CLEAN = {'conflicts': [], 'missing': [], 'issues': [], 'sha_problems': [], 'modules': {'torch': {'state': 'loaded'}}}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(self.tmp.cleanup)
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def t1(self, issues=(), **over):
        startup = dict(train_entry.STARTUP, heavy_modules_at_first_line=[], launch_record_raw=None)
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, **over))
        with mock.patch.object(env, 'import_report', return_value=dict(self.CLEAN, issues=list(issues))), mock.patch.object(train_entry, 'STARTUP', startup):
            code, payload = run(path, sha, '--stop-after', 'imports', sub='segment')
        self.assertEqual(payload['exit_code'], code)
        for key in ('import_report', 'launch_record', 'startup', 'source_sha256', 'stop_reasons', 'not_continuable', 'environment'):
            self.assertIn(key, payload, 'the report stays whole either way')
        self.assertEqual(payload['import_report']['modules'], self.CLEAN['modules'])
        self.assertFalse(os.path.exists(self.fx.synthetic_values()['output_dir']), 'no root, no reservation')
        return code, payload

    def stopped(self, kind, payload, code):
        self.assertEqual(code, train_entry.EXIT_ENV_STOP)
        self.assertEqual(payload['status'], 'not_continuable')
        self.assertIs(payload['not_continuable'], True)
        self.assertEqual([r['kind'] for r in payload['stop_reasons']['unmatched']], [kind])

    def test_each_kind_stops_with_nonzero_exit(self):
        for kind in env.ISSUE_KINDS:
            code, payload = self.t1([dict(ISSUE, kind=kind)])
            self.stopped(kind, payload, code)

    def test_all_empty_exit_zero(self):
        code, payload = self.t1()
        self.assertEqual(code, 0, payload)
        self.assertEqual(payload['status'], 'stopped_after_imports')
        self.assertIs(payload['not_continuable'], False)
        self.assertEqual(payload['stop_reasons'], {})

    def test_all_issues_reported_together(self):
        code, payload = self.t1([dict(ISSUE, kind=k) for k in env.ISSUE_KINDS])
        self.assertEqual(code, train_entry.EXIT_ENV_STOP)
        self.assertEqual(len(payload['environment']['raw_issues']), len(env.ISSUE_KINDS))
        self.assertEqual(len(payload['stop_reasons']['unmatched']), len(env.ISSUE_KINDS))

    def test_exact_entry_passes_and_is_reported_apart(self):
        code, payload = self.t1([ISSUE], approved_environment_exceptions=[ENTRY])
        self.assertEqual(code, 0, payload)
        self.assertEqual(payload['environment']['raw_issues'], [ISSUE], 'the observation is kept, not deleted')
        self.assertEqual(payload['environment']['matched'][0]['approved_entry'], ENTRY)
        self.assertEqual(payload['environment']['unmatched'], [])

    def test_partly_matched_issues_still_stop(self):
        other = dict(ISSUE, module='numpy')
        code, payload = self.t1([ISSUE, other], approved_environment_exceptions=[ENTRY])
        self.assertEqual(code, train_entry.EXIT_ENV_STOP)
        self.assertEqual([r['module'] for r in payload['stop_reasons']['unmatched']], ['numpy'])
        self.assertEqual(len(payload['environment']['matched']), 1)

    def test_unused_entry_listed_and_offsets_nothing(self):
        other = dict(ENTRY, module='numpy')
        code, payload = self.t1([ISSUE], approved_environment_exceptions=[other])
        self.assertEqual(code, train_entry.EXIT_ENV_STOP)
        self.assertEqual(payload['environment']['unused_approved_entries'], [other])
        code, payload = self.t1([], approved_environment_exceptions=[other])
        self.assertEqual(code, 0, 'an entry for something absent is listed, not an error')
        self.assertEqual(payload['environment']['unused_approved_entries'], [other])

    def test_exit_code_does_not_collide(self):
        codes = [train_entry.EXIT_CONFIG, train_entry.EXIT_FORMAL, train_entry.EXIT_RESUME, train_entry.EXIT_DETERMINISM, train_entry.EXIT_BUDGET,
                 train_entry.EXIT_MEMBERSHIP, train_entry.EXIT_LAUNCH, train_entry.EXIT_ENV_STOP, train_entry.EXIT_BINDING]
        self.assertEqual(len(set(codes)), len(codes))
        self.assertNotIn(0, codes)
        self.assertNotIn(1, codes)

    def test_test_mode_on_stand_ins_only_judged_at_its_stop_point(self):
        """Supplement 1 item 3 keeps stand-in tests possible, and claims nothing about a real environment."""
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        self.assertNotIn('not_continuable', payload)


class ImportReportTests(unittest.TestCase):
    def modules(self, base):
        path = os.path.join(base, 'pytorch_lightning.py')
        with open(path, 'w', encoding='utf-8') as handle:
            handle.write('# fake\n')
        return {'pytorch_lightning': types.SimpleNamespace(__file__=path, __version__='9.9.9')}, path

    def test_records_path_version_sha_side_by_side(self):
        with tempfile.TemporaryDirectory() as d:
            modules, path = self.modules(d)
            report = env.import_report(modules, {}, d, None)
            row = report['modules']['pytorch_lightning']
            self.assertEqual(row['file'], path)
            self.assertEqual(row['version_attribute'], '9.9.9')
            self.assertEqual(len(row['sha256']), 64)
            self.assertEqual(report['modules']['torch']['state'], 'not_loaded')

    def test_missing_metadata_reported_not_filled(self):
        """A missing or conflicting value stays reported; no string is picked as the answer."""
        with tempfile.TemporaryDirectory() as d:
            modules, _ = self.modules(d)
            with mock.patch.object(env, '_metadata_version', return_value=None):
                report = env.import_report(modules, {}, d, None)
            self.assertTrue(any('pytorch_lightning' in m for m in report['missing']))
            self.assertIsNone(report['modules']['pytorch_lightning']['metadata_version'])

    def test_conflicting_version_reported(self):
        with tempfile.TemporaryDirectory() as d:
            modules, _ = self.modules(d)
            with mock.patch.object(env, '_metadata_version', return_value='2.6.6'):
                report = env.import_report(modules, {}, d, None)
            self.assertTrue(any('9.9.9' in c and '2.6.6' in c for c in report['conflicts']))
            self.assertEqual(report['modules']['pytorch_lightning']['version_attribute'], '9.9.9')
            self.assertEqual(report['modules']['pytorch_lightning']['metadata_version'], '2.6.6')

    def test_module_outside_purelib_reported(self):
        with tempfile.TemporaryDirectory() as d:
            modules, _ = self.modules(d)
            report = env.import_report(modules, {}, os.path.join(d, 'elsewhere'), None)
            self.assertTrue(any('outside the bound purelib' in c for c in report['conflicts']))

    def test_import_report_sha_problem_stops(self):
        tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(tmp.cleanup)
        fx = ff.Fixture(os.path.join(tmp.name, 'fx'))
        path, sha = fx.write_config(overrides={'bound_import_sha256': {'key_module.py': '0' * 64}})
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('T0 binding', payload['refused'])
        self.assertFalse(os.path.exists(fx.synthetic_values()['output_dir']))

    def test_device_api_not_read_off_gpu(self):
        fake = types.SimpleNamespace(version=types.SimpleNamespace(cuda='12.8'))
        report = env.import_report({}, {}, None, None, fake, False)
        self.assertEqual(report['runtime_api']['torch.version.cuda'], '12.8')
        self.assertIn('not read', report['runtime_api']['device_api'])


class SegmentSpecTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def refused(self, sub='segment', **over):
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, **over))
        code, payload = run(path, sha, sub=sub)
        self.assertEqual(code, train_entry.EXIT_CONFIG, payload)
        self.assertFalse(os.path.exists(self.fx.synthetic_values()['output_dir']))
        return ' | '.join(payload['refused'])

    def test_segment_spec_refusals(self):
        self.assertIn('one-element list', self.refused(accelerator='gpu', devices=[0, 1]))
        self.assertIn('train_batch_size', self.refused(train_batch_size=2))
        self.assertIn('accumulate_grad_batches', self.refused(accumulate_grad_batches=2))
        self.assertIn('lr_scale_with_batch', self.refused(lr_scale_with_batch=True))

    def test_devices_integer_refused(self):
        """Approval note item 1: on gpu, devices=1 is not written as an integer into this entry's config."""
        self.assertIn('one-element list', self.refused(accelerator='gpu', devices=1))
        self.assertIn('nonempty list of ids', self.refused(accelerator='gpu', devices=[]))
        self.assertIn('nonempty list of ids', self.refused(accelerator='gpu', devices=[True]))

    def test_cpu_devices_only_the_count_one(self):
        """Note 5d0f2669... part three: the gpu form is not carried over to cpu, and cpu takes nothing but the count 1."""
        self.assertIn('on cpu needs devices as the count 1', self.refused(accelerator='cpu', devices=[0]))
        self.assertIn('on cpu needs devices as the count 1', self.refused(accelerator='cpu', devices=[0, 1]))
        self.assertIn('nonempty list of ids', self.refused(accelerator='cpu', devices=2))
        self.assertIn('nonempty list of ids', self.refused(accelerator='cpu', devices=0))
        self.assertIn('nonempty list of ids', self.refused(accelerator='cpu', devices=True))
        self.assertIn('nonempty list of ids', self.refused(accelerator='cpu', devices='1'))

    def test_cpu_devices_one_is_passed_as_the_count(self):
        pl = sys.modules.get('pytorch_lightning')
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, accelerator='cpu', devices=1))
        code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, 0, payload)
        pl = sys.modules['pytorch_lightning']
        self.assertEqual(pl.LAST['kwargs']['devices'], 1)
        self.assertEqual(pl.LAST['kwargs']['accelerator'], 'cpu')

    def test_devices_one_element_gpu_id_accepted_and_passed_as_list(self):
        import pytorch_lightning as pl
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, accelerator='gpu', devices=[ff.SYNTHETIC_TEST_GPU_ID]))
        code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, 0, payload)
        self.assertEqual(pl.LAST['kwargs']['devices'], [ff.SYNTHETIC_TEST_GPU_ID])
        self.assertEqual(pl.LAST['kwargs']['accumulate_grad_batches'], 1)

    def test_missing_spec_values_refused(self):
        for name in ('accumulate_grad_batches', 'lr_scale_with_batch', 'train_batch_size', 'devices'):
            path, sha = self.fx.write_config(overrides=SEGMENT, drop=(name,))
            code, payload = run(path, sha, sub='segment')
            self.assertEqual(code, train_entry.EXIT_CONFIG, name)
            self.assertIn(name, ' | '.join(payload['refused']))

    def test_precision_differing_from_application_stops(self):
        path, sha = self.fx.write_config(overrides=SEGMENT)
        code, payload = run(path, sha, sub='segment', env={'CL94_STANDIN_PRECISION_RESOLVES_TO': '16-mixed'})
        self.assertEqual(code, train_entry.EXIT_CONFIG, payload)
        self.assertIn('precision resolved to 16-mixed', payload['refused'])

    def test_precision_resolution_recorded(self):
        path, sha = self.fx.write_config(overrides=SEGMENT)
        code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, 0, payload)
        row = [r for r in lines(payload['run_dir'], 'run_events.jsonl') if r['kind'] == 'trainer_resolved'][0]
        self.assertEqual(row['precision'], '32-true')

    def test_precision_null_refused_no_inference(self):
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, precision=None))
        code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('precision', ' | '.join(payload['refused']))

    def test_extra_checkpoint_callback_stops(self):
        """Section 4.5: an unexpected checkpoint callback would be a save path around the budget, publication and lineage."""
        path, sha = self.fx.write_config(overrides=SEGMENT)
        code, payload = run(path, sha, sub='segment', env={'CL94_STANDIN_EXTRA_MODEL_CHECKPOINT': '1'})
        self.assertEqual(code, train_entry.EXIT_CONFIG, payload)
        self.assertIn('unexpected checkpoint callbacks', payload['refused'])

    def test_csv_logger_refused(self):
        self.assertIn('logger', self.refused(logger='csv'))


class PhaseAndStageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def test_stage_fields_fixed(self):
        for name, bad in (('stage_name', 'autobot_h5'), ('stage_test_cap_bytes', 17_179_869_185), ('stage_test_cap_bytes', 16_000_000_000)):
            doc = ec.template()
            doc['fields'][name]['value'] = bad
            doc['synthetic_fixture'], doc['synthetic_test_values'] = True, self.fx.synthetic_values()
            with self.assertRaises(ec.ConfigRefused) as caught:
                ec.resolve(doc, 'test')
            self.assertIn(name, ' | '.join(caught.exception.problems))
        template = ec.template()['fields']
        self.assertEqual(template['stage_name']['value'], 'autobot_training')
        self.assertEqual(template['stage_test_cap_bytes']['value'], 17_179_869_184)

    def test_every_field_classified(self):
        fields = ec.template()['fields']
        self.assertEqual({v['stage_needed'] for v in fields.values()}, {'L', 'S', 'S/F', 'F'})
        self.assertEqual(fields['accumulate_grad_batches']['stage_needed'], 'L')
        self.assertEqual(fields['stage_name']['stage_needed'], 'L')
        self.assertEqual(fields['seed']['stage_needed'], 'S/F')
        self.assertEqual(fields['preregistered_recovery_reasons']['stage_needed'], 'F')
        self.assertEqual(fields['budget_reservation_bytes']['stage_needed'], 'S')

    def server_doc(self, **over):
        path, _ = self.fx.write_formal_config(overrides=dict(SEGMENT, run_phase='server_test', **over), keep_pending=ec.STAGE_F_ONLY)
        with open(path, encoding='utf-8') as handle:
            return json.load(handle)

    def test_server_test_config_resolves_with_f_fields_pending(self):
        values = ec.resolve(self.server_doc(), 'segment')
        self.assertEqual(values['preregistered_recovery_reasons'], [])
        self.assertIsNone(values['first_seed_lineage_sha256'])

    def test_every_s_field_missing_refused(self):
        """Section 2: each S field, left pending, stops a server test config."""
        doc = self.server_doc()
        names = [n for n, row in ec.template()['fields'].items() if row['stage_needed'] in ('S', 'S/F', 'L') and n not in ec.RULED_FIELDS
                 and n not in ('approved_verification_rule_version', 'parent_roots', 'verification_roots')]
        self.assertGreater(len(names), 35)
        for name in names:
            trial = json.loads(json.dumps(doc))
            trial['fields'][name]['value'] = ec.PENDING
            with self.assertRaises(ec.ConfigRefused, msg=name) as caught:
                ec.resolve(trial, 'segment')
            self.assertIn(name, ' | '.join(caught.exception.problems))

    def test_f_field_filled_in_test_phase_refused(self):
        doc = self.server_doc()
        doc['fields']['preregistered_recovery_reasons']['value'] = ['x']
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, 'segment')
        self.assertIn('stays pending', caught.exception.problems[0])

    def test_train_flow_refused_in_test_phase(self):
        with self.assertRaises(ec.ConfigRefused):
            ec.check_flow({'run_phase': 'server_test'}, 'train', 'train')

    def test_followup_seed_refused_without_formal_evidence(self):
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(self.server_doc(seed=20261007), 'segment')
        self.assertIn('20261006 goes first', ' | '.join(caught.exception.problems))

    def test_sub_reserves_must_fit_the_reservation(self):
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(self.server_doc(budget_reservation_bytes=1000), 'segment')
        self.assertIn('two-copy save peak', ' | '.join(caught.exception.problems))

    def test_template_holds_no_filled_s_value(self):
        for name, row in ec.template()['fields'].items():
            if row['stage_needed'] in ('S', 'S/F', 'F'):
                self.assertEqual(row['value'], ec.PENDING, name)


class ReadBindingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))
        self.dataset = types.SimpleNamespace(data_loaded_keys=[], data_loaded={})
        for root in self.fx.roots:
            key = root['root_id'] + '_k'
            self.dataset.data_loaded_keys.append(key)
            self.dataset.data_loaded[key] = {'h5_path': os.path.join(root['h5_dir'], '0.h5')}

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, frozen=None, dataset=None):
        return es.check_read_binding(dataset or self.dataset, self.fx.roots, self.fx.frozen_roots if frozen is None else frozen, ff.sha_file)

    def test_clean(self):
        self.assertEqual(self.check(), [])

    def test_read_binding_refusals(self):
        """Not by the string: each link between opened file, identity, basis and SHA can break on its own."""
        def changed(**over):
            frozen = json.loads(json.dumps(self.fx.frozen_roots))
            frozen[0].update(over)
            return frozen
        self.assertTrue(any('artifact identity' in p for p in self.check(changed(artifact_sha256='a' * 64))))
        self.assertTrue(any('acceptance state' in p for p in self.check(changed(acceptance={'state': 'CLOSED_RESIDUAL', 'basis': self.fx.frozen_roots[0]['acceptance']['basis']}))))
        self.assertTrue(any('acceptance basis' in p for p in self.check(changed(acceptance={'state': 'COMMITTED', 'basis': {'path': self.fx.frozen_path, 'sha256': '0' * 64}}))))
        self.assertTrue(any('file_list.pkl' in p for p in self.check(changed(file_list_sha256='0' * 64))))
        self.assertTrue(any('not in the frozen root record' in p for p in self.check(self.fx.frozen_roots[1:])))

    def test_well_formed_sha_string_is_not_enough(self):
        """The bytes on disk differ from the frozen SHA while every string still matches."""
        with open(os.path.join(self.fx.roots[0]['h5_dir'], '0.h5'), 'ab') as handle:
            handle.write(b'x')
        self.assertTrue(any('bytes of' in p for p in self.check()))

    def test_opened_path_elsewhere_refused(self):
        self.dataset.data_loaded[self.dataset.data_loaded_keys[0]]['h5_path'] = os.path.join(self.fx.base, 'other', '0.h5')
        problems = self.check()
        self.assertTrue(any('in no bound root' in p for p in problems))

    def test_new_layout_refused(self):
        self.dataset.data_loaded[self.dataset.data_loaded_keys[0]]['h5_path'] = os.path.join(self.fx.roots[0]['h5_dir'], '1.h5')
        self.assertTrue(any('frozen record names only' in p for p in self.check()))

    def test_entry_stops_on_read_binding(self):
        frozen = json.loads(json.dumps(self.fx.frozen_roots))
        frozen[0]['file_list_sha256'] = '0' * 64
        ff.write_json(self.fx.frozen_root_path, {'roots': frozen})
        path, sha = self.fx.write_config()
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_MEMBERSHIP, payload)
        self.assertIn('read binding', payload['refused'])
        self.assertFalse(os.path.exists(self.fx.synthetic_values()['output_dir']))


class MilestoneCompareTests(unittest.TestCase):
    def rows(self):
        return [{'epoch': 1, 'batch_idx': i, 'global_step': i, 'lr_hex': ['0x1.0p-1'], 'scheduler_states': [{'last_epoch': 0}]} for i in range(3)]

    def test_identical(self):
        self.assertEqual(cr.compare_lr_scheduler_by_step(self.rows(), self.rows()), [])

    def test_one_step_lr_differs_though_epoch_summary_same(self):
        other = self.rows()
        other[1]['lr_hex'] = ['0x1.0p-2']
        diffs = cr.compare_lr_scheduler_by_step(self.rows(), other)
        self.assertEqual([(d['path'], d['batch_idx']) for d in diffs], [('lr_hex', 1)])

    def test_scheduler_state_differs_with_same_lr(self):
        other = self.rows()
        other[2]['scheduler_states'] = [{'last_epoch': 1}]
        self.assertEqual(cr.compare_lr_scheduler_by_step(self.rows(), other)[0]['path'], 'scheduler_states')

    def test_missing_state_is_not_skipped(self):
        other = self.rows()
        del other[0]['scheduler_states']
        self.assertEqual(cr.compare_lr_scheduler_by_step(self.rows(), other)[0]['what'], 'missing, not skipped')

    def test_step_count_differs(self):
        self.assertTrue(cr.compare_lr_scheduler_by_step(self.rows(), self.rows()[:2]))

    def test_step_log_holds_whole_scheduler_state(self):
        tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(tmp.cleanup)
        fx = ff.Fixture(os.path.join(tmp.name, 'fx'))
        path, sha = fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        row = lines(payload['run_dir'], 'step_log_rank0.jsonl')[0]
        state = row['scheduler_states'][0]
        for key in ('milestones', 'last_epoch', 'gamma', '_last_lr'):
            self.assertIn(key, state)
        self.assertEqual(state['gamma'], {'float_hex': (0.5).hex()})

    def test_the_t6_criterion_on_the_bound_source_order(self):
        """The stand-in steps the scheduler where the bound source does; hooks, real scheduler and real checkpoints then meet the real criterion.  The order itself is read from source, not shown here."""
        import tpack_compare
        tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(tmp.cleanup)
        fx = ff.Fixture(os.path.join(tmp.name, 'fx'), method_overrides={'learning_rate_sched': [2]})
        path, sha = fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '3'})
        self.assertEqual(code, 0, payload)
        rows = lines(payload['run_dir'], 'step_log_rank0.jsonl')
        per_epoch = sum(r['epoch'] == 1 for r in rows)
        self.assertGreater(per_epoch, 1)
        spec = {'run_a': payload['run_dir'], 'lineage_a': payload['lineage'], 'milestone': 2, 'steps_per_epoch': per_epoch, 'gamma': 0.5, 'final_epoch': 3, 'saved_state_epochs': [1, 2]}
        differences, table, saved = tpack_compare.compare_milestone(spec)
        self.assertEqual(differences, [])
        self.assertEqual([r['last_epoch_while_training'] for r in table], [0, 1, 2])
        self.assertEqual([r['last_row_last_epoch'] for r in table], [1, 2, 3])
        self.assertEqual([r['last_epoch'] for r in saved], [[1], [2]])
        self.assertEqual(float.fromhex(table[1]['lr_used']), float.fromhex(table[0]['lr_used']))
        self.assertEqual(float.fromhex(table[1]['last_row_lr_after_step']), float.fromhex(table[0]['lr_used']) * 0.5)
        self.assertEqual(float.fromhex(saved[1]['lr_after_step'][0]), float.fromhex(table[0]['lr_used']) * 0.5)

    def test_misalignment_message_does_not_conclude_a_cause(self):
        """23:14 point 3: the entry stops to look into the cause; its own reading may be the wrong side."""
        source = open(os.path.join(ff.ROOT, 'entry_checkpoint.py'), encoding='utf-8').read()
        self.assertIn('differs from what the entry expects', source)
        self.assertNotIn('lost a scheduler step', source)
        self.assertNotIn('2.1.4', source)


if __name__ == '__main__':
    unittest.main()
