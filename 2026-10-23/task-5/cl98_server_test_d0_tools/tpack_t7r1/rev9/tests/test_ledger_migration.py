"""CL94 rev1 item 1: L2 on fixture databases built by the BOUND ledger code.  No real ledger is touched.  No numpy, so it also runs in WSL.

The new-config side builds the frozen config object directly, standing in for L1 and L3, which are not implemented here."""
import ast
import json
import os
import sqlite3
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

import test_ledger_contract as lt
from test_ledger_contract import CAP, LEDGER, PLENTY

import entry_budget as eb  # noqa: E402
import entry_ledger as el  # noqa: E402
import ledger_migration_l2 as mig  # noqa: E402

OLD = {'scenes': 900_000_000_000, 'wayformer_h5': 2_250_000_000_000, 'autobot_h5': 1_100_000_000_000}
BINDINGS = {'ledger_code_sha256': 'a' * 64, 'old_config_sha256': 'b' * 64, 'new_config_sha256': 'c' * 64}


def budgets(extra=None):
    out = {k: LEDGER.Budget(k, v, 0) for k, v in OLD.items()}
    out.update(extra or {})
    return out


NEW = {'autobot_training': LEDGER.Budget('autobot_training', CAP, 0)}


def config(project, table):
    root = Path(project).resolve()
    return LEDGER.LedgerConfig(project_root=root, ledger_path=root / 'ledger.sqlite', reserve_free_bytes=4_000_000_000_000, budgets=table,
                               legacy_committed=(), endpoint={'kind': 'tcp', 'host': '127.0.0.1', 'port': 1},
                               allocation_quantum_bytes=4096, per_artifact_allocation_margin_bytes=65536)


def identity(project, table):
    return LEDGER.LedgerScheduler._config_identity(types.SimpleNamespace(config=config(project, table)))


def open_ledger(project, table):
    return LEDGER.LedgerScheduler(config(project, table), disk_free=lambda p: PLENTY, process_refs=lambda r, i: [], sleeper=lambda s: None)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94m')
        self.addCleanup(self.tmp.cleanup)  # last, after each test's own ledger connection has closed
        self.project = os.path.realpath(self.tmp.name)
        self.db = os.path.join(self.project, 'ledger.sqlite')
        old = open_ledger(self.project, budgets())
        made = old.reserve(task_id='old-held', stage='autobot_h5', component='c', output_root=os.path.join(self.project, 'held'), bytes_requested=70_000)
        self.held_token = made['token']
        old.authorize_write(token=self.held_token, actual_written_bytes=1000, next_write_bytes=0)
        old.hold(token=self.held_token, actual_written_bytes=1234, reason='fixture standing in for an old HELD')
        done = old.reserve(task_id='old-done', stage='autobot_h5', component='c', output_root=os.path.join(self.project, 'done'), bytes_requested=5000)
        old.commit(token=done['token'], actual_allocated_bytes=4000, artifact_path=os.path.join(self.project, 'done'))
        self.h5_before = old.status()['stages']['autobot_h5']
        old.close()
        self.old_id = identity(self.project, budgets())
        self.new_id = identity(self.project, budgets(NEW))

    def snap(self):
        conn = sqlite3.connect(self.db)
        try:
            return mig.logical_snapshot(conn)
        finally:
            conn.close()

    def migrate(self, **over):
        args = dict(expected_old_config_json=self.old_id, new_config_json=self.new_id, fixed_overhead_bytes=0, bindings=BINDINGS)
        args.update(over)
        return mig.migrate(self.db, **args)

    def execute(self, sql, *params):
        conn = sqlite3.connect(self.db)
        try:
            conn.execute(sql, params)
            conn.commit()
        finally:
            conn.close()


