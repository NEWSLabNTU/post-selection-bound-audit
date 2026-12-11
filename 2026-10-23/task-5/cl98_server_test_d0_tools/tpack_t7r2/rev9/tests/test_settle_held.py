"""CL94 rev1 item 3: the out-of-process settlement tool against the bound ledger's semantics.  No numpy, so it also runs in WSL, where
the last class uses a real process, real /proc, a Unix socket and the ledger's real reference scan."""
import ast
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest

import test_ledger_contract as lt
from test_ledger_contract import LEDGER

import entry_budget as eb  # noqa: E402
import entry_ledger as el  # noqa: E402
import settle_held as sh  # noqa: E402

PID, TICKS = 999999, 4242
BOOT, NS = lt.FIXTURE_BOOT, lt.FIXTURE_NS


def host(boot=BOOT, namespace=NS):
    return lambda: {'boot_id': boot, 'pid_namespace': namespace}


def write_stat(proc, pid, ticks):
    folder = os.path.join(proc, str(pid))
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, 'stat'), 'w', encoding='utf-8') as handle:
        handle.write('%d (py thon) S %s %d 0 0\n' % (pid, ' '.join(['0'] * 18), ticks))


class ProcessStateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94s')
        self.proc = os.path.join(self.tmp.name, 'proc')
        os.makedirs(self.proc)

    def tearDown(self):
        self.tmp.cleanup()

    def state(self):
        return sh.process_state(PID, TICKS, self.proc)[0]

    def test_absent_is_exited(self):
        self.assertEqual(self.state(), sh.EXITED)

    def test_same_identity_is_alive(self):
        write_stat(self.proc, PID, TICKS)
        self.assertEqual(self.state(), sh.ALIVE)

    def test_other_identity_is_exited_pid_reused(self):
        write_stat(self.proc, PID, TICKS + 1)
        state, detail = sh.process_state(PID, TICKS, self.proc)
        self.assertEqual(state, sh.EXITED)
        self.assertIn('reused', detail)

    def test_proc_missing_is_unknown(self):
        self.assertEqual(sh.process_state(PID, TICKS, os.path.join(self.tmp.name, 'none'))[0], sh.UNKNOWN)

    def test_garbled_stat_is_unknown(self):
        write_stat(self.proc, PID, TICKS)
        for text in ('', 'no parenthesis at all', '%d (x) S 1 2' % PID, '%d (x) S %s notanumber' % (PID, ' '.join(['0'] * 18))):
            with open(os.path.join(self.proc, str(PID), 'stat'), 'w', encoding='utf-8') as handle:
                handle.write(text)
            self.assertEqual(self.state(), sh.UNKNOWN, text)

    def test_unreadable_stat_is_unknown(self):
        os.makedirs(os.path.join(self.proc, str(PID), 'stat'))  # opening a directory fails with an OSError on both platforms
        self.assertEqual(self.state(), sh.UNKNOWN)

    def test_permission_error_is_unknown(self):
        write_stat(self.proc, PID, TICKS)
        from unittest import mock
        with mock.patch('builtins.open', side_effect=PermissionError('hidden')):
            self.assertEqual(self.state(), sh.UNKNOWN)

    def test_entry_without_stat_is_unknown(self):
        os.makedirs(os.path.join(self.proc, str(PID)))
        self.assertEqual(self.state(), sh.UNKNOWN)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94s')
        self.project = os.path.realpath(self.tmp.name)
        self.proc = os.path.join(self.project, 'proc')
        os.makedirs(self.proc)
        self.sched = lt.scheduler(self.project)
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(self.sched.close)
        self.rpc = lt.rpc_for(self.sched)
        self.backend = el.TrainingLedgerBackend(self.rpc, 'a', os.path.join(self.project, 'a'), 1 << 20)
        record = self.backend.open_run()
        self.token, self.task, self.root = self.backend.token, self.backend.task_id, self.backend.output_root
        os.makedirs(self.root)
        with open(os.path.join(self.root, 'reservation.json'), 'w', encoding='utf-8') as handle:
            json.dump(dict(record, worker_pid=PID, worker_start_ticks=TICKS), handle)
        self.host = host()

    def call(self, action, **over):
        args = {'token': self.token, 'task': self.task, 'root': self.root, 'pid': PID, 'start-ticks': TICKS}
        args.update(over)
        argv = [action, '--endpoint', '{}']
        for key, value in args.items():
            argv += ['--' + key, str(value)]
        return sh.run(argv, rpc=self.rpc, proc_root=self.proc, host_identity=self.host)

    def row(self):
        return [r for r in self.sched.status()['reservations'] if r['token'] == self.token][0]

    def held(self):
        self.backend.settle_failure('fixture')
        self.assertEqual(self.row()['state'], 'HELD')


