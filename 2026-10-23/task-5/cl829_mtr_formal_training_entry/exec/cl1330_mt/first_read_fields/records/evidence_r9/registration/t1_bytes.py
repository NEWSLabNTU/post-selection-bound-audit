"""s06 of version 9 against s06 of version 8: every record, bytes, and where the JSON differs."""
import hashlib, json, sys
from pathlib import Path
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
def differ(a, b, at=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a: yield at + '/' + k + ' only in 9: ' + repr(b[k])[:110]
            elif k not in b: yield at + '/' + k + ' only in 8: ' + repr(a[k])[:110]
            else: yield from differ(a[k], b[k], at + '/' + k)
    elif a != b or type(a) is not type(b):
        yield '%s: %r -> %r' % (at, repr(a)[:110], repr(b)[:110])
for s in ('s06', 's07', 's08', 's07_refused'):
    x, y = W / 'ff8' / s, W / 'ff9_t4' / s
    if not (y / 'receipts.json').exists():
        print(s, 'not there yet'); continue
    print('=====', s)
    for p in sorted(x.iterdir()):
        a, b = p.read_bytes(), (y / p.name).read_bytes()
        if a == b:
            print('%-14s same bytes %d' % (p.name, len(a))); continue
        print('%-14s DIFFERENT %d %d' % (p.name, len(a), len(b)))
        if p.suffix == '.json':
            for d in list(differ(json.loads(a), json.loads(b)))[:20]: print('     ', d)
        else:
            (ha, _, ra), (hb, _, rb) = a.partition(b'\n'), b.partition(b'\n')
            print('      arrays same', ra == rb)
            for d in list(differ(json.loads(ha), json.loads(hb)))[:20]: print('     ', d)
    print('only in 9:', sorted(q.name for q in y.iterdir() if not (x / q.name).exists()))