class MigrationTests(Base):
    def test_held_migrates_field_by_field_and_diff_has_two_changes(self):
        before = self.snap()
        result = self.migrate()
        after = self.snap()
        for table in ('reservations', 'artifacts', 'events'):
            self.assertEqual(before['tables'][table], after['tables'][table], table)
        key = mig._canonical([self.held_token])
        self.assertEqual(after['tables']['reservations'][key]['state'], 'HELD')
        self.assertEqual(after['tables']['reservations'][key], before['tables']['reservations'][key])
        for stage in OLD:
            key = mig._canonical([stage])
            self.assertEqual(before['tables']['budgets'][key], after['tables']['budgets'][key])
        diff = result['diff']
        self.assertEqual([(r['table'], r['row']['stage']) for r in diff['added']], [('budgets', 'autobot_training')])
        self.assertEqual([(r['table'], r['key'], r['fields']) for r in diff['changed']], [('metadata', '["config_json"]', ['value'])])
        self.assertEqual(diff['removed'], [])
        self.assertFalse(diff['schema_changed'])
        self.assertEqual(result['held_rows'], [self.held_token])
        self.assertEqual(result['before_sha256'], mig.snapshot_sha256(before))
        self.assertEqual(result['after_sha256'], mig.snapshot_sha256(after))
        self.assertEqual(result['bindings'], BINDINGS)
        json.dumps(result)

    def test_reopen_new_config_held_billed_under_original_stage(self):
        self.migrate()
        new = open_ledger(self.project, budgets(NEW))
        self.addCleanup(new.close)
        status = new.status()
        self.assertEqual(status['stages']['autobot_h5'], self.h5_before)
        self.assertEqual(status['stages']['autobot_h5']['reserved_bytes'], 70_000)
        self.assertEqual(status['stages']['autobot_training']['cap_bytes'], CAP)
        self.assertEqual(status['stages']['autobot_training']['reserved_bytes'], 0)
        row = [r for r in status['reservations'] if r['token'] == self.held_token][0]
        self.assertEqual((row['state'], row['stage'], row['reserved_bytes'], row['actual_written_bytes']), ('HELD', 'autobot_h5', 70_000, 1234))
        self.assertEqual(status['inflight_unwritten_bytes'], 70_000 - 1234, 'the old HELD still counts at the disk gate')

    def test_new_stage_shares_16_gib_after_migration(self):
        self.migrate()
        new = open_ledger(self.project, budgets(NEW))
        self.addCleanup(new.close)
        rpc = lt.rpc_for(new)
        el.TrainingLedgerBackend(rpc, 'a', os.path.join(self.project, 'a'), 10 << 30).open_run()
        el.TrainingLedgerBackend(rpc, 'b', os.path.join(self.project, 'b'), 6 << 30).open_run()
        with self.assertRaises(eb.BudgetStop) as caught:
            el.TrainingLedgerBackend(rpc, 'c', os.path.join(self.project, 'c'), 1).open_run()
        self.assertIn('PROJECT_BUDGET_REJECTED', str(caught.exception))
        self.assertEqual(new.status()['stages']['autobot_h5'], self.h5_before, 'the old stage is not affected')

    def test_old_config_refuses_migrated_database(self):
        self.migrate()
        with self.assertRaises(LEDGER.ConfigRejected) as caught:
            open_ledger(self.project, budgets())
        self.assertIn('different config', str(caught.exception))

    def test_old_held_can_still_be_closed_later_by_its_own_approval(self):
        """Migration neither does this nor stops it: the existing interface still applies under the new config."""
        self.migrate()
        new = open_ledger(self.project, budgets(NEW))
        self.addCleanup(new.close)
        self.assertEqual([r['state'] for r in new.status()['reservations'] if r['token'] == self.held_token], ['HELD'])
        os.makedirs(os.path.join(self.project, 'held'))
        closed = new.close_held(token=self.held_token, expected_task_id='old-held', expected_output_root=os.path.join(self.project, 'held'),
                                worker_pid=999999, worker_start_ticks=1)
        self.assertEqual(closed['state'], 'CLOSED_RESIDUAL')


