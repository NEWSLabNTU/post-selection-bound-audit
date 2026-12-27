"""Own look (research 11, 2026-12-25; PC only): the shape of a CL176 block in the local synthetic rejoin output
(rejoin_work04_run03/G0/joint.json, synthetic data of test_rejoin_04), keys and types only, no values.
usage: python -I -B look_cl176_shape_01.py <joint.json>"""
import json
import sys

j = json.load(open(sys.argv[1], encoding='utf-8'))
e = j['extension']
print('extension keys', sorted(e))
for k, p in e['pairs'].items():
    print('pair', k, 'keys', sorted(p))
    c = p['cl176']
    print(' cl176 type', type(c).__name__, 'keys', sorted(c) if isinstance(c, dict) else None)
    if isinstance(c, dict) and 'tables' in c:
        rows = c['tables']
        print(' tables', len(rows), 'row keys', sorted(rows[0]))
        print(' row value types', {a: type(v).__name__ for a, v in rows[0].items()})
        print(' checks keys', sorted(c['checks']) if isinstance(c.get('checks'), dict) else type(c.get('checks')).__name__)
        print(' recon keys', sorted(c['recon']) if isinstance(c.get('recon'), dict) else type(c.get('recon')).__name__)
        bands = {type(r.get('band')).__name__ for r in rows}
        print(' band types', bands)
    break
