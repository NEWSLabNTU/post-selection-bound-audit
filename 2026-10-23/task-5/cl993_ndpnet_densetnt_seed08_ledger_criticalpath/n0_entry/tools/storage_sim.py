"""N0 storage per seed with the landed record, at SQLite page sizes 4096 and 65536, by simulating the entry's writes.

Layout and write order as n0_ledger_r3.py (r2 the same at 4096): one file per arm; tables metadata, rows (window_id, key,
top_index, xy30 2880 B, scores 48 B) and, for non-main arms, landed (window_id, key, objects n x 8 B, dxy n x 21 x 2 x 4 B),
WITHOUT ROWID; windows in table order, keys in plan order ('N1:{o}:{q}', 'N1b:{q}'), one commit per window; random bytes
(float data does not compress). Gates and N2 rows use the rows-only cost; N2 adds one landed row per window (n + L objects).
Model check: the stand-in windows in their run order, whole-file bytes against the stand-in receipt (4096 pages).
Scale: every STEP-th window of the table, in table order; per seed = forwards x rows cost + objects x landed cost per object.
Usage: python -B storage_sim.py WINDOWS_JSONL STANDIN_WINDOWS RECEIPT_JSON FREE_BYTES STEP SCRATCH OUT_TXT
Writes only under SCRATCH (must not exist; each simulated file is deleted after it is measured) and OUT_TXT.
"""
import hashlib, json, os, sqlite3, sys
from pathlib import Path

WT, SW, RC, FREE, STEP, SCR, OUT = sys.argv[1:8]
WT, SCR, OUT, FREE, STEP = Path(WT), Path(SCR), Path(OUT), int(FREE), int(STEP)
assert hashlib.sha256(WT.read_bytes()).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
table = [json.loads(x) for x in WT.read_text().splitlines()]
by_id = {r['window_id']: r for r in table}
standin = [by_id[w.strip()] for w in Path(SW).read_text().splitlines() if w.strip()]
receipt = json.loads(Path(RC).read_text())
SCR.mkdir(parents=True, exist_ok=False)
F_R, F_N2 = 2996460, {'with O': 3299254, 'without O': 3150786}   # outputs/N0_FORWARDS_20261207.txt
lines = []


def say(text):
    lines.append(text); print(text, flush=True)


def nl(r):
    return len(r['roster']) - 1, len(r['outside'])


def build(page, windows, case, main=False):
    """case: rows (N1 keys, no landed rows), N1 (1 object), N1b (n objects), N2L (landed only, one row per window, n + L)."""
    path = SCR / f'{case}_{page}.sqlite'
    db = sqlite3.connect(path)
    db.execute(f'PRAGMA page_size={page}')
    db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
    db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    if not main:
        db.execute('CREATE TABLE landed (window_id TEXT,key TEXT,objects BLOB,dxy BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    db.executemany('INSERT INTO metadata VALUES (?,?)', [(f'k{i:02d}', 'x' * 120) for i in range(16)])
    db.commit()
    assert db.execute('PRAGMA page_size').fetchone()[0] == page
    base = path.stat().st_size
    n_rows = n_land = objects = 0
    for r in windows:
        n, L = nl(r)
        w = r['window_id']
        if case == 'N2L':
            m = n + L
            db.execute('INSERT INTO landed VALUES (?,?,?,?)', (w, 'N2:window', os.urandom(8 * m), os.urandom(168 * m)))
            n_land += 1; objects += m
        else:
            keys = [f'N1b:{q}' for q in range(n * L)] if case == 'N1b' else [f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)]
            m = {'rows': 0, 'N1': 1, 'N1b': n}[case]
            for k in keys:
                db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (w, k, 0, os.urandom(2880), os.urandom(48)))
                n_rows += 1
                if m:
                    db.execute('INSERT INTO landed VALUES (?,?,?,?)', (w, k, os.urandom(8 * m), os.urandom(168 * m)))
                    n_land += 1; objects += m
        db.commit()
    db.close()
    size = path.stat().st_size
    path.unlink()
    return dict(size=size, base=base, rows=n_rows, landed_rows=n_land, objects=objects)


