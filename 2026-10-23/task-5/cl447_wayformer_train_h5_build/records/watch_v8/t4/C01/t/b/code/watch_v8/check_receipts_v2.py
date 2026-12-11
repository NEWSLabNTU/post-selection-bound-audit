#!/usr/bin/env python3
"""CL447: the receipt check of every batch that newly passed in a poll (critic-09, ruling-3 and semantics-06 of the v8 review).

v2, from v1 by make_package_v3.py: new rows always come from the poll itself; a fetch serves only 0020, always verified.

Use: no PASS is missed when two fall into one poll or when the watch ends with DRIVER_GONE; ruling bb23d777 2.4 needs it.
New = rows of progress.jsonl in <poll>.b64 that are not in <previous poll>.b64 (an exact difference, no time comparison).
For each new PASS: the unchanged verify_receipt_v1.py; over the whole payload: the unchanged cl471_rule_check.py.
0020's receipt is not in the payload of the unchanged state script (glob 001[0-9]): reported, never skipped silently.
Not checked: the bytes of H5 and manifest on 243; batches that were not new between the two polls.

argv: <cl447 dir> <poll prefix> <previous poll prefix> <new out dir> [<saved stdout of f243_receipt_0020>]
exit 0 all new receipts pass, 1 stop, 3 only 0020's receipt is missing from the payload
"""
import base64
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile

sys.dont_write_bytecode = True
BATCH = re.compile(r'^train-s02-batch-(00[0-2]\d)$')
FILES = ('code/s14/unpack_v1.py', 'code/watch_0013/verify_receipt_v1.py', 'code/cl471_rule_check.py',
         'deploy/wf_config_v5g.json', '../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md')


def shas(b):
    out = {}
    for rel in FILES:
        with open(os.path.join(b, rel), 'rb') as f:
            out[rel] = hashlib.sha256(f.read()).hexdigest()
    return out


def progress(b64):
    with open(b64, 'rb') as f:
        blob = base64.b64decode(max(f.read().splitlines(), key=len), validate=True)
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        raw = t.extractfile('runtime/progress.jsonl').read().decode('utf-8')
    return [x for x in raw.split('\n') if x.strip()]


def run(args, out_path):
    with open(out_path, 'xb') as f:
        return subprocess.run([sys.executable, '-B'] + args, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode


def main(argv):
    b, poll, prev, out = (a.replace('\\', '/') for a in argv[1:5])
    extra = argv[5] if len(argv) > 5 else None
    before = shas(b)
    for rel in FILES:
        print('BOUND %s %s' % (before[rel], rel))
    os.makedirs(out)
    bad, absent = [], []
    if run([b + '/code/s14/unpack_v1.py', poll + '.b64', out + '/fetched.tar.gz', out + '/fetched'], out + '/unpack.txt'):
        bad.append('unpack')
    more = None
    if extra:
        if run([b + '/code/s14/unpack_v1.py', extra, out + '/extra.tar.gz', out + '/extra'], out + '/unpack_extra.txt'):
            bad.append('unpack extra')
        more = out + '/extra/runtime'
    cur, old = progress(poll + '.b64'), progress(prev + '.b64')
    fetched = progress(extra) if extra else None
    if extra and fetched[:len(cur)] != cur:
        bad.append('the fetch is not the poll plus new lines')
    if cur[:len(old)] != old:
        bad.append('progress.jsonl is not the previous one plus new lines')
    new = [json.loads(x) for x in cur[len(old):]]
    if extra:
        last = [r for r in map(json.loads, fetched) if r.get('batch') == 'train-s02-batch-0020' and r.get('status') == 'PASS']
        if len(last) != 1:
            bad.append('the fetch has not exactly one PASS row of 0020')
        new += [r for r in last if r not in new]
    done = {}
    for x in (fetched if extra else cur):
        r = json.loads(x)
        if BATCH.match(r.get('batch', '')) and r.get('status') == 'PASS':
            done[r['batch'][-4:]] = r
    print('NEW rows=%d passed_total=%d/20' % (len(new), len(done)))
    for r in new:
        m = BATCH.match(r.get('batch', ''))
        print('ROW %s attempt=%s %s %s' % (r.get('batch'), r.get('attempt'), r.get('status'), r.get('t')))
        if not m or r.get('status') != 'PASS':
            bad.append('a new row that is not a batch PASS: %s' % r.get('batch'))
            continue
        tail = '%s/attempt-%d/BATCH_RECEIPT.json' % (r['batch'], r['attempt'])
        roots = [more] if more and m.group(1) == '0020' else [out + '/fetched/runtime']
        root = roots[0]
        if not os.path.isfile('%s/%s' % (root, tail)):
            if m.group(1) == '0020':
                absent.append(m.group(1))
                print('RECEIPT %s NOT_IN_PAYLOAD (state script glob 001[0-9])' % m.group(1))
            else:
                bad.append('receipt absent: ' + m.group(1))
            continue
        saved = '%s/verify_%s.txt' % (out, m.group(1))
        rc = run([b + '/code/watch_0013/verify_receipt_v1.py', '%s/%s' % (root, tail), root + '/progress.jsonl',
                  b + '/deploy/wf_config_v5g.json', b + '/../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md',
                  root + '/space_ledger.jsonl'], saved)
        with open(saved, encoding='utf-8', errors='replace') as f:
            text = f.read().replace('\r', '')
        print(text.rstrip('\n'))
        if rc or not re.search(r'^RECEIPT_CHECK CHECKS_PASS ', text, re.M):
            bad.append('receipt check: ' + m.group(1))
    for name, root in (('rule_check', out + '/fetched/runtime'), ('rule_check_extra', more)):
        if not root:
            continue
        saved = '%s/%s.txt' % (out, name)
        rc = run([b + '/code/cl471_rule_check.py', root], saved)
        with open(saved, encoding='utf-8', errors='replace') as f:
            rows = [x for x in f.read().replace('\r', '').split('\n') if x]
        wrong = [x for x in rows if ' match=True ' not in x]
        print('RULE_CHECK %s receipts=%d not_matching=%d' % (name, len(rows), len(wrong)))
        if rc or wrong or not rows:
            bad.append(name)
    if shas(b) != before:
        bad.append('a bound file changed while this ran')
    for x in bad:
        print('PROBLEM ' + x)
    print('RECEIPTS %s' % ('STOP' if bad else 'NOT_IN_PAYLOAD' if absent else 'CHECKS_PASS'))
    return 1 if bad else 3 if absent else 0


if __name__ == '__main__':
    try:
        code = main(sys.argv)
    except Exception as exc:
        print('PROBLEM %s: %s' % (type(exc).__name__, exc))
        print('RECEIPTS STOP')
        code = 1
    sys.exit(code)
