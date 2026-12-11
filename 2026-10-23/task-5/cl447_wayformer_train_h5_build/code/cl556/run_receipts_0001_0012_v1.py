#!/usr/bin/env python3
"""CL447, ruling CL556 (2): the unchanged verify_receipt_v1.py once per batch for 0001-0012 except 0006.  Local, read-only.

Expected, written before the run (ruling CL556 (2)): every batch prints `RECEIPT_CHECK CHECKS_PASS checks=17` and exits 0.
The first batch that does not: its output is kept, the run stops there, nothing is retried, no later batch is run.

Inputs (each path and SHA-256 printed before anything runs; a missing input stops the run before any check):
  receipt      0001-0009 from code/versions/runtime (fetched in supplement 09, ssh_log #1424);
               0010-0012 from the last poll's payload as unpacked by check_receipts_v2 (records/watch_v8/receipts_20261123T085751)
  progress, space ledger   the last poll's unpacked runtime (the same directory), for every batch
  config       the deploy file per batch from the supplement 09 table (0001-0005 v4, 0007-0009 v5b, 0010 v5c, 0011 v5e, 0012 v5d)
  deviation    ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md, as check_receipts_v2 passes it
Not here: 0006 (its attempt 2 resumed XCHECK only; its own script waits for the reviewer).
argv: <cl447 dir> <out dir, must not exist>
exit 0 all eleven pass, 1 a batch did not, 2 an input is missing or the out dir exists
"""
import hashlib
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
B, OUT = sys.argv[1:3]
VERIFY = 'code/watch_0013/verify_receipt_v1.py'
VERIFY_SHA = '2f64d6b448521014f27d06bae128b77bf27c86b2dc5cc2de78859e2e5ac87130'
POLL = 'records/watch_v8/receipts_20261123T085751/fetched/runtime'
LOCAL = 'code/versions/runtime'
DEV = '../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md'
TABLE = [('0001', 2, LOCAL, 'v4'), ('0002', 1, LOCAL, 'v4'), ('0003', 1, LOCAL, 'v4'), ('0004', 1, LOCAL, 'v4'),
         ('0005', 1, LOCAL, 'v4'), ('0007', 1, LOCAL, 'v5b'), ('0008', 1, LOCAL, 'v5b'), ('0009', 1, LOCAL, 'v5b'),
         ('0010', 1, POLL, 'v5c'), ('0011', 3, POLL, 'v5e'), ('0012', 1, POLL, 'v5d')]
WANT = re.compile(r'^RECEIPT_CHECK CHECKS_PASS checks=17$', re.M)


def sha(p):
    with open(os.path.join(B, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


if os.path.exists(os.path.join(B, OUT)):
    print('REFUSED out dir exists', OUT)
    sys.exit(2)
plan, missing = [], []
common = [VERIFY, POLL + '/progress.jsonl', POLL + '/space_ledger.jsonl', DEV]
for b, a, root, v in TABLE:
    rec = '%s/train-s02-batch-%s/attempt-%d/BATCH_RECEIPT.json' % (root, b, a)
    plan.append((b, a, rec, 'deploy/wf_config_%s.json' % v))
for p in common + [x for _, _, r, c in plan for x in (r, c)]:
    if not os.path.isfile(os.path.join(B, p)):
        missing.append(p)
if missing:
    print('INPUT_MISSING', missing)
    sys.exit(2)
for p in common:
    print('INPUT %s %s' % (sha(p), p))
if sha(VERIFY) != VERIFY_SHA:
    print('REFUSED verify_receipt_v1.py is not the pinned one')
    sys.exit(2)
os.makedirs(os.path.join(B, OUT))
done = []
for b, a, rec, cfg in plan:
    print('BATCH_INPUT %s a%d receipt %s %s config %s %s' % (b, a, sha(rec), rec, sha(cfg), cfg))
    saved = os.path.join(B, OUT, 'verify_%s.txt' % b)
    with open(saved, 'x', encoding='utf-8', newline='\n') as f:
        rc = subprocess.run([sys.executable, '-B', os.path.join(B, VERIFY), os.path.join(B, rec),
                             os.path.join(B, POLL, 'progress.jsonl'), os.path.join(B, cfg), os.path.join(B, DEV),
                             os.path.join(B, POLL, 'space_ledger.jsonl')],
                            stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
    text = open(saved, encoding='utf-8', errors='replace').read().replace('\r', '')
    ok = rc == 0 and bool(WANT.search(text))
    print('RESULT %s a%d rc=%d %s %s' % (b, a, rc, 'PASS' if ok else 'NOT_AS_EXPECTED', saved))
    if not ok:
        print('STOPPED at %s; not run: %s' % (b, [x[0] for x in plan[len(done) + 1:]]))
        print('RUN_0001_0012 STOP passed=%d of %d' % (len(done), len(plan)))
        sys.exit(1)
    done.append(b)
print('RUN_0001_0012 CHECKS_PASS passed=%d of %d' % (len(done), len(plan)))
