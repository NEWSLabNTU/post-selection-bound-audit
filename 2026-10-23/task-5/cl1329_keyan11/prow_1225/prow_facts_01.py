"""Counts over the fetched main-table record, for the prose of the delivery (research 11, 2026-12-25).
Reads journal_primary_formal_a01.json (SHA-256 must be the pinned digest); prints FACT lines: rows, groups, rows with
undefined == 0, rows with status 'available', seeds whose W3 row has a value, the joint delta, and the grade column of
the joint W rows.  Also stats (mtime, size) of the plan, the test record, the fetch record and the unpack record, so
the order 'plan before the first run' is on file.  usage: python -I -B prow_facts_01.py"""
import datetime
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PIN = '863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955'
raw = open(os.path.join(HERE, 'journal_primary_formal_a01.json'), 'rb').read()
assert hashlib.sha256(raw).hexdigest() == PIN
rows = json.loads(raw.decode('utf-8'))['body']['rows']
print('FACT rows %d groups %d' % (len(rows), len({(r[4], tuple(r[5])) for r in rows})))
print('FACT undefined_zero %d/%d' % (sum(r[10] == 0 for r in rows), len(rows)))
print('FACT status_available %d/%d' % (sum(r[12] == 'available' for r in rows), len(rows)))
print('FACT W3_with_value_seeds %d/3' % sum(r[4] == 'seed' and r[7] == 'W3' and r[8] is not None for r in rows))
print('FACT joint_delta_mm %r' % sorted({r[6] for r in rows if r[4] == 'joint'}))
print('FACT joint_grades %s' % ' '.join('%s=%s' % (r[7], r[11]) for r in rows if r[4] == 'joint' and r[11] is not None))
for name in ('ACCEPTANCE_PLAN_PRIMARY_ROWS_20261225.md', 'test_prow_01_run01.txt', 'l241/prow_fetch_01_call01.txt',
             'prow_unpack_01_run01.txt'):
    st = os.stat(os.path.join(HERE, name))
    t = datetime.datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
    print('MTIME %s %s %d' % (t, name, st.st_size))