class RefusalTests(Base):
    def unchanged(self, before):
        self.assertEqual(self.snap(), before)

    def refused(self, text, **over):
        before = self.snap()
        with self.assertRaises(mig.MigrationRefused) as caught:
            self.migrate(**over)
        self.assertIn(text, str(caught.exception))
        self.unchanged(before)

    def test_active_reservation_refuses(self):
        old = open_ledger(self.project, budgets())
        old.reserve(task_id='live', stage='autobot_h5', component='c', output_root=os.path.join(self.project, 'live'), bytes_requested=100)
        old.close()
        self.refused('ACTIVE reservations exist')

    def test_held_alone_does_not_refuse(self):
        self.assertEqual(self.migrate()['held_rows'], [self.held_token])

    def test_failure_inside_the_transaction_leaves_no_half_state(self):
        before = self.snap()
        for point in ('insert', 'update'):
            with self.assertRaises(RuntimeError):
                self.migrate(fail_after=point)
            self.unchanged(before)
        old = open_ledger(self.project, budgets())  # the old code still opens it, so nothing is half done
        old.close()
        self.assertEqual(self.migrate()['held_rows'], [self.held_token])

    def test_concurrent_writer_refuses(self):
        before = self.snap()
        writer = sqlite3.connect(self.db, isolation_level=None)
        self.addCleanup(writer.close)
        writer.execute('BEGIN IMMEDIATE')
        with self.assertRaises(sqlite3.OperationalError):
            self.migrate()
        writer.execute('ROLLBACK')
        self.unchanged(before)

    def test_wrong_current_config_refuses(self):
        self.refused('not the expected one', expected_old_config_json=self.new_id)

    def test_second_migration_refuses(self):
        self.migrate()
        with self.assertRaises(mig.MigrationRefused):
            self.migrate(expected_old_config_json=self.new_id)

    def test_new_identity_changing_more_than_the_stage_refuses(self):
        changed = json.loads(self.new_id)
        changed['project_root'] = '/elsewhere'
        self.refused('more than budgets', new_config_json=mig._canonical(changed))
        changed = json.loads(self.new_id)
        changed['budgets']['autobot_h5']['cap_bytes'] += 1
        self.refused('existing stage', new_config_json=mig._canonical(changed))
        changed = json.loads(self.new_id)
        changed['budgets']['autobot_training']['cap_bytes'] += 1
        self.refused('ruled cap', new_config_json=mig._canonical(changed))

    def test_fixed_overhead_must_be_explicit_and_match(self):
        self.refused('fixed overhead must be explicit', fixed_overhead_bytes=None)
        self.refused('fixed overhead asked for', fixed_overhead_bytes=4096)

    def test_bindings_required_before_migrating(self):
        self.refused('binding', bindings={'ledger_code_sha256': 'a' * 64})

    def test_diff_flags_anything_beyond_the_two_changes(self):
        before = self.snap()
        self.execute('UPDATE reservations SET actual_written_bytes=actual_written_bytes+1 WHERE token=?', self.held_token)
        problems = mig.diff_problems(mig.logical_diff(before, self.snap()))
        self.assertTrue(any('reservations' in p and 'actual_written_bytes' in p for p in problems), problems)
        before = self.snap()
        self.execute("INSERT INTO events(unix_ns,kind,payload_json) VALUES(1,'x','{}')")
        self.assertTrue(any('row added: events' in p for p in mig.diff_problems(mig.logical_diff(before, self.snap()))))
        before = self.snap()
        self.execute("DELETE FROM artifacts")
        self.assertTrue(any('row removed: artifacts' in p for p in mig.diff_problems(mig.logical_diff(before, self.snap()))))

    def test_tool_releases_closes_and_deletes_nothing(self):
        tree = ast.parse(open(mig.__file__, encoding='utf-8').read())
        sql = [n.value.upper() for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
        statements = [s for s in sql if s.startswith(('INSERT ', 'UPDATE ', 'DELETE ', 'DROP ', 'ALTER ', 'REPLACE '))]
        self.assertEqual(sorted(set(statements)), ['DELETE FROM BUDGETS WHERE STAGE=? AND CAP_BYTES=?', 'INSERT INTO BUDGETS VALUES(?,?,?)',
                                                   "UPDATE METADATA SET VALUE=? WHERE KEY='CONFIG_JSON'"], 'the delete only undoes the registered row, in restore')
        self.assertNotIn('RESERVATIONS', ' '.join(statements))
        names = [n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)]
        for word in ('remove', 'unlink', 'rmtree', 'close_held', 'hold', 'commit'):
            self.assertNotIn(word, names)
        self.assertFalse(hasattr(mig, 'main'), 'a library: server steps belong to a D0 request')