class IdentityTests(Base):
    def refused(self, text, **over):
        for action, state in (('close-held', 'HELD'),):
            code, report = self.call(action, **over)
            self.assertEqual(code, sh.EXIT_REFUSED, report)
            self.assertEqual(report['status'], 'REFUSED')
            self.assertIn(text, report['message'])
            self.assertEqual(self.row()['state'], state)

    def setUp(self):
        super().setUp()
        self.held()

    def test_token_mismatch_refused(self):
        self.refused('token is not one', token='0' * 32)

    def test_task_mismatch_refused(self):
        self.refused('task differs', task='autobot_training:other')

    def test_root_mismatch_refused(self):
        self.refused('root differs', root=os.path.join(self.project, 'other'))

    def test_pid_mismatch_refused(self):
        self.refused('pid differs', pid=PID + 1)

    def test_start_identity_mismatch_refused(self):
        self.refused('start identity differs', **{'start-ticks': TICKS + 1})

    def test_missing_reservation_file_refused(self):
        os.remove(os.path.join(self.root, 'reservation.json'))
        self.refused('no reservation.json')

    def test_reservation_file_naming_another_token_refused(self):
        path = os.path.join(self.root, 'reservation.json')
        record = json.load(open(path, encoding='utf-8'))
        os.remove(path)
        with open(path, 'w', encoding='utf-8') as handle:
            json.dump(dict(record, token='other'), handle)
        self.refused('names another token')


class CloseTests(Base):
    def test_live_process_refused_and_state_kept(self):
        self.held()
        write_stat(self.proc, PID, TICKS)
        code, report = self.call('close-held')
        self.assertEqual(code, sh.EXIT_REFUSED)
        self.assertIn('worker is alive', report['message'])
        self.assertEqual(self.row()['state'], 'HELD')

    def test_unreadable_process_refused_and_state_kept(self):
        """The ledger alone would read an unreadable start time as not running; this tool must stop first."""
        self.held()
        write_stat(self.proc, PID, TICKS)
        with open(os.path.join(self.proc, str(PID), 'stat'), 'w', encoding='utf-8') as handle:
            handle.write('garbled')
        code, report = self.call('close-held')
        self.assertEqual(code, sh.EXIT_REFUSED)
        self.assertIn('worker is unknown', report['message'])
        self.assertEqual(self.row()['state'], 'HELD')

    def test_proc_unavailable_refused(self):
        self.held()
        code, report = sh.run(['close-held', '--endpoint', '{}', '--token', self.token, '--task', self.task, '--root', self.root, '--pid', str(PID),
                               '--start-ticks', str(TICKS)], rpc=self.rpc, proc_root=os.path.join(self.project, 'none'), host_identity=self.host)
        self.assertEqual(code, sh.EXIT_REFUSED)
        self.assertEqual(self.row()['state'], 'HELD')

    def test_pid_reused_counts_as_exited_and_closes(self):
        self.held()
        write_stat(self.proc, PID, TICKS + 7)
        code, report = self.call('close-held')
        self.assertEqual(code, 0, report)
        self.assertEqual(report['state'], 'CLOSED_RESIDUAL')
        self.assertIn('reused', report['process']['detail'])

    def test_exited_process_closes_and_keeps_files(self):
        self.held()
        with open(os.path.join(self.root, 'x.part'), 'wb') as handle:
            handle.write(b'x' * 5000)
        code, report = self.call('close-held')
        self.assertEqual(code, 0, report)
        self.assertEqual(report['state'], 'CLOSED_RESIDUAL')
        self.assertFalse(report['files_modified_or_deleted'])
        self.assertTrue(os.path.exists(os.path.join(self.root, 'x.part')))
        stage = self.sched.status()['stages'][el.STAGE_NAME]
        self.assertEqual((stage['reserved_bytes'], stage['committed_bytes']), (0, eb.tree_allocated_bytes(self.root)))

    def test_close_needs_held(self):
        code, report = self.call('close-held')
        self.assertEqual(code, sh.EXIT_REFUSED)
        self.assertIn('needs HELD', report['message'])
        self.assertEqual(self.row()['state'], 'ACTIVE')

    def test_second_close_refused(self):
        self.held()
        self.assertEqual(self.call('close-held')[0], 0)
        self.assertEqual(self.call('close-held')[0], sh.EXIT_REFUSED)

    def test_ledger_reference_scan_refusal_reported(self):
        self.sched._process_refs = lambda root, ignore: [{'pid': 1, 'reasons': ['cwd']}]
        self.held()
        code, report = self.call('close-held')
        self.assertEqual(code, sh.EXIT_CLOSE_REFUSED)
        self.assertEqual(report['status'], 'CLOSE_HELD_REFUSED')
        self.assertEqual(self.row()['state'], 'HELD')

    def test_residual_above_reservation_reported_no_extend(self):
        self.held()
        with open(os.path.join(self.root, 'big'), 'wb') as handle:
            handle.write(b'x' * ((1 << 20) + 8192))
        code, report = self.call('close-held')
        self.assertEqual(code, sh.EXIT_CLOSE_REFUSED)
        self.assertEqual(report['code'], 'EXTENSION_REQUIRED')
        self.assertEqual(self.row()['reserved_bytes'], 1 << 20)


