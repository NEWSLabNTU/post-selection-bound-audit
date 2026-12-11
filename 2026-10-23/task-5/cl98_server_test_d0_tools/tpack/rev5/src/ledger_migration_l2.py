#!/usr/bin/env python3
"""CL v0.94 rev1: the logic of migration step L2, as a library exercised on fixture databases.  No command line and no server step:
the statements, backup path and server procedure belong to a future D0 request.

The change is exactly two things in one transaction: one new row in `budgets`, and the current `config_json` in `metadata`.  Budgets,
reservations, artifacts, events and every other row stay as they were, an existing HELD included, field by field.  Nothing is
released, closed or deleted.  Invariance is judged on logical records; the SQLite file's bytes may differ.

What this code can check: no ACTIVE reservation, the expected current config, the shape of the change, and no concurrent writer while
its exclusive transaction runs.  What it cannot check: that the ledger service and its write clients are stopped.  The caller must
establish that first."""
import hashlib
import json
import os
import sqlite3

STAGE_NAME = 'autobot_training'
STAGE_CAP_BYTES = 17_179_869_184
TABLES = {'metadata': ('key',), 'budgets': ('stage',), 'reservations': ('token',), 'artifacts': ('artifact_id',), 'events': ('sequence',)}


class MigrationRefused(RuntimeError):
    pass


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def logical_snapshot(conn):
    """Every row of every ledger table plus the schema text, as plain data.  An unknown table is an error, not a skip."""
    conn.row_factory = sqlite3.Row
    names = {r['name'] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")}
    if names != set(TABLES):
        raise MigrationRefused('tables %s differ from the ledger schema' % sorted(names))
    snapshot = {'schema': sorted(r['sql'] for r in conn.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL")), 'tables': {}}
    for table, key in TABLES.items():
        rows = {}
        for row in conn.execute('SELECT * FROM %s' % table):
            rows[_canonical([row[k] for k in key])] = dict(row)
        snapshot['tables'][table] = rows
    return snapshot


def snapshot_sha256(snapshot):
    return hashlib.sha256(_canonical(snapshot).encode('utf-8')).hexdigest()


def logical_diff(before, after):
    """{schema_changed, added, removed, changed}; each list holds (table, key, ...) as plain data."""
    diff = {'schema_changed': before['schema'] != after['schema'], 'added': [], 'removed': [], 'changed': []}
    for table in TABLES:
        old, new = before['tables'][table], after['tables'][table]
        for key in sorted(set(new) - set(old)):
            diff['added'].append({'table': table, 'key': key, 'row': new[key]})
        for key in sorted(set(old) - set(new)):
            diff['removed'].append({'table': table, 'key': key, 'row': old[key]})
        for key in sorted(set(old) & set(new)):
            if old[key] != new[key]:
                diff['changed'].append({'table': table, 'key': key, 'fields': sorted(f for f in old[key] if old[key][f] != new[key].get(f))})
    return diff


def diff_problems(diff, budget_row=None):
    """Anything beyond the two allowed changes.  Fewer than both is also a problem when budget_row asks for the whole change."""
    problems = []
    if diff['schema_changed']:
        problems.append('schema changed')
    for row in diff['removed']:
        problems.append('row removed: %s %s' % (row['table'], row['key']))
    for row in diff['added']:
        if row['table'] != 'budgets' or row['row'].get('stage') != STAGE_NAME:
            problems.append('row added: %s %s' % (row['table'], row['key']))
        elif budget_row is not None and row['row'] != budget_row:
            problems.append('budget row differs from the one asked for')
    for row in diff['changed']:
        if row['table'] != 'metadata' or row['key'] != _canonical(['config_json']):
            problems.append('row changed: %s %s %s' % (row['table'], row['key'], row['fields']))
    if budget_row is not None:
        if not any(r['table'] == 'budgets' for r in diff['added']):
            problems.append('budget row was not added')
        if not any(r['table'] == 'metadata' for r in diff['changed']):
            problems.append('config_json was not updated')
    return problems


def check_config_change(old_json, new_json, fixed_overhead_bytes):
    """The new identity may differ from the old only by the one new stage; the project root, floor and legacy list stay."""
    old, new = json.loads(old_json), json.loads(new_json)
    if {k: v for k, v in old.items() if k != 'budgets'} != {k: v for k, v in new.items() if k != 'budgets'}:
        raise MigrationRefused('the new config identity changes more than budgets')
    budgets = dict(new.get('budgets') or {})
    added = budgets.pop(STAGE_NAME, None)
    if budgets != old.get('budgets'):
        raise MigrationRefused('the new config identity changes an existing stage')
    if added != {'cap_bytes': STAGE_CAP_BYTES, 'fixed_overhead_bytes': fixed_overhead_bytes}:
        raise MigrationRefused('the new stage differs from the ruled cap or the fixed overhead asked for')


def migrate(db_path, expected_old_config_json, new_config_json, fixed_overhead_bytes, bindings, fail_after=None):
    """All or nothing.  `bindings` is what the caller records before: ledger code SHA and config SHA.  `fail_after` is a test hook.

    Returns {bindings, before_sha256, after_sha256, diff, held_rows}.  Any failure rolls back and leaves the logical records as before."""
    if type(fixed_overhead_bytes) is not int or fixed_overhead_bytes < 0 or fixed_overhead_bytes >= STAGE_CAP_BYTES:
        raise MigrationRefused('fixed overhead must be explicit, 0 <= fixed < cap')
    for name in ('ledger_code_sha256', 'old_config_sha256', 'new_config_sha256'):
        if not (bindings or {}).get(name):
            raise MigrationRefused('binding %s is required before migrating' % name)
    conn = sqlite3.connect(db_path, isolation_level=None, timeout=1)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute('PRAGMA foreign_keys=ON')
        conn.execute('BEGIN EXCLUSIVE')  # a writer that is still there shows up as a lock error here
        try:
            before = logical_snapshot(conn)
            metadata = before['tables']['metadata']
            current = metadata.get(_canonical(['config_json']), {}).get('value')
            if current != expected_old_config_json:
                raise MigrationRefused('current config identity is not the expected one')
            check_config_change(current, new_config_json, fixed_overhead_bytes)
            reservations = before['tables']['reservations'].values()
            active = sorted(r['task_id'] for r in reservations if r['state'] == 'ACTIVE')
            if active:
                raise MigrationRefused('ACTIVE reservations exist: %s' % active)
            if _canonical([STAGE_NAME]) in before['tables']['budgets']:
                raise MigrationRefused('stage %s is already in budgets' % STAGE_NAME)
            budget_row = {'stage': STAGE_NAME, 'cap_bytes': STAGE_CAP_BYTES, 'fixed_overhead_bytes': fixed_overhead_bytes}
            conn.execute('INSERT INTO budgets VALUES(?,?,?)', (STAGE_NAME, STAGE_CAP_BYTES, fixed_overhead_bytes))
            if fail_after == 'insert':
                raise RuntimeError('injected failure after the budget row')
            conn.execute("UPDATE metadata SET value=? WHERE key='config_json'", (new_config_json,))
            if fail_after == 'update':
                raise RuntimeError('injected failure after config_json')
            after = logical_snapshot(conn)
            diff = logical_diff(before, after)
            problems = diff_problems(diff, budget_row)
            if problems:
                raise MigrationRefused('; '.join(problems))
            conn.execute('COMMIT')
        except BaseException:
            conn.execute('ROLLBACK')
            raise
    finally:
        conn.close()
    return {'bindings': dict(bindings), 'before_sha256': snapshot_sha256(before), 'after_sha256': snapshot_sha256(after), 'diff': diff,
            'held_rows': sorted(r['token'] for r in reservations if r['state'] == 'HELD')}


def backup(db_path, backup_path):
    """A consistent copy to a new path, through SQLite's backup interface.  Refuses to overwrite."""
    if os.path.lexists(backup_path):
        raise MigrationRefused('backup path already exists')
    dest = sqlite3.connect(backup_path)
    try:
        source = sqlite3.connect(db_path)
        try:
            source.backup(dest)
        finally:
            source.close()
    finally:
        dest.close()


def restore_from_backup(current_path, backup_path, registered_new_config_json, fixed_overhead_bytes, service_stopped, after_check=None):
    """Back to the backup's logical state, only when the current records differ from it by nothing but the registered migration.  Any
    business, billing or identity change blocks it.  `after_check` is a test hook.

    Check and repair share one exclusive transaction, so writes are never let back in between.  The registered change is undone inside it
    and the result compared with the backup before commit; the file is not swapped, since that would need the lock released.  Whether the
    service and its clients are stopped is the caller's to establish and state: this code cannot see it.  A library for local tests; it
    restores no production database."""
    if service_stopped is not True:
        raise MigrationRefused('restore needs the service and all clients stopped for the whole of it')
    saved = sqlite3.connect(backup_path)
    try:
        wanted = logical_snapshot(saved)
    finally:
        saved.close()
    conn = sqlite3.connect(current_path, isolation_level=None, timeout=1)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute('BEGIN EXCLUSIVE')
        try:
            current = logical_snapshot(conn)
            diff = logical_diff(wanted, current)
            problems = diff_problems(diff)
            row = {'stage': STAGE_NAME, 'cap_bytes': STAGE_CAP_BYTES, 'fixed_overhead_bytes': fixed_overhead_bytes}
            for added in diff['added']:
                if added['row'] != row:
                    problems.append('budget row is not the registered one')
            value = current['tables']['metadata'].get(_canonical(['config_json']), {}).get('value')
            if diff['changed'] and value != registered_new_config_json:
                problems.append('config_json is not the registered one')
            if problems:
                raise MigrationRefused('restore refused, records changed since the backup: %s' % '; '.join(problems))
            if after_check is not None:
                after_check()
            conn.execute('DELETE FROM budgets WHERE stage=? AND cap_bytes=?', (STAGE_NAME, STAGE_CAP_BYTES))
            old = wanted['tables']['metadata'][_canonical(['config_json'])]['value']
            conn.execute("UPDATE metadata SET value=? WHERE key='config_json'", (old,))
            if logical_diff(wanted, logical_snapshot(conn)) != {'schema_changed': False, 'added': [], 'removed': [], 'changed': []}:
                raise MigrationRefused('restored records differ from the backup')
            conn.execute('COMMIT')
        except BaseException:
            conn.execute('ROLLBACK')
            raise
    finally:
        conn.close()
    return diff
