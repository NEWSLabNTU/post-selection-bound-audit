"""CL436 supplement 10C, listing S22: what the stored dev29 stand-in evidence holds, for writing the test expectations.

Read-only; lists, judges nothing. Stand-in evidence only.
"""
import json
import pathlib

R = pathlib.Path(__file__).resolve().parents[2]
ev = json.loads((R / 'exec' / 'STANDIN_EVIDENCE_29.json').read_text(encoding='utf-8'))
print('top keys', sorted(ev), '| errors', sorted(ev.get('errors', {})))
for name, c in ev['cohorts'].items():
    res = c.get('result', c)
    seeds = {k: v.get('rc') for k, v in (res.get('seeds') or {}).items()}
    joint = (res.get('joint') or {}).get('rc')
    census = (c.get('readings') or {}).get('census') or {}
    print('cohort', name, '| seed rc', seeds, '| joint rc', joint, '| passing', census.get('passing'))
for cls, v in ev['classes'].items():
    chk = v['checks']
    print('class', cls, '| checks', len(chk), '| not true', sum(x is not True for x in chk.values()))
    skipped = [k for k in chk if 'real' in k or 'rehears' in k or k.startswith('s06') or 'wave2' in k or 'receipts' in k]
    for k in skipped:
        print('   ', k)
