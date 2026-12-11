#!/usr/bin/env python3
"""CL447, ruling CL551 section 2 item 2: check_receipt_row_0020_v1.py on substitute fetches, and on the real trial fetch.

The substitutes are built from a real receipt (0016's, from a stored poll) relabelled as 0020, in the wrapper's output
shape.  Expectations are in CASES, written before the run: the exit code and exactly which items say STOP.
Only new files are written, under the new out directory.
argv: <cl447 dir> <stored poll .b64> <real trial fetch of 0020, made before 0020 existed> <new out dir>
exit 0 every case as expected, 1 otherwise
"""
import base64
import hashlib
import io
import json
import os
import subprocess
import sys
import tarfile

sys.dont_write_bytecode = True
B, POLL, TRIAL, OUT = sys.argv[1:5]
SCRIPT = os.path.join(B, 'code', 'watch_v8', 'check_receipt_row_0020_v1.py')
with open(POLL, 'rb') as f:
    blob = base64.b64decode(max(f.read().splitlines(), key=len), validate=True)
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    base = {x.name: t.extractfile(x).read() for x in t if x.isfile()}
PROGRESS = 'runtime/progress.jsonl'
PATH = 'runtime/train-s02-batch-0020/attempt-%d/BATCH_RECEIPT.json'
OTHER = base['runtime/train-s02-batch-0016/attempt-1/BATCH_RECEIPT.json']


def receipt(**change):
    d = dict(json.loads(OTHER.decode('utf-8')), batch_id='train-s02-batch-0020', attempt=1, status='PASS')
    d.update(change)
    return json.dumps(d, sort_keys=True).encode('utf-8')


def row(attempt, data, status='PASS'):
    d = {'batch': 'train-s02-batch-0020', 'attempt': attempt, 'status': status}
    if data is not None:
        d['receipt_sha256'] = hashlib.sha256(data).hexdigest()
    return (json.dumps(d) + '\n').encode('utf-8')


R1, R2 = receipt(), receipt(attempt=2)
FAILED = receipt(status='FAILED')
# case: (added progress lines, receipts in the fetch, exit, the items that must say STOP)
CASES = {
    'G01_holds':               (row(1, R1), {1: R1}, 0, []),
    'G02_holds_after_failure': (row(1, None, 'FAILED') + row(2, R2), {1: FAILED, 2: R2}, 0, []),
    'G03_batch':               (row(1, receipt(batch_id='train-s02-batch-0016')), {1: receipt(batch_id='train-s02-batch-0016')}, 1, ['1 batch id']),
    'G04_attempt':             (row(1, R2), {1: R2}, 1, ['2 attempt']),
    'G05_sha':                 (row(1, b'other bytes'), {1: R1}, 1, ['3 receipt SHA-256']),
    'G06_another_batch_whole': (row(1, R1), {1: OTHER}, 1, ['1 batch id', '3 receipt SHA-256']),
    'G07_no_receipt':          (row(1, R1), {}, 1, ['receipt at that attempt']),
    'G08_wrong_attempt_path':  (row(2, R2), {1: R1}, 1, ['receipt at that attempt']),
    'G09_no_row':              (b'', {1: R1}, 1, ['one PASS row']),
    'G10_two_rows':            (row(1, R1) + row(2, R2), {1: R1, 2: R2}, 1, ['one PASS row']),
    'G11_row_without_sha':     (row(1, None), {1: R1}, 1, ['3 receipt SHA-256']),
    'G12_receipt_failed':      (row(1, FAILED), {1: FAILED}, 1, ['receipt status']),
    'G13_not_a_fetch':         (None, {}, 1, []),
    'G14_real_trial_no_0020':  ('trial', {}, 1, ['one PASS row']),
}
os.makedirs(OUT)
results = []
for name, (added, receipts, want, stops) in CASES.items():
    if added == 'trial':
        saved = TRIAL
    else:
        data = b'ssh failed\r\n'
        if added is not None:
            files = {PROGRESS: base[PROGRESS] + added}
            files.update({PATH % n: r for n, r in receipts.items()})
            raw = io.BytesIO()
            with tarfile.open(fileobj=raw, mode='w:gz') as t:
                for p, content in sorted(files.items()):
                    info = tarfile.TarInfo(p)
                    info.size = len(content)
                    t.addfile(info, io.BytesIO(content))
            data = base64.b64encode(raw.getvalue()) + b'\r\n\r\n[ssh_log] #9001 host=10.4.42.243 rc=0\r\n'
        saved = os.path.join(OUT, name + '.fetch')
        with open(saved, 'xb') as f:
            f.write(data)
    r = subprocess.run([sys.executable, '-B', SCRIPT, saved], stdin=subprocess.DEVNULL, capture_output=True)
    said = (r.stdout + r.stderr).decode('utf-8', 'replace').replace('\r', '')
    with open(os.path.join(OUT, name + '.txt'), 'x', encoding='utf-8') as f:
        f.write(said)
    got = [x[:24].rstrip() for x in said.split('\n') if ' STOP observed=' in x]
    last = 'RECEIPT_ROW_0020 %s\n' % ('CHECKS_PASS' if want == 0 else 'STOP')
    ok = r.returncode == want and got == stops and said.endswith(last)
    if name == 'G13_not_a_fetch':
        ok = ok and 'not readable' in said
    else:
        ok = ok and 'not readable' not in said
    results.append(ok)
    print('%-26s %s exit=%d stops=%r' % (name, 'OK' if ok else 'BAD', r.returncode, got), flush=True)
print('ROW_0020_TEST %s cases=%d bad=%d' % ('PASS' if all(results) else 'FAIL', len(results), results.count(False)))
sys.exit(0 if all(results) else 1)
