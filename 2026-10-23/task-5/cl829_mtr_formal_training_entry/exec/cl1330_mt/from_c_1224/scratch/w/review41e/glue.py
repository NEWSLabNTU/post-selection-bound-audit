"""glue.py <run folder> <event> <arm> : HANDED and STATE away; the STORE line of that record is cut in the middle, the next one glued behind it."""
import sys
from lib import *
x = Case('new', at=sys.argv[1])
x.aside(x.handed, *x.states())
log = x.admin / ('STORE_%s.jsonl' % S)
lines = log.read_bytes().splitlines(True)
i, = [i for i, l in enumerate(lines) if json.loads(l)['event'] == sys.argv[2] and json.loads(l)['arm'] == sys.argv[3]]
print('glued', json.loads(lines[i])['arm'], '+', json.loads(lines[i + 1])['arm'])
lines[i] = lines[i][:40]
log.write_bytes(b''.join(lines))
for again in range(2):
    rc, _, said = x.entry(S)
    out = [json.loads(l) for l in sorted(x.admin.glob(S + '_*.out'))[-1].read_bytes().splitlines()]
    print('close exit', rc, [{k: v for k, v in o.items() if k in ('state', 'category', 'rc', 'open', 'unlogged')} for o in out], 'HANDED', x.handed.exists())
    if x.handed.exists():
        break
    x.order()
h = J(x.handed); print('open', h['open'], 'unlogged', h['unlogged'], 'judged', h['judged'] != 'none', 'failure', h['handed']['failure'], 'unrecorded', h['handed']['unrecorded'])
