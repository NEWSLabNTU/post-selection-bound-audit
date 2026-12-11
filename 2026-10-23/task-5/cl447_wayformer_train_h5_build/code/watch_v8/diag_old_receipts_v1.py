#!/usr/bin/env python3
"""CL447: can verify_receipt_v1.py's 17 items be read off the receipts of 0001-0012 at all?  Raw values only; judges nothing
and does not run that check.

Printed per PASS attempt: whether each field that the check reads is present, the WRITE exit code, the steps it looks up,
and whether the space ledger has a line for the batch with the keys it needs.
Reads only local files: the newest poll's payload and this task's local receipt copies.
argv: <newest poll .b64> <local runtime dir>
"""
import base64
import io
import json
import os
import re
import sys
import tarfile

sys.dont_write_bytecode = True
POLL, LOCAL = sys.argv[1:3]
with open(POLL, 'rb') as f:
    blob = base64.b64decode(max(f.read().splitlines(), key=len), validate=True)
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    files = {x.name: t.extractfile(x).read() for x in t if x.isfile()}
load = lambda name: [json.loads(x) for x in files['runtime/' + name].decode('utf-8').split('\n') if x.strip()]
ledger = load('space_ledger.jsonl')
NEED = ('status', 'verification_status', 'config_sha256', 'runs', 'verification.H_vs_S', 'verification.difference_report',
        'verification.membership_mismatches', 'writer.provenance', 'writer.scene_reads_verified', 'writer.expected.anchor_count',
        'verify.census', 'xcheck.ok', 'xcheck.keys', 'xcheck.provenance', 'xcheck.records', 'h5_bytes', 'seconds', 'attempt')
for r in sorted(load('progress.jsonl'), key=lambda r: r.get('batch', '')):
    if r.get('status') != 'PASS' or not re.match(r'^train-s02-batch-00(0\d|1[0-2])$', r.get('batch', '')):
        continue
    rel = '%s/attempt-%d/BATCH_RECEIPT.json' % (r['batch'], r['attempt'])
    data = files.get('runtime/' + rel)
    if data is None:
        with open(os.path.join(LOCAL, rel), 'rb') as f:
            data = f.read()
    d = json.loads(data.decode('utf-8'))
    absent = []
    for key in NEED:
        v = d
        for part in key.split('.'):
            v = v.get(part) if isinstance(v, dict) else None
        if v is None:
            absent.append(key)
    runs = d.get('runs') or {}
    steps = {s.get('step') for s in d.get('steps', [])}
    lines = [e for e in ledger if e.get('batch_id') == r['batch']]
    print('%s a%d absent=%s runs=%s WRITE_rc=%s steps_absent=%s ledger_lines=%d last_has_ok_floor_cap=%s' % (
        r['batch'][-4:], r['attempt'], absent, sorted(runs), (runs.get('WRITE') or {}).get('returncode'),
        sorted({'product_checks', 'two_snapshots'} - steps), len(lines),
        bool(lines) and all(k in lines[-1] for k in ('ok', 'floor_ok', 'cap_ok'))))
