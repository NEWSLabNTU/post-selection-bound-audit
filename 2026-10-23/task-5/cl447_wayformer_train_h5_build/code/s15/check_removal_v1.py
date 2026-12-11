#!/usr/bin/env python3
"""CL447 supplement 15 steps 3-4: judge one removal from the approved script's raw output (runs and sends nothing).

PASS needs all of: no STOP line; the ssh exit code 0; the listing printed before removal has the SHA the script binds;
the script's status line is 0; ABSENT; the directory is not in the listing of this task's names afterwards.
argv: <raw output> <approved script> <listing out .tsv>
"""
import base64
import gzip
import hashlib
import re
import sys

sys.dont_write_bytecode = True
raw, script, out = sys.argv[1:4]
t = open(raw, encoding='utf-8', errors='replace').read().replace('\r', '')
s = open(script, encoding='utf-8').read()
target = re.search(r'^Q=(\S+)$', s, re.M).group(1)
want = re.search(r'= "([0-9a-f]{64})" \]', s).group(1)
bad = 0


def check(name, ok, info=''):
    global bad
    bad += not ok
    print('%-36s %s %s' % (name, 'OK' if ok else 'STOP', info))


check('no STOP line', not re.search(r'^STOP', t, re.M) and 'REFUSED' not in t)
check('ssh exit code 0', bool(re.search(r'^\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0$', t, re.M)))
m = re.search(r'^LISTING (\S+)$', t, re.M)
if m:
    b = gzip.decompress(base64.b64decode(m.group(1)))
    with open(out, 'xb') as f:
        f.write(b)
    check('listing before = the bound one', hashlib.sha256(b).hexdigest() == want, '%s entries=%d' % (want, b.count(b'\n')))
else:
    check('listing before present', False)
check('removal_status=0', bool(re.search(r'^removal_status=0$', t, re.M)))
check('ABSENT', bool(re.search(r'^ABSENT$', t, re.M)) and 'STILL_PRESENT' not in t)
after = t.split('=== AFTER', 1)[1] if '=== AFTER' in t else ''
check('not listed afterwards', bool(after) and not re.search(re.escape(target) + r'(?:\s|$)', after), target)
print('REMOVAL', 'STOP' if bad else 'CONFIRMED', target)
sys.exit(1 if bad else 0)
