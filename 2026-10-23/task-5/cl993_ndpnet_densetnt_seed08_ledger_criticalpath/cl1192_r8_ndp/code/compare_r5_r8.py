"""CL1192: entry r8 against r5 on the same windows, arms, weight and device. CPU, read-only, no labels. Usage: python -B compare_r5_r8.py <r5 folder> <r8 folder>
Same files, tables, keys; rows and tail byte for byte; landed: same keys and objects, every float64 of r8 is the float32 of r5 (NaN at the same places); metadata differs in the entry digest and the description of the landed table, nothing else. Exit 0 as required; 3 not."""
import json, sqlite3, sys
from pathlib import Path
import numpy as np
A, B = (Path(x) for x in sys.argv[1:3]); ro = lambda p: sqlite3.connect(f'file:{p.as_posix()}?mode=ro', uri=True); bad, n = [], {}
tables = lambda p: sorted(x for (x,) in ro(p).execute("SELECT name FROM sqlite_master WHERE type='table'")); meta = lambda p: {k: json.loads(v) for k, v in ro(p).execute('SELECT key, value FROM metadata')}
read = lambda p, t, c: {(w, k): tuple(bytes(x) if isinstance(x, bytes) else x for x in r) for w, k, *r in ro(p).execute(f'SELECT window_id, key, {c} FROM {t}')}
def differs(a, b): return len(set(a) ^ set(b)) + sum(a[k] != b[k] for k in set(a) & set(b))
def moved(a, b): return len(set(a) ^ set(b)) + sum(a[k][0] != b[k][0] or not np.array_equal(np.frombuffer(a[k][1], '<f4').astype('<f8'), np.frombuffer(b[k][1], '<f8'), equal_nan=True) for k in set(a) & set(b))
for f in sorted(A.glob('*.sqlite')):
    g = B / f.name; ma, mb = meta(f), meta(g); r = read(f, 'rows', 'top_index, xy30, scores'), read(g, 'rows', 'top_index, xy30, scores'); c = dict(rows=len(r[0]), rows_that_differ=differs(*r))
    if tables(f) != tables(g): bad.append(f'{f.name} tables')
    if 'tail' in tables(f): t = read(f, 'tail', 'xy'), read(g, 'tail', 'xy'); c.update(tail=len(t[0]), tail_that_differ=differs(*t))
    l = read(f, 'landed', 'objects, dxy'), read(g, 'landed', 'objects, dxy'); c.update(landed=len(l[0]), landed_values=sum(len(v[1]) // 4 for v in l[0].values()), landed_that_differ=moved(*l)); n[f.stem] = c; k = {x for x in set(ma) | set(mb) if ma.get(x) != mb.get(x)}; c['metadata_that_differs'] = sorted(k)
    if c['rows_that_differ'] or c.get('tail_that_differ') or c['landed_that_differ'] or not c['rows'] or not c['landed']: bad.append(f'{f.name} {c}')
    if 'n0_sha256' not in k or len(k) != 2 or any('<f4' not in str(ma[x]) or str(ma[x]).replace('<f4', '<f8') != str(mb[x]) for x in k - {'n0_sha256'}): bad.append(f'{f.name} metadata {sorted(k)}')
    q = sorted(r[1])[0]; y = dict(r[1]); v = bytearray(y[q][1]); v[0] ^= 1; y[q] = (y[q][0], bytes(v), y[q][2]); u = sorted(l[1])[0]; z = dict(l[1]); d = np.frombuffer(z[u][1], '<f8').copy(); i = int(np.flatnonzero(np.isfinite(d))[0]); d[i] = np.nextafter(d[i], 9.); z[u] = (z[u][0], d.tobytes())
    if differs(r[0], y) != 1 or differs(r[0], {x: v for x, v in r[1].items() if x != q}) != 1 or moved(l[0], z) != 1: bad.append('a changed byte, a missing row or a moved value was not counted')
if sorted(p.name for p in A.glob('*.sqlite')) != sorted(p.name for p in B.glob('*.sqlite')) or not n: bad.append('files')
print('COMPARE_R5_R8', 'SAME' if not bad else 'NOT SAME', json.dumps(dict(arms=n, negatives='one byte, one missing row and one landed value one float64 step away are counted', bad=bad))); sys.exit(3 if bad else 0)