say(f'window table {WT.name} windows {len(table)}; stand-in windows {len(standin)}; sample every {STEP}th window')
nmax = max(nl(r)[0] for r in table)
s_nl = sum(nl(r)[0] * nl(r)[1] for r in table)
s_nnl = sum(nl(r)[0] ** 2 * nl(r)[1] for r in table)
s_n2 = sum(sum(nl(r)) for r in table)
assert s_nl == F_R, s_nl
say(f'full table: sum n*L {s_nl} (= N1 and N1b forwards), sum n*n*L {s_nnl} (N1b landed objects), sum n+L {s_n2}, max n {nmax}')
for page, xmax in ((4096, (4096 - 12) * 64 // 255 - 23), (65536, (65536 - 12) * 64 // 255 - 23)):
    big = sum(nl(r)[0] * nl(r)[1] for r in table if 176 * nl(r)[0] + 40 > xmax)
    say(f'page {page}: index b-tree max local payload {xmax} B; N1b forwards whose landed row exceeds it {big} ({100 * big / s_nl:.2f}%)')

assert sum(nl(r)[0] * nl(r)[1] for r in standin) == receipt['arms']['N1b_0.1']['rows']
say('model check, stand-in windows in run order, whole-file bytes (simulated / stand-in receipt at 4096):')
for page in (4096, 65536):
    for case, arm in (('rows', 'N1_0'), ('N1', 'N1_0.1'), ('N1b', 'N1b_0.1')):
        got = build(page, standin, case)
        meas = receipt['arms'][arm]['sqlite_bytes']
        tail = f' measured {meas} ratio {got["size"] / meas:.4f}' if page == 4096 else ' (compare with stand-in r4)'
        say(f'  page {page} case {case} ({arm}) rows {got["rows"]} simulated {got["size"]}{tail}')

sample = table[::STEP]
smp_nl = sum(nl(r)[0] * nl(r)[1] for r in sample)
smp_nnl = sum(nl(r)[0] ** 2 * nl(r)[1] for r in sample)
say(f'sample: {len(sample)} windows, sum n*L {smp_nl}, sum n*n*L {smp_nnl}; mean N1b objects per forward sample {smp_nnl / smp_nl:.2f} full {s_nnl / s_nl:.2f}')
per_seed = {}
for page in (4096, 65536):
    g = {c: build(page, sample, c) for c in ('rows', 'N1', 'N1b', 'N2L')}
    c_rows = (g['rows']['size'] - g['rows']['base']) / g['rows']['rows']
    c_n1 = (g['N1']['size'] - g['N1']['base']) / g['N1']['rows']
    b_obj = (g['N1b']['size'] - g['N1b']['base'] - g['N1b']['rows'] * c_rows) / g['N1b']['objects']
    c_n1b = (g['N1b']['size'] - g['N1b']['base']) / g['N1b']['rows']
    b_n2w = (g['N2L']['size'] - g['N2L']['base']) / g['N2L']['landed_rows']
    say(f'page {page}: bytes per row rows-only {c_rows:.1f}, N1 {c_n1:.1f}, N1b {c_n1b:.1f} (sample mix); '
        f'N1b landed bytes per object {b_obj:.1f}; N2 landed bytes per window {b_n2w:.1f}')
    n1 = F_R * c_n1
    n1b = F_R * c_rows + s_nnl * b_obj
    for o, f2 in F_N2.items():
        n2 = f2 * c_rows + len(table) * b_n2w
        gate_r, gate_v = F_R * c_rows, f2 * c_rows
        a = n1 + n1b + 2 * n2 + gate_r + gate_v
        b = a + 3 * (n1 + n1b)
        a0 = (3 * F_R + 3 * f2) * c_rows
        per_seed[(page, o)] = (a, b)
        say(f'  page {page} N2 {o}: per seed GB: N1 {n1 / 1e9:.2f} N1b {n1b / 1e9:.2f} N2 each {n2 / 1e9:.2f} gate R {gate_r / 1e9:.2f} '
            f'gate V {gate_v / 1e9:.2f} | option A {a / 1e9:.2f} (without landed {a0 / 1e9:.2f}) | option B {b / 1e9:.2f}')
say(f'133 /mnt/p5plus free {FREE} B = {FREE / 1e9:.2f} GB (launch_standin_04, 01:18:47; the 07 ledger is still writing there)')
for (page, o), (a, b) in per_seed.items():
    say(f'page {page} N2 {o}: option A {"fits" if a < FREE else "does not fit"} in that free space ({a / 1e9:.2f} GB); '
        f'option B {"fits" if b < FREE else "does not fit"} ({b / 1e9:.2f} GB)')
SCR.rmdir()
OUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