class ComparabilityTests(Base):
    """Checked ahead of the four states.  Each case would otherwise read as exited: this /proc has no such PID."""

    def refused(self, action='close-held'):
        code, report = self.call(action)
        self.assertEqual(code, sh.EXIT_REFUSED, report)
        self.assertIn('worker is unknown', report['message'])
        return report

    def setUp(self):
        super().setUp()
        self.held()

    def edit_record(self, change):
        path = os.path.join(self.root, 'reservation.json')
        with open(path, encoding='utf-8') as handle:
            record = json.load(handle)
        change(record)
        os.remove(path)
        with open(path, 'w', encoding='utf-8') as handle:
            json.dump(record, handle)

    def test_other_boot_is_unknown(self):
        self.host = host(boot='99999999-2222-3333-4444-555555555555')
        self.refused()
        self.assertEqual(self.row()['state'], 'HELD')

    def test_other_namespace_is_unknown(self):
        self.host = host(namespace='pid:[1]')
        self.refused()
        self.assertEqual(self.row()['state'], 'HELD')

    def test_unreadable_here_is_unknown(self):
        def fails():
            raise el.IdentityUnavailable('permission denied')
        self.host = fails
        self.refused()

    def test_record_without_identity_is_unknown_and_not_made_up(self):
        for name in ('worker_boot_id', 'worker_pid_namespace'):
            before = open(os.path.join(self.root, 'reservation.json'), encoding='utf-8').read()
            self.edit_record(lambda r: r.pop(name))
            self.refused()
            os.remove(os.path.join(self.root, 'reservation.json'))
            with open(os.path.join(self.root, 'reservation.json'), 'w', encoding='utf-8') as handle:
                handle.write(before)
        self.assertEqual(self.row()['state'], 'HELD')

    def test_hold_is_guarded_the_same_way(self):
        other = el.TrainingLedgerBackend(self.rpc, 'b', os.path.join(self.project, 'b'), 1 << 20)
        record = other.open_run()
        os.makedirs(other.output_root)
        with open(os.path.join(other.output_root, 'reservation.json'), 'w', encoding='utf-8') as handle:
            json.dump(dict(record, worker_pid=PID, worker_start_ticks=TICKS), handle)
        self.host = host(namespace='pid:[1]')
        self.token, self.task, self.root = other.token, other.task_id, other.output_root
        self.refused('hold')
        self.assertEqual(self.row()['state'], 'ACTIVE')

    def test_namespace_compared_before_the_four_states(self):
        from unittest import mock
        self.host = host(namespace='pid:[1]')
        with mock.patch.object(sh, 'process_state', side_effect=AssertionError('read too early')):
            self.refused()

    def test_close_always_passes_bound_pid_and_identity(self):
        """Never LEGACY_UNBOUND_PATH_QUIESCENCE."""
        seen = []

        def spy(op, **payload):
            if op == 'close_held':
                seen.append(payload)
            return self.rpc(op, **payload)

        code, report = sh.run(['close-held', '--endpoint', '{}', '--token', self.token, '--task', self.task, '--root', self.root, '--pid', str(PID),
                               '--start-ticks', str(TICKS)], rpc=spy, proc_root=self.proc, host_identity=self.host)
        self.assertEqual(code, 0, report)
        self.assertEqual((seen[0]['worker_pid'], seen[0]['worker_start_ticks']), (PID, TICKS))
        self.assertEqual(report['worker_exit_proof']['mode'], 'PID_START_IDENTITY_EXITED')

    def test_settle_tool_is_the_only_close_path(self):
        for name in sorted(os.listdir(os.path.dirname(sh.__file__))):
            if name.endswith('.py') and name != 'settle_held.py':
                with open(os.path.join(os.path.dirname(sh.__file__), name), encoding='utf-8') as handle:
                    self.assertNotIn("'close_held'", handle.read(), name)


