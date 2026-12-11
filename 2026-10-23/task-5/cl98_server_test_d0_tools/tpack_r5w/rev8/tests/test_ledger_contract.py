"""CL94 P1: entry-side ledger interface against the semantics of the BOUND ledger copy (81af7620...), loaded read only.

The bound file is not changed and nothing here deploys it.  LedgerConfig.load refuses the new stage, as the bound lines 214-220
require; these tests build the frozen config object directly, in a temporary directory, to exercise reserve, authorize_write,
commit, hold and close_held as written.  That is what the adaptation plan's line-by-line claims rest on.

Pure logic: no torch or numpy, so it also runs in WSL, where st_blocks and /proc are real."""
import dataclasses
import hashlib
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import threading
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
DELIVERY = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(DELIVERY, 'src'))

import entry_budget as eb  # noqa: E402
import entry_ledger as el  # noqa: E402

BOUND_SHA = '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'
BOUND_PATH = os.environ.get('CL94_BOUND_LEDGER') or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(DELIVERY))), 'task_D_v0_49_memory_tensor_compare', 'delivery', 'package', 'C', 'cross_stage_ledger.py')
PLENTY = 9_000_000_000_000
CAP = 17_179_869_184


def load_bound():
    with open(BOUND_PATH, 'rb') as handle:
        data = handle.read()
    if hashlib.sha256(data).hexdigest() != BOUND_SHA:
        raise RuntimeError('bound ledger SHA differs')
    spec = importlib.util.spec_from_file_location('cross_stage_ledger_bound', BOUND_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return module


LEDGER = load_bound()
REAL_READ_WORKER_IDENTITY = el.read_worker_identity
FIXTURE_BOOT = '11111111-2222-3333-4444-555555555555'
FIXTURE_NS = 'pid:[4026531836]'


def fixture_identity():
    """Synthetic: these tests are about ledger semantics, and Windows has no /proc.  Real reads are tested below and in test_settle_held."""
    return {'worker_pid': os.getpid(), 'worker_start_ticks': 1234, 'worker_boot_id': FIXTURE_BOOT, 'worker_pid_namespace': FIXTURE_NS}


el.read_worker_identity = fixture_identity


def scheduler(project, free=PLENTY, process_refs=None, budgets=None, sleep=True):
    budgets = budgets or {'autobot_training': LEDGER.Budget('autobot_training', CAP, 0)}
    config = LEDGER.LedgerConfig(project_root=__import__('pathlib').Path(project).resolve(), ledger_path=__import__('pathlib').Path(project).resolve() / 'ledger.sqlite',
                                 reserve_free_bytes=4_000_000_000_000, budgets=budgets, legacy_committed=(), endpoint={'kind': 'tcp', 'host': '127.0.0.1', 'port': 1},
                                 allocation_quantum_bytes=4096, per_artifact_allocation_margin_bytes=65536)
    return LEDGER.LedgerScheduler(config, disk_free=lambda p: free, process_refs=process_refs or (lambda root, ignore: []), sleeper=lambda s: None)


def rpc_for(sched):
    def call(op, **payload):
        try:
            return getattr(sched, op)(**payload)
        except LEDGER.LedgerError as exc:
            raise el.LedgerRpcError(exc.code, str(exc))
    return call


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.project = os.path.realpath(self.tmp.name)
        self.sched = scheduler(self.project)
        self.rpc = rpc_for(self.sched)

    def tearDown(self):
        self.sched.close()
        self.tmp.cleanup()

    def backend(self, name='t4a', bytes_=1 << 30, application=None):
        return el.TrainingLedgerBackend(self.rpc, name, os.path.join(self.project, name), bytes_, application)

    def app(self, rows):
        return {'stage_name': el.STAGE_NAME, 'stage_test_cap_bytes': CAP, 'runs': [
            {'run_identity': n, 'output_dir': os.path.join(self.project, n), 'budget_reservation_bytes': b} for n, b in rows]}


class BoundLedgerSemanticsTests(Base):
    def test_load_refuses_the_new_stage(self):
        """Why the ledger must change: bound lines 214-220 compare all caps with the three registered values."""
        path = os.path.join(self.project, 'c.json')
        with open(path, 'w', encoding='utf-8') as handle:
            json.dump({'schema': 'cross-stage-budget-config-v1', 'project_root': self.project, 'ledger_path': os.path.join(self.project, 'l.sqlite'),
                       'reserve_free_bytes': 4_000_000_000_000, 'endpoint': {'kind': 'tcp', 'host': '127.0.0.1', 'port': 1},
                       'budgets': {'scenes': {'cap_bytes': 900_000_000_000, 'fixed_overhead_bytes': 0}, 'wayformer_h5': {'cap_bytes': 2_250_000_000_000, 'fixed_overhead_bytes': 0},
                                   'autobot_h5': {'cap_bytes': 1_100_000_000_000, 'fixed_overhead_bytes': 0}, 'autobot_training': {'cap_bytes': CAP, 'fixed_overhead_bytes': 0}}}, handle)
        with self.assertRaises(LEDGER.ConfigRejected) as caught:
            LEDGER.LedgerConfig.load(__import__('pathlib').Path(path))
        self.assertIn('caps differ', str(caught.exception))

    def test_existing_database_refuses_a_changed_config(self):
        """Why migration is its own step: bound lines 316-318 bind the database to the config identity."""
        self.sched.close()
        budgets = {'autobot_training': LEDGER.Budget('autobot_training', CAP, 0), 'other': LEDGER.Budget('other', 1000, 0)}
        with self.assertRaises(LEDGER.ConfigRejected) as caught:
            scheduler(self.project, budgets=budgets)
        self.assertIn('different config', str(caught.exception))
        self.sched = scheduler(self.project)

    def test_undeployed_ledger_refuses_the_run(self):
        """Today's ledger has no such stage.  The entry is refused and nothing is created."""
        other = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(other.cleanup)
        project = os.path.realpath(other.name)
        old = scheduler(project, budgets={'autobot_h5': LEDGER.Budget('autobot_h5', 1_100_000_000_000, 0)})
        self.addCleanup(old.close)
        backend = el.TrainingLedgerBackend(rpc_for(old), 'x', os.path.join(project, 'x'), 1000)
        with self.assertRaises(eb.LedgerNotClosed):
            backend.open_run()
        self.assertFalse(os.path.exists(os.path.join(project, 'x')))
        self.assertEqual(old.status()['reservations'], [])

    def test_wrong_cap_refused(self):
        other = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(other.cleanup)
        project = os.path.realpath(other.name)
        wrong = scheduler(project, budgets={'autobot_training': LEDGER.Budget('autobot_training', CAP + 1, 0)})
        self.addCleanup(wrong.close)
        with self.assertRaises(eb.LedgerNotClosed):
            el.TrainingLedgerBackend(rpc_for(wrong), 'x', os.path.join(project, 'x'), 1000).open_run()

    def test_shared_cap_is_billing_plus_open_reservations(self):
        """Bound lines 370-378: committed + ACTIVE + HELD + next <= cap.  Two reservations share 16 GiB; the third is a stop."""
        a = self.backend('a', 10 << 30)
        a.open_run()
        b = self.backend('b', 6 << 30)
        b.open_run()
        c = self.backend('c', 1 << 30)
        with self.assertRaises(eb.BudgetStop) as caught:
            c.open_run()
        self.assertIn('PROJECT_BUDGET_REJECTED', str(caught.exception))
        self.assertIsNone(c.token)
        self.assertFalse(os.path.exists(c.output_root))

    def test_commit_releases_only_the_unused_part(self):
        a = self.backend('a', 16 << 30)
        a.open_run()
        os.makedirs(a.output_root)
        with open(os.path.join(a.output_root, 'x'), 'wb') as handle:
            handle.write(b'x' * 100_000)
        a.authorize(a.used_allocated_bytes(), 0)
        a.settle_success('f' * 64)
        stage = self.sched.status()['stages'][el.STAGE_NAME]
        self.assertEqual(stage['reserved_bytes'], 0)
        self.assertEqual(stage['committed_bytes'], eb.tree_allocated_bytes(a.output_root))
        self.backend('b', CAP - stage['committed_bytes']).open_run()
        with self.assertRaises(eb.BudgetStop):
            self.backend('c', 1).open_run()

    def test_authorize_past_reservation_is_a_stop_not_an_extension(self):
        a = self.backend('a', 1000)
        a.open_run()
        with self.assertRaises(eb.BudgetStop) as caught:
            a.authorize(500, 501)
        self.assertIn('EXTENSION_REQUIRED', str(caught.exception))
        self.assertEqual(self.sched.status()['reservations'][0]['reserved_bytes'], 1000)

    def test_shrinking_count_refused_by_ledger_and_guarded_by_backend(self):
        """Bound line 436.  The backend's high-water mark keeps a filesystem's released blocks from turning into a false stop."""
        a = self.backend('a', 1 << 30)
        a.open_run()
        a.authorize(1000, 0)
        with self.assertRaises(eb.BudgetStop):
            a.authorize(999, 0)
        a.high_water = 5000
        self.assertEqual(a.used_allocated_bytes(), 5000)

    def test_disk_gate_counts_other_stages(self):
        """Bound lines 361-365: unwritten reservations of all stages meet at the 4 TB gate.  This is the coupling with H5."""
        other = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(other.cleanup)
        project = os.path.realpath(other.name)
        budgets = {'autobot_training': LEDGER.Budget('autobot_training', CAP, 0), 'autobot_h5': LEDGER.Budget('autobot_h5', 1_100_000_000_000, 0)}
        sched = scheduler(project, free=4_000_000_000_000 + 2000, budgets=budgets)
        self.addCleanup(sched.close)
        sched.reserve(task_id='h5', stage='autobot_h5', component='c', output_root=os.path.join(project, 'h5'), bytes_requested=1500)
        backend = el.TrainingLedgerBackend(rpc_for(sched), 'a', os.path.join(project, 'a'), 1000)
        with self.assertRaises(eb.BudgetStop) as caught:
            backend.open_run()
        self.assertIn('DISK_GATE_REJECTED', str(caught.exception))

    def test_commit_measure_equals_ledger_tree_state(self):
        """Directories count on both sides, so a later close_held cannot find more than the entry measured."""
        a = self.backend('a', 1 << 30)
        a.open_run()
        os.makedirs(os.path.join(a.output_root, 'runs', 'r'))
        with open(os.path.join(a.output_root, 'runs', 'r', 'x'), 'wb') as handle:
            handle.write(b'x' * 12345)
        ledger_view = LEDGER._tree_state(__import__('pathlib').Path(a.output_root))['actual_allocated_bytes']
        self.assertEqual(eb.tree_allocated_bytes(a.output_root), ledger_view)

    def test_tree_measure_counts_directories_on_any_platform(self):
        """Windows reports 0 bytes for a directory, so count the calls: the root, one directory and one file."""
        from unittest import mock
        root = os.path.join(self.project, 'tree')
        os.makedirs(os.path.join(root, 'sub'))
        with open(os.path.join(root, 'sub', 'x'), 'wb') as handle:
            handle.write(b'x')
        with mock.patch.object(eb, '_allocated', return_value=1):
            self.assertEqual(eb.tree_allocated_bytes(root), 3)

    def test_symlink_in_root_stops(self):
        if os.name != 'posix':
            self.skipTest('symlink creation needs POSIX here')
        a = self.backend('a', 1 << 30)
        a.open_run()
        os.makedirs(a.output_root)
        os.symlink('/tmp', os.path.join(a.output_root, 'link'))
        with self.assertRaises(eb.BudgetStop):
            a.used_allocated_bytes()

    def test_no_reopen_after_commit_or_close(self):
        """A settled reservation takes no more writes; the identity and the path cannot be used twice."""
        a = self.backend('a', 1 << 30)
        a.open_run()
        os.makedirs(a.output_root)
        a.settle_success()
        with self.assertRaises(eb.BudgetStop) as caught:
            a.authorize(a.used_allocated_bytes(), 1)
        self.assertIn('not ACTIVE', str(caught.exception))
        again = self.backend('a', 1 << 30)
        with self.assertRaises(eb.BudgetStop):
            again.open_run()

    def test_same_identity_new_root_refused(self):
        a = self.backend('a', 1000)
        a.open_run()
        twin = el.TrainingLedgerBackend(self.rpc, 'a', os.path.join(self.project, 'other'), 1000)
        with self.assertRaises(Exception):
            twin.open_run()
        self.assertIsNone(twin.token)

    def test_failure_lifecycle_hold_then_close_after_exit(self):
        """Stage (b) of the plan: hold from inside, close_held from outside with exit proof; no file changes; root stays billed."""
        a = self.backend('a', 1 << 30)
        a.open_run()
        os.makedirs(a.output_root)
        with open(os.path.join(a.output_root, 'x.part'), 'wb') as handle:
            handle.write(b'x' * 5000)
        self.assertEqual(a.settle_failure('injected')['state'], 'HELD')
        stage = self.sched.status()['stages'][el.STAGE_NAME]
        self.assertEqual(stage['reserved_bytes'], 1 << 30, 'HELD keeps the whole reservation counted')
        with self.assertRaises(LEDGER.StateRejected):
            self.sched.authorize_write(token=a.token, actual_written_bytes=5000, next_write_bytes=0)
        closed = self.sched.close_held(token=a.token, expected_task_id=a.task_id, expected_output_root=a.output_root, worker_pid=999999, worker_start_ticks=1)
        self.assertEqual(closed['state'], 'CLOSED_RESIDUAL')
        self.assertFalse(closed['files_modified_or_deleted'])
        stage = self.sched.status()['stages'][el.STAGE_NAME]
        self.assertEqual(stage['reserved_bytes'], 0)
        self.assertEqual(stage['committed_bytes'], eb.tree_allocated_bytes(a.output_root))
        self.assertTrue(os.path.exists(os.path.join(a.output_root, 'x.part')), 'failure leftovers are kept and billed')

    def test_close_held_refuses_live_reference(self):
        other = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(other.cleanup)
        project = os.path.realpath(other.name)
        sched = scheduler(project, process_refs=lambda root, ignore: [{'pid': 1, 'reasons': ['cwd']}])
        self.addCleanup(sched.close)
        backend = el.TrainingLedgerBackend(rpc_for(sched), 'a', os.path.join(project, 'a'), 1 << 20)
        backend.open_run()
        os.makedirs(backend.output_root)
        backend.settle_failure('x')
        with self.assertRaises(LEDGER.StateRejected):
            sched.close_held(token=backend.token, expected_task_id=backend.task_id, expected_output_root=backend.output_root, worker_pid=999999, worker_start_ticks=1)
        self.assertEqual(sched.status()['reservations'][0]['state'], 'HELD')

    def test_hold_refuses_count_above_reservation_known_gap(self):
        """Bound line 480: a run past its reservation cannot even hold.  The guard's gates are what keep it from getting here."""
        a = self.backend('a', 100)
        a.open_run()
        os.makedirs(a.output_root)
        with open(os.path.join(a.output_root, 'x'), 'wb') as handle:
            handle.write(b'x' * 8192)
        with self.assertRaises(eb.BudgetStop):
            a.settle_failure('over')

    def test_parent_state_settled_only(self):
        a = self.backend('a', 1 << 20)
        a.open_run()
        os.makedirs(a.output_root)
        with self.assertRaises(eb.BudgetStop):
            el.parent_state(self.sched.status(), a.output_root)
        a.settle_failure('x')
        with self.assertRaises(eb.BudgetStop):
            el.parent_state(self.sched.status(), a.output_root)
        self.sched.close_held(token=a.token, expected_task_id=a.task_id, expected_output_root=a.output_root, worker_pid=999999, worker_start_ticks=1)
        self.assertEqual(el.parent_state(self.sched.status(), a.output_root), 'CLOSED_RESIDUAL')
        with self.assertRaises(eb.BudgetStop):
            el.parent_state(self.sched.status(), os.path.join(self.project, 'unknown'))


class WorkerIdentityTests(Base):
    def spy(self):
        calls = []

        def call(op, **payload):
            calls.append(op)
            return self.rpc(op, **payload)
        return call, calls

    def test_identity_read_before_reserve(self):
        rpc, calls = self.spy()
        seen = []

        def reader():
            seen.append(list(calls))
            return fixture_identity()

        opened = el.TrainingLedgerBackend(rpc, 'a', os.path.join(self.project, 'a'), 1000, identity_reader=reader).open_run()
        self.assertEqual(seen, [[]], 'before any ledger call')
        self.assertIn('reserve', calls)
        self.assertEqual((opened['worker_boot_id'], opened['worker_pid_namespace'], opened['worker_start_ticks']), (FIXTURE_BOOT, FIXTURE_NS, 1234))
        self.assertEqual(opened['worker_pid'], os.getpid())
        self.assertTrue(opened['token'])

    def test_unreadable_identity_stops_before_reserve(self):
        def reader():
            raise el.IdentityUnavailable('injected')

        backend = el.TrainingLedgerBackend(self.rpc, 'a', os.path.join(self.project, 'a'), 1000, identity_reader=reader)
        with self.assertRaises(el.IdentityUnavailable):
            backend.open_run()
        self.assertEqual(self.sched.status()['reservations'], [])
        self.assertIsNone(backend.token)

    def proc(self, boot='11111111-2222-3333-4444-555555555555', stat=True):
        root = os.path.join(self.project, 'proc')
        os.makedirs(os.path.join(root, 'sys', 'kernel', 'random'))
        os.makedirs(os.path.join(root, str(os.getpid())))
        if boot is not None:
            with open(os.path.join(root, 'sys', 'kernel', 'random', 'boot_id'), 'w', encoding='utf-8') as handle:
                handle.write(boot + '\n')
        if stat:
            with open(os.path.join(root, str(os.getpid()), 'stat'), 'w', encoding='utf-8') as handle:
                handle.write('1 (x) S %s 77 0\n' % ' '.join(['0'] * 18))
        return root

    def link(self, value=FIXTURE_NS):
        """The namespace is a symlink under /proc, which this fixture directory cannot have on Windows; everything else is real file reads."""
        return mock.patch.object(el.os, 'readlink', side_effect=value if isinstance(value, Exception) else None, return_value=value)

    def test_reader_passes_on_a_complete_fixture(self):
        with self.link():
            got = REAL_READ_WORKER_IDENTITY(self.proc())
        self.assertEqual((got['worker_start_ticks'], got['worker_boot_id'], got['worker_pid_namespace']), (77, FIXTURE_BOOT, FIXTURE_NS))

    def test_reader_stops_on_each_unreadable_part(self):
        for kwargs, link in (({'stat': False}, FIXTURE_NS), ({'boot': None}, FIXTURE_NS), ({}, PermissionError('denied')), ({}, OSError('gone'))):
            root = self.proc(**kwargs)
            with self.link(link), self.assertRaises(el.IdentityUnavailable):
                REAL_READ_WORKER_IDENTITY(root)
            shutil.rmtree(root)

    def test_reader_refuses_malformed_boot_id(self):
        root = self.proc(boot='not-a-boot-id')
        with self.link(), self.assertRaises(el.IdentityUnavailable):
            el.read_namespace_identity(root)

    def test_reader_refuses_malformed_namespace(self):
        root = self.proc()
        with self.link('net:[1]'), self.assertRaises(el.IdentityUnavailable):
            el.read_namespace_identity(root)

    @unittest.skipUnless(os.name == 'posix' and os.path.isdir('/proc/self/ns'), 'real /proc only')
    def test_reader_reads_this_process_for_real(self):
        got = REAL_READ_WORKER_IDENTITY()
        self.assertEqual(got['worker_pid'], os.getpid())
        self.assertRegex(got['worker_pid_namespace'], r'^pid:\[\d+\]$')
        with open('/proc/sys/kernel/random/boot_id', encoding='utf-8') as handle:
            self.assertEqual(got['worker_boot_id'], handle.read().strip())


class ApplicationTests(Base):
    def test_application_shared_cap(self):
        """Each run fits alone, the list does not: refused before any reservation.  16 GiB is never granted per run."""
        app = self.app([('a', 10 << 30), ('b', 10 << 30)])
        with self.assertRaises(eb.BudgetStop) as caught:
            self.backend('a', 10 << 30, app).open_run()
        self.assertIn('shared cap', str(caught.exception))
        self.assertEqual(self.sched.status()['reservations'], [])

    def test_application_exactly_at_cap_passes(self):
        app = self.app([('a', 10 << 30), ('b', 6 << 30)])
        opened = self.backend('a', 10 << 30, app).open_run()
        self.assertEqual(opened['application_arithmetic']['total_bytes'], CAP)
        self.assertEqual(self.backend('b', 6 << 30, app).open_run()['application_arithmetic']['total_bytes'], CAP)

    def test_earlier_billing_counts(self):
        a = self.backend('a', 8 << 30, self.app([('a', 8 << 30), ('b', 8 << 30)]))
        a.open_run()
        os.makedirs(a.output_root)
        with open(os.path.join(a.output_root, 'x'), 'wb') as handle:
            handle.write(b'x' * 8192)
        a.settle_success()
        used = eb.tree_allocated_bytes(a.output_root)
        grew = self.app([('a', 8 << 30), ('b', CAP)])
        with self.assertRaises(eb.BudgetStop):
            self.backend('b', CAP, grew).open_run()
        fits = self.app([('a', 8 << 30), ('b', CAP - used)])
        self.assertEqual(self.backend('b', CAP - used, fits).open_run()['application_arithmetic']['total_bytes'], CAP)

    def test_application_identity_refused(self):
        with self.assertRaises(eb.BudgetStop):
            self.backend('zzz', 1000, self.app([('a', 1000)])).open_run()

    def test_application_reservation_or_root_mismatch_refused(self):
        app = self.app([('a', 1000)])
        with self.assertRaises(eb.BudgetStop):
            self.backend('a', 2000, app).open_run()
        wrong = el.TrainingLedgerBackend(self.rpc, 'a', os.path.join(self.project, 'elsewhere'), 1000, app)
        with self.assertRaises(eb.BudgetStop):
            wrong.open_run()

    def test_application_duplicates_refused(self):
        rows = self.app([('a', 1000), ('a', 1000)])
        with self.assertRaises(eb.BudgetStop):
            self.backend('a', 1000, rows).open_run()

    def test_application_other_stage_refused(self):
        app = dict(self.app([('a', 1000)]), stage_name='autobot_h5')
        with self.assertRaises(eb.BudgetStop):
            self.backend('a', 1000, app).open_run()

    def test_existing_root_refused_before_reserving(self):
        os.makedirs(os.path.join(self.project, 'a'))
        with self.assertRaises(eb.BudgetStop):
            self.backend('a', 1000).open_run()
        self.assertEqual(self.sched.status()['reservations'], [])


class GuardOnLedgerTests(Base):
    def guard(self, backend, reservation=1 << 30, limit=1 << 20):
        guard = eb.BudgetGuard(eb.BudgetLimits(reservation, limit, 1 << 22, 0, 1 << 22, 1 << 22), backend, os.path.join(backend.output_root, 'budget_log.jsonl'))
        files = eb.ControlledFiles(backend.output_root, guard)
        guard.open(files)
        files.make_root()
        return guard, files

    def test_every_output_is_inside_an_authorized_amount(self):
        """Plan item (a): the ledger's last authorization always covers what is on disk, including the log rows themselves."""
        backend = self.backend('a')
        guard, files = self.guard(backend)
        for i in range(50):
            files.append_row(os.path.join(backend.output_root, 'log.jsonl'), {'i': i, 'pad': 'x' * 500})
        guard.before_save(1)
        row = self.sched.status()['reservations'][0]
        self.assertLessEqual(row['actual_written_bytes'], backend.used_allocated_bytes())
        self.assertLessEqual(backend.used_allocated_bytes(), row['reserved_bytes'])

    def test_guard_sees_global_floor_and_task_remaining_both(self):
        other = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(other.cleanup)
        project = os.path.realpath(other.name)
        sched = scheduler(project, free=4_000_000_000_000 + (1 << 23))
        self.addCleanup(sched.close)
        backend = el.TrainingLedgerBackend(rpc_for(sched), 'a', os.path.join(project, 'a'), 1 << 20)
        with self.assertRaises(eb.BudgetStop):
            backend.open_run() and None
            guard = eb.BudgetGuard(eb.BudgetLimits(1 << 20, 1 << 22, 1 << 10, 0, 0, 0), backend)
            guard.before_save(1)
        self.assertTrue(sched.status()['reservations'])

    def test_full_lifecycle_commits_tree_measure(self):
        backend = self.backend('a')
        guard, files = self.guard(backend)
        guard.before_save(1)
        part = os.path.join(backend.output_root, 'e1.part')
        with eb.BoundedWriter(part, 1 << 20, guard.recheck_during_write, recheck_every_bytes=1024) as writer:
            writer.write(b'x' * 4096)
        os.rename(part, part[:-5])
        guard.after_save(part[:-5], 1, 'a' * 64)
        result = backend.settle_success('b' * 64)
        self.assertEqual(result['committed_bytes'], eb.tree_allocated_bytes(backend.output_root))

    def test_socket_rpc_wire_form_against_bound_handler(self):
        """The real handler class of the bound file, on loopback: one JSON line per connection, errors mapped to a stop."""
        server = LEDGER._TCPServer(('127.0.0.1', 0), LEDGER._RPCHandler)
        other = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(other.cleanup)
        project = os.path.realpath(other.name)
        sched = scheduler(project)
        sched.db.close()
        import sqlite3
        sched.db = sqlite3.connect(sched.config.ledger_path, isolation_level=None, check_same_thread=False)
        sched.db.row_factory = sqlite3.Row
        server.scheduler = sched
        thread = threading.Thread(target=server.serve_forever, kwargs={'poll_interval': 0.05}, daemon=True)
        thread.start()
        self.addCleanup(sched.close)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        rpc = el.SocketRpc({'kind': 'tcp', 'host': '127.0.0.1', 'port': server.server_address[1]})
        backend = el.TrainingLedgerBackend(rpc, 'a', os.path.join(project, 'a'), 1000)
        self.assertTrue(backend.open_run()['token'])
        with self.assertRaises(eb.BudgetStop):
            backend.authorize(600, 600)
        self.assertEqual(rpc('status')['stages'][el.STAGE_NAME]['reserved_bytes'], 1000)


if __name__ == '__main__':
    unittest.main()
