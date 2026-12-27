"""CL1180: entry r5 against r4 on the same windows, weight and device. CPU, read-only, no labels. Usage: python -B compare_r4_r5.py <r4 folder> <r5 folder with --keep-tail> <r5 folder without> <marker: yes|no>
Same files, tables, keys and bytes except: entry digest; metadata 'tail', table tail and receipt 'tail_rows' where asked for. marker yes: every stored frame 1 to 60 is the known value of the stand-in forward. Exit 0 as required; 3 not."""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np
A, B, C = (Path(x) for x in sys.argv[1:4]); ro = lambda p: sqlite3.connect(f'file:{p.as_posix()}?mode=ro', uri=True); bad = []; n = {}
R = lambda p: {(w, k): (t, bytes(x), bytes(s)) for w, k, t, x, s in ro(p).execute('SELECT window_id, key, top_index, xy30, scores FROM rows')}
M = lambda p: {k: json.loads(v) for k, v in ro(p).execute('SELECT key, value FROM metadata')}; tables = lambda p: sorted(x for (x,) in ro(p).execute("SELECT name FROM sqlite_master WHERE type='table'"))
columns = lambda p: ro(p).execute("SELECT sql FROM sqlite_master WHERE name='rows'").fetchone()
def differs(a, b): return len(set(a) ^ set(b)) + sum(a[k] != b[k] for k in set(a) & set(b))
def marker(w, k):  # written again here from the description of the stand-in forward, not imported
    m = int(hashlib.sha256(f'{w}|{k}'.encode()).hexdigest()[:8], 16); return np.array([[[m + q * 0.25 + s / 1024 + (0.5 if d else 0) for d in (0, 1)] for s in range(60)] for q in range(6)])
for f in sorted(A.glob('*.sqlite')):
    a, b, c = f, B / f.name, C / f.name; ra = R(a); d = [differs(ra, R(b)), differs(ra, R(c))]; ma, mb, mc = M(a), M(b), M(c); n[f.stem] = len(ra)
    if d != [0, 0]: bad.append(f'{f.name} rows differ {d}')
    if {k for k in mb if mb[k] != ma.get(k)} != {'n0_sha256', 'tail'} or set(ma) - set(mb) or {k for k in mc if mc[k] != ma.get(k)} != {'n0_sha256'} or set(ma) != set(mc): bad.append(f'{f.name} metadata')
    if tables(b) != sorted(tables(a) + ['tail']) or tables(c) != tables(a) or columns(a) != columns(b) or columns(a) != columns(c): bad.append(f'{f.name} tables')
    t = {(w, k): x for w, k, x in ro(b).execute('SELECT window_id, key, xy FROM tail')}
    if set(t) != set(ra) or any(len(x) != 2880 for x in t.values()): bad.append(f'{f.name} tail keys or length')
    if sys.argv[4] == 'yes' and not all((np.concatenate([np.frombuffer(ra[k][1], '<f8').reshape(6, 30, 2), np.frombuffer(t[k], '<f8').reshape(6, 30, 2)], 1) == marker(*k)).all() for k in ra): bad.append(f'{f.name} marker values')
    k = sorted(ra)[0]; x = bytearray(ra[k][1]); x[0] ^= 1; y = dict(ra); y[k] = (ra[k][0], bytes(x), ra[k][2])
    if differs(ra, y) != 1 or differs(ra, {q: v for q, v in ra.items() if q != k}) != 1: bad.append('a changed byte or a missing row was not counted')
if sorted(p.name for p in A.glob('*.sqlite')) != sorted(p.name for p in B.glob('*.sqlite')) or not n: bad.append('files')
print('COMPARE_R4_R5', 'SAME' if not bad else 'NOT SAME', json.dumps(dict(rows=n, marker=sys.argv[4], negatives='one byte changed and one row missing are counted', bad=bad))); sys.exit(0 if not bad else 3)