class RestoreTests(Base):
    def setUp(self):
        super().setUp()
        self.saved = os.path.join(self.project, 'saved.sqlite')
        mig.backup(self.db, self.saved)

    def test_backup_refuses_to_overwrite(self):
        with self.assertRaises(mig.MigrationRefused):
            mig.backup(self.db, self.saved)

    def restore(self, **over):
        args = dict(registered_new_config_json=self.new_id, fixed_overhead_bytes=0, service_stopped=True)
        args.update(over)
        return mig.restore_from_backup(self.db, self.saved, **args)

    def saved_snapshot(self):
        conn = sqlite3.connect(self.saved)
        try:
            return mig.logical_snapshot(conn)
        finally:
            conn.close()

    def test_restore_returns_to_backup_when_only_the_migration_differs(self):
        self.migrate()
        self.assertEqual(len(self.restore()['added']), 1)
        self.assertEqual(self.snap(), self.saved_snapshot())
        open_ledger(self.project, budgets()).close()  # the old code opens it again

    def test_restore_is_a_no_op_when_nothing_differs(self):
        self.assertEqual(mig.diff_problems(self.restore()), [])
        self.assertEqual(self.snap(), self.saved_snapshot())

    def blocked(self, **over):
        before = self.snap()
        with self.assertRaises(mig.MigrationRefused):
            self.restore(**over)
        self.assertEqual(self.snap(), before, 'a refused restore changes nothing')

    def test_restore_refused_after_held_changed(self):
        self.migrate()
        new = open_ledger(self.project, budgets(NEW))
        os.makedirs(os.path.join(self.project, 'held'))
        new.close_held(token=self.held_token, expected_task_id='old-held', expected_output_root=os.path.join(self.project, 'held'), worker_pid=999999, worker_start_ticks=1)
        new.close()
        self.blocked()

    def test_restore_refused_after_training_reservation(self):
        self.migrate()
        new = open_ledger(self.project, budgets(NEW))
        new.reserve(task_id='t', stage='autobot_training', component='c', output_root=os.path.join(self.project, 't'), bytes_requested=100)
        new.close()
        self.blocked()

    def test_restore_refused_on_billing_change(self):
        self.migrate()
        self.execute('UPDATE artifacts SET actual_allocated_bytes=actual_allocated_bytes+1')
        self.blocked()

    def test_restore_refused_on_identity_other_than_registered(self):
        self.migrate()
        self.blocked(registered_new_config_json=self.old_id)
        self.blocked(fixed_overhead_bytes=4096)

    def test_restore_needs_service_stopped_stated(self):
        self.migrate()
        self.blocked(service_stopped=None)

    def test_writes_stay_shut_between_check_and_repair(self):
        """Not compared and then let go: a writer arriving right after the check finds the database locked."""
        self.migrate()
        results = []

        def writer():
            conn = sqlite3.connect(self.db, timeout=0, isolation_level=None)
            try:
                conn.execute('BEGIN IMMEDIATE')
                results.append('got in')
                conn.execute('ROLLBACK')
            except sqlite3.OperationalError as exc:
                results.append(str(exc))
            finally:
                conn.close()

        self.restore(after_check=writer)
        self.assertEqual(results, ['database is locked'])

    def test_restore_needs_no_gap_for_existing_writer(self):
        self.migrate()
        writer = sqlite3.connect(self.db, isolation_level=None)
        self.addCleanup(writer.close)
        writer.execute('BEGIN IMMEDIATE')
        with self.assertRaises(sqlite3.OperationalError):
            self.restore()
        writer.execute('ROLLBACK')

    def test_failed_repair_rolls_back(self):
        self.migrate()
        before = self.snap()
        with self.assertRaises(RuntimeError):
            self.restore(after_check=lambda: (_ for _ in ()).throw(RuntimeError('injected')))
        self.assertEqual(self.snap(), before)

    def test_mismatch_after_the_undo_rolls_the_undo_back(self):
        self.migrate()
        before = self.snap()
        real = mig.logical_diff
        calls = []

        def second_differs(a, b):
            calls.append(1)
            result = real(a, b)
            return dict(result, changed=['injected']) if len(calls) == 2 else result

        with mock.patch.object(mig, 'logical_diff', second_differs), self.assertRaises(mig.MigrationRefused):
            self.restore()
        self.assertEqual(self.snap(), before, 'the delete and update inside it are gone')

    def test_backup_file_never_changed(self):
        self.migrate()
        with open(self.saved, 'rb') as handle:
            data = handle.read()
        self.restore()
        with open(self.saved, 'rb') as handle:
            self.assertEqual(handle.read(), data)


if __name__ == '__main__':
    unittest.main()