class HoldTests(Base):
    def test_hold_after_exit_then_close(self):
        with open(os.path.join(self.root, 'x'), 'wb') as handle:
            handle.write(b'x' * 5000)
        code, report = self.call('hold', reason='killed')
        self.assertEqual(code, 0, report)
        self.assertEqual(report['state'], 'HELD')
        self.assertEqual(self.row()['actual_written_bytes'], eb.tree_allocated_bytes(self.root))
        self.assertEqual(self.call('close-held')[0], 0)

    def test_hold_refused_while_alive_or_unknown(self):
        write_stat(self.proc, PID, TICKS)
        self.assertEqual(self.call('hold')[0], sh.EXIT_REFUSED)
        with open(os.path.join(self.proc, str(PID), 'stat'), 'w', encoding='utf-8') as handle:
            handle.write('garbled')
        self.assertEqual(self.call('hold')[0], sh.EXIT_REFUSED)
        self.assertEqual(self.row()['state'], 'ACTIVE')

    def test_actual_above_reservation_is_hold_refused(self):
        with open(os.path.join(self.root, 'big'), 'wb') as handle:
            handle.write(b'x' * ((1 << 20) + 8192))
        code, report = self.call('hold')
        self.assertEqual(code, sh.EXIT_HOLD_REFUSED)
        self.assertEqual(report['status'], 'HOLD_REFUSED')
        self.assertIs(report['converted_to_held'], False)
        self.assertEqual((self.row()['state'], self.row()['reserved_bytes']), ('ACTIVE', 1 << 20), 'stopped: no extension')

    def test_hold_never_goes_below_ledger_count(self):
        self.sched.authorize_write(token=self.token, actual_written_bytes=100_000, next_write_bytes=0)
        code, report = self.call('hold')
        self.assertEqual(code, 0, report)
        self.assertEqual(self.row()['actual_written_bytes'], 100_000)

    def test_hold_needs_active(self):
        self.held()
        code, report = self.call('hold')
        self.assertEqual(code, sh.EXIT_REFUSED)
        self.assertIn('needs ACTIVE', report['message'])


class NoTakeoverTests(unittest.TestCase):
    def test_other_stage_never_taken_over(self):
        """Standing in for an old HELD such as 973eb53b...: even a perfect binding with a forged file changes nothing."""
        with tempfile.TemporaryDirectory(prefix='cl94s') as d:
            project = os.path.realpath(d)
            sched = lt.scheduler(project, budgets={'autobot_h5': LEDGER.Budget('autobot_h5', 1 << 40, 0), el.STAGE_NAME: LEDGER.Budget(el.STAGE_NAME, lt.CAP, 0)})
            try:
                root = os.path.join(project, 'old')
                token = sched.reserve(task_id='old', stage='autobot_h5', component='c', output_root=root, bytes_requested=1000)['token']
                sched.hold(token=token, actual_written_bytes=10, reason='old')
                os.makedirs(root)
                with open(os.path.join(root, 'reservation.json'), 'w', encoding='utf-8') as handle:
                    json.dump({'token': token, 'task_id': 'old', 'worker_pid': PID, 'worker_start_ticks': TICKS}, handle)
                code, report = sh.run(['close-held', '--endpoint', '{}', '--token', token, '--task', 'old', '--root', root, '--pid', str(PID), '--start-ticks', str(TICKS)],
                                      rpc=lt.rpc_for(sched), proc_root=project, host_identity=host())
                self.assertEqual(code, sh.EXIT_REFUSED)
                self.assertIn('never takes over', report['message'])
                self.assertEqual(sched.status()['reservations'][0]['state'], 'HELD')
            finally:
                sched.close()

    def test_tool_surface_is_thin(self):
        source = open(sh.__file__, encoding='utf-8').read()
        tree = ast.parse(source)
        imports = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertEqual(imports, {'argparse', 'json', 'os', 'sys', 'entry_ledger', 'entry_budget'})
        calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'rpc']
        self.assertEqual(sorted(c.args[0].value for c in calls), ['close_held', 'hold', 'status'])
        attrs = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
        for word in ('kill', 'remove', 'unlink', 'rmtree', 'rename', 'system', 'Popen', 'listdir', 'walk', 'glob', 'execute'):
            self.assertNotIn(word, attrs)
        self.assertNotIn("'w'", source)
        self.assertNotIn('extend', [c.args[0].value for c in calls])


