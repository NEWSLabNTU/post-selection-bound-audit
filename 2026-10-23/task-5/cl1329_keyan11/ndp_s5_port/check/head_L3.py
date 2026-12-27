"""Print the administrative head of the PC three-lane run's E9.json (runs/f4/L3, invented data, my own PC output)
and the shape of its summary keys, to plan the p01 content receipt test.  No numbers from rows are printed."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = HERE.parent / 'runs/f4/L3/restricted/E9.json'
q = json.loads(F.read_bytes())
for k in ('schema', 'context', 'attempt', 'package', 'scope', 'training', 'T1', 'V'):
    print(k, repr(q[k]))
print('rows', type(q['rows']).__name__, list(q['rows'])[:1], len(q['rows'].get('@pairs', [])))
s = q['summary']
print('summary keys', sorted(s))
print('fault_events', len(s['fault_events'].get('@tuple', [])))
print('directed_endpoints', sorted(s['directed_endpoints']))
print('diagnostics pairs', len(s['diagnostics'].get('@pairs', [])))
print('joint_support', s['joint_support'], 'proof', s['proof'])
