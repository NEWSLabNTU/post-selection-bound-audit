"""strip_small_cells.py SUMMARY_DEV.json: removes q10 / q25 / q75 / q90 / hsm of the dev T1 cells with 1..4 windows
(user decision 2026-11-18, after the report: in such cells the four linear quantiles pin down every window's u_x).
Checks the input SHA and that load + dump reproduces the input byte for byte, so nothing else changes.  In place."""
import hashlib
import json
import os
import sys

WANT = 'bc9d630124653061391a5133713b1cfd34360811e9d1f4c0d1bc9059b03c534b'
DROP = ('q10', 'q25', 'q75', 'q90', 'hsm')
p = sys.argv[1]
raw = open(p, 'rb').read()
if hashlib.sha256(raw).hexdigest() != WANT:
    raise SystemExit('input SHA %s' % hashlib.sha256(raw).hexdigest())
d = json.loads(raw.decode('utf-8'))
ser = lambda o: json.dumps(o, indent=1, sort_keys=True).encode('utf-8')  # noqa: E731
if ser(d) != raw:
    raise SystemExit('round trip differs')
done = []
for pop, cells in sorted(d['results']['T1'].items()):
    for cell, ent in sorted(cells.items()):
        n = ent['t30']['window'].get('n', 0)
        if 0 < n <= 4:
            for tn in ('t10', 't20', 't30'):
                w = ent[tn]['window']
                if w.get('n') != n:
                    raise SystemExit('n differs across times')
                for k in DROP:
                    del w[k]
                w['stripped'] = list(DROP)
            done.append('%s|%s n=%d' % (pop, cell, n))
out = ser(d)
tmp = p + '.tmp'
open(tmp, 'wb').write(out)
os.replace(tmp, p)
print(json.dumps({'stripped_cells': done, 'bytes_before': len(raw), 'bytes_after': len(out), 'sha256_after': hashlib.sha256(out).hexdigest()}))
