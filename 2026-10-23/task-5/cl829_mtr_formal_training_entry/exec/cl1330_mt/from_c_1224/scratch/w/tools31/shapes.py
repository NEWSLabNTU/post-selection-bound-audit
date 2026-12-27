import json, re, sys
from pathlib import Path
R = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
def shape(x, at=''):
    if isinstance(x, dict) and x:
        for k, v in x.items():
            yield from shape(v, at + '/' + k if at else k)
    elif isinstance(x, (dict, list)):
        yield at, '%s %d' % (type(x).__name__, len(x))
        for v in x if isinstance(x, list) else ():
            yield from shape(v, at + '[]')
    elif isinstance(x, str):
        yield at, 'hex' if re.fullmatch('[0-9a-f]{64}', x) else 'text ' + x
    elif x is not None:
        yield at, 'flag' if isinstance(x, bool) else 'number'
seen = {}
for f in ('ff7/s06', 'ff7/s07', 'ff7/s08', 'ff7/s06_refused', 'ff7/s07_refused', 'ff7/s08_refused', 'ff7_rev2/g_top1', 'ff7_rev2/g_flat', 'ff7_rev2/g_six', 'ff7_rev2/g_menus'):
    for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile'):
        p = R / f / arm
        if p.exists():
            h = json.loads(p.read_bytes().partition(b'\n')[0])
            d = h.get('document')
            if d and 'suppressed' in d:
                print(f, len(d['suppressed'])) if d['suppressed'] else 0
                d['suppressed'] = {}
            for s in shape(h):
                seen.setdefault((arm,) + s, []).append(f.split('/')[-1])
for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile'):
    q = [k for k in seen if k[0] == arm]
    print('##', arm, len(q), 'numbers', sum(k[2] == 'number' for k in q))
    for k in sorted(q):
        if k[2] not in ('number',):
            print('  ', k[1][:70], '|', k[2][:90], '|', len(seen[k]))
    few = [k for k in q if k[2] == 'number' and len(seen[k]) < 4]
    print('   in few runs:', few[:12], len(few))