WORKER = """
import json, os, sys
sys.path.insert(0, sys.argv[1])
import entry_ledger as el
backend = el.TrainingLedgerBackend(el.SocketRpc({'kind': 'unix', 'path': sys.argv[2]}), 'run', sys.argv[3], 1 << 20)
record = backend.open_run()
os.makedirs(sys.argv[3])
with open(os.path.join(sys.argv[3], 'reservation.json'), 'w') as handle:
    json.dump(record, handle)
print(json.dumps(record), flush=True)
sys.stdin.read()
"""


@unittest.skipUnless(os.name == 'posix' and os.path.isdir('/proc/self/ns'), 'real /proc only')
class RealProcessTests(unittest.TestCase):
    def test_real_process_real_scan_over_unix_socket(self):
        """A real worker process states its own identity, ahead of a real reservation; the real tool settles it over a real socket."""
        with tempfile.TemporaryDirectory(prefix='cl94s') as d:
            project = os.path.realpath(d)
            sched = lt.scheduler(project, process_refs=LEDGER._processes_referencing)
            sched.db.close()
            sched.db = sqlite3.connect(sched.config.ledger_path, isolation_level=None, check_same_thread=False)
            sched.db.row_factory = sqlite3.Row
            path = os.path.join(project, 's.sock')
            server = LEDGER._UnixServer(path, LEDGER._RPCHandler)
            server.scheduler = sched
            threading.Thread(target=server.serve_forever, kwargs={'poll_interval': 0.05}, daemon=True).start()
            endpoint = {'kind': 'unix', 'path': path}
            root = os.path.join(project, 'run')
            src = os.path.dirname(sh.__file__)
            worker = subprocess.Popen([sys.executable, '-B', '-c', WORKER, src, path, root], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            try:
                record = json.loads(worker.stdout.readline())
                self.assertEqual(record['worker_pid'], worker.pid, 'the worker itself, not whoever started it')
                self.assertNotEqual(record['worker_pid'], os.getpid())
                token, ticks = record['token'], record['worker_start_ticks']
                here = el.read_namespace_identity()
                self.assertEqual((record['worker_boot_id'], record['worker_pid_namespace']), (here['boot_id'], here['pid_namespace']))

                def cli(action):
                    done = subprocess.run([sys.executable, '-B', sh.__file__, action, '--endpoint', json.dumps(endpoint), '--token', token, '--task', 'autobot_training:run',
                                           '--root', root, '--pid', str(worker.pid), '--start-ticks', str(ticks)], capture_output=True, text=True, timeout=60)
                    return done.returncode, json.loads(done.stdout.splitlines()[-1])

                self.assertEqual(cli('hold')[0], sh.EXIT_REFUSED, 'alive')
                sched.hold(token=token, actual_written_bytes=0, reason='worker asked')
                code, report = cli('close-held')
                self.assertEqual(code, sh.EXIT_REFUSED, report)
                self.assertIn('worker is alive', report['message'])
                worker.terminate()
                worker.wait(30)
                code, report = cli('close-held')
                self.assertEqual(code, 0, report)
                self.assertEqual(report['state'], 'CLOSED_RESIDUAL')
                self.assertEqual(report['worker_exit_proof']['mode'], 'PID_START_IDENTITY_EXITED')
            finally:
                if worker.poll() is None:
                    worker.kill()
                    worker.wait(30)
                worker.stdin.close()
                worker.stdout.close()
                server.shutdown()
                server.server_close()
                sched.close()


if __name__ == '__main__':
    unittest.main()
