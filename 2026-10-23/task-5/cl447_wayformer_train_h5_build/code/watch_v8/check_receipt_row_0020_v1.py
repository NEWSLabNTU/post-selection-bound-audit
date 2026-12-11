#!/usr/bin/env python3
"""CL447, ruling CL551 section 2 item 2: 0020's fetched receipt is the one its progress row names.

Use: "20/20" is reported only after this; check_receipt_rows_v1.py sees only the poll's payload, which never holds 0020.
Read only, local: the saved stdout of f243_receipt_0020_v1.sh (its progress.jsonl and 0020's receipts).
Compared, observed and expected printed: the batch id, the attempt, and the receipt's SHA-256, each against the row.
Also required: exactly one PASS row of 0020, its receipt at that attempt's path, status PASS in the receipt.
Not compared: the receipt's content (verify_receipt_v1's 17 items), the bytes on 243, the wrapper's own log entry.

argv: <saved stdout of f243_receipt_0020_v1.sh>
exit 0 all hold, 1 not
"""
import base64
import hashlib
import io
import json
import sys
import tarfile

sys.dont_write_bytecode = True
BATCH = 'train-s02-batch-0020'
bad = []


def item(name, ok, observed, expected):
    if not ok:
        bad.append(name)
    print('%-24s %s observed=%r expected=%r' % (name, 'OK' if ok else 'STOP', observed, expected), flush=True)
    return ok


def main(saved):
    with open(saved, 'rb') as f:
        blob = base64.b64decode(max(f.read().splitlines(), key=len), validate=True)
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        files = {x.name: t.extractfile(x).read() for x in t if x.isfile()}
    rows = [json.loads(x) for x in files['runtime/progress.jsonl'].decode('utf-8').split('\n') if x.strip()]
    passed = [r for r in rows if r.get('batch') == BATCH and r.get('status') == 'PASS']
    if not item('one PASS row', len(passed) == 1, len(passed), 1):
        return 1
    row = passed[0]
    path = 'runtime/%s/attempt-%s/BATCH_RECEIPT.json' % (BATCH, row.get('attempt'))
    if not item('receipt at that attempt', path in files, sorted(x for x in files if 'RECEIPT' in x), path):
        return 1
    d = json.loads(files[path].decode('utf-8'))
    item('1 batch id', d.get('batch_id') == row['batch'], d.get('batch_id'), row['batch'])
    item('2 attempt', d.get('attempt') == row.get('attempt'), d.get('attempt'), row.get('attempt'))
    got = hashlib.sha256(files[path]).hexdigest()
    item('3 receipt SHA-256', got == row.get('receipt_sha256'), got, row.get('receipt_sha256'))
    item('receipt status', d.get('status') == 'PASS', d.get('status'), 'PASS')
    return 1 if bad else 0


if __name__ == '__main__':
    try:
        code = main(sys.argv[1])
    except Exception as exc:
        print('not readable: %s: %s' % (type(exc).__name__, exc))
        code = 1
    print('RECEIPT_ROW_0020 %s' % ('CHECKS_PASS' if code == 0 else 'STOP'))
    sys.exit(code)
