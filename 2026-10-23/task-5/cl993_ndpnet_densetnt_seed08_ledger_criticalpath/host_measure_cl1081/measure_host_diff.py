"""CL1081 section 3: differences between the rows of 118 and the main ledger of 133, on stored rows. No forward, no label.

Usage: python -B measure_host_diff.py <out prefix (new)> <name>=<118 sqlite>,<133 rows .gz>,<expected rows> [...]
All differences: first 30 steps, world metres, six native modes not reordered, 118 minus 133, same window and action key.
Kinds by action key: S0, D, R, O. First choice = top_index of the 133 row (rows with another top_index on 118 are counted).
Per pair and kind:
  ITEM1  every row over 1e-3 m in any mode: window, key, largest |dx| or |dy|, its mode, step, axis, whether that mode is the
         first choice, the first choice's own largest difference and its mean displacement  (also in <prefix>_over.csv)
  ITEM2  first choice only, largest |dx| or |dy| over 30 steps per row: quantiles 0.5 0.9 0.99 0.999 1, rows over 1e-3 1e-2 1e-1 1 m
  ITEM3  windows with first-choice rows over 1e-3 m, and the number of such rows in each
  ITEM4  first choice only, Euclidean displacement averaged over 30 steps per row: same quantiles and counts
  EXTRA  per window the largest ITEM4 value over its R rows, averaged over the pair's windows (0 for windows without R rows), mm.
         By the triangle inequality |ADE(118 row) - ADE(133 row)| <= ITEM4 value for any label, so this bounds the change of
         the window maximum over the same R rows, averaged over windows.
Quantiles: numpy.quantile, linear. Controls on in-memory copies of one window: +2e-3 m on one coordinate of one first-choice
trajectory must be found by ITEM1 (right row, mode, step, axis) and add one to ITEM2; the same on another mode must add one
to ITEM1 and none to ITEM2; +2e-3 m on x over all 30 steps of a first choice must raise ITEM4 of that row to 2e-3 m.
"""
import csv, gzip, hashlib, json, sqlite3, struct, sys
from pathlib import Path
import numpy as np

QS, TH = (0.5, 0.9, 0.99, 0.999, 1.0), (1e-3, 1e-2, 1e-1, 1.0)
prefix = sys.argv[1]; txt = open(prefix + '.txt', 'x', encoding='utf-8', newline='\n'); over = open(prefix + '_over.csv', 'x', encoding='utf-8', newline='')
wr = csv.writer(over); wr.writerow('pair window_id key kind max_abs_m mode step axis mode_is_top top_index top_mode_max_abs_m top_mode_mean_disp_m'.split())


def say(*a):
    s = ' '.join(str(x) for x in a); print(s, file=txt); print(s)


def measure(A, B, top):
    """A, B [n,6,30,2]; top [n]. Returns per row: max, (mode, step, axis), first-choice max, first-choice mean displacement."""
    d = np.abs(A - B); n = len(d); flat = d.reshape(n, -1); arg = flat.argmax(1)
    loc = np.stack(np.unravel_index(arg, (6, 30, 2)), 1); t = np.arange(n)
    tm = d[t, top].reshape(n, -1).max(1); disp = np.linalg.norm((A - B)[t, top], axis=-1).mean(-1)
    return flat.max(1), loc, tm, disp


def stats(v):
    return dict(rows=len(v), quantiles_m={str(q): float(np.quantile(v, q)) for q in QS}, over={f'{t:g}': int((v > t).sum()) for t in TH})


bad = []
for spec in sys.argv[2:]:
    name, rest = spec.split('=', 1); db_path, gz_path, want = rest.rsplit(',', 2)
    ref = {}
    with gzip.open(gz_path, 'rb') as f:
        while True:
            lens = f.read(12)
            if not lens:
                break
            a, b, c = struct.unpack('<III', lens); body = f.read(a + b + c); h = json.loads(body[:a])
            ref.setdefault(h[3], {})[h[6]] = (h[10], np.frombuffer(body[a:a + b], '<f8').reshape(6, 60, 2)[:, :30])
    db = sqlite3.connect(f'file:{db_path}?mode=ro', uri=True)
    m118 = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
    kinds, mx, tmx, disp, wid, flips, controls = [], [], [], [], [], 0, None
    rows_over, seen = [], 0
    for w in sorted(ref):
        got = {k: (t, x) for k, t, x in db.execute('SELECT key, top_index, xy30 FROM rows WHERE window_id=?', (w,))}
        if set(got) != set(ref[w]):
            bad.append(f'{name} keys differ in {w}'); continue
        keys = sorted(got); A = np.stack([np.frombuffer(got[k][1], '<f8').reshape(6, 30, 2) for k in keys]); B = np.stack([ref[w][k][1] for k in keys])
        top = np.array([ref[w][k][0] for k in keys]); flips += sum(got[k][0] != ref[w][k][0] for k in keys)
        m, loc, t, e = measure(A, B, top); seen += len(keys)
        if controls is None and (m < 1e-4).all():
            i = len(keys) // 2; o = (top[i] + 1) % 6
            A1 = A.copy(); A1[i, top[i], 7, 1] += 2e-3; m1, l1, t1, _ = measure(A1, B, top)
            A2 = A.copy(); A2[i, o, 7, 1] += 2e-3; m2, l2, t2, _ = measure(A2, B, top)
            A3 = A.copy(); A3[i, top[i], :, 0] = B[i, top[i], :, 0] + 2e-3; A3[i, top[i], :, 1] = B[i, top[i], :, 1]; e3 = measure(A3, B, top)[3]
            n0, n1, n2 = (int((v > 1e-3).sum()) for v in (m, m1, m2)); k0, k1, k2 = (int((v > 1e-3).sum()) for v in (t, t1, t2))
            controls = {'first_choice_2e-3': n1 == n0 + 1 and k1 == k0 + 1 and list(l1[i]) == [top[i], 7, 1], 'other_mode_2e-3': n2 == n0 + 1 and k2 == k0 and list(l2[i]) == [o, 7, 1],
                        'mean_displacement_2e-3': abs(e3[i] - 2e-3) < 1e-9}
        for i in np.flatnonzero(m > 1e-3):
            k = keys[i]; rows_over.append([name, w, k, k.split(':')[0], float(m[i]), int(loc[i][0]), int(loc[i][1]), 'xy'[loc[i][2]], bool(loc[i][0] == top[i]), int(top[i]), float(t[i]), float(e[i])])
        kinds += [k.split(':')[0] for k in keys]; mx.append(m); tmx.append(t); disp.append(e); wid += [w] * len(keys)
    mx, tmx, disp, kinds, wid = np.concatenate(mx), np.concatenate(tmx), np.concatenate(disp), np.array(kinds), np.array(wid)
    say('PAIR', name, 'rows', seen, 'expected', want, 'windows', len(ref), 'seed', m118['seed'], 'weight', m118['checkpoint_sha256'][:12], 'first_choice_differs', flips)
    if seen != int(want):
        bad.append(f'{name} rows {seen}')
    for c, v in (controls or {'none': False}).items():
        say('CONTROL', name, c, 'counted as required' if v else 'NOT COUNTED')
        if not v:
            bad.append(f'{name} control {c}')
    for kd in ['ALL'] + sorted(set(kinds)):
        s = np.ones(len(kinds), bool) if kd == 'ALL' else kinds == kd
        say('ITEM0', name, kd, 'any_mode', json.dumps(stats(mx[s])))
        say('ITEM2', name, kd, 'first_choice_max_abs', json.dumps(stats(tmx[s]))); say('ITEM4', name, kd, 'first_choice_mean_displacement', json.dumps(stats(disp[s])))
        r = [x for x in rows_over if kd in ('ALL', x[3])]
        say('ITEM1_COUNT', name, kd, json.dumps(dict(rows_over=len(r), largest_in_first_choice=sum(x[8] for x in r), first_choice_over_too=sum(x[10] > 1e-3 for x in r), only_other_modes=sum(x[10] <= 1e-3 for x in r), steps={str(q): sum(x[6] == q for x in r) for q in sorted({x[6] for x in r})})))
    tw = sorted({w for w, v in zip(wid, tmx) if v > 1e-3})
    say('ITEM3', name, 'windows_with_first_choice_over_1e-3', len(tw), 'of', len(ref))
    for w in tw:
        s = wid == w; hit = s & (tmx > 1e-3); say('ITEM3_WINDOW', name, w, 'rows_over', int(hit.sum()), 'of', int(s.sum()), 'kinds', json.dumps({k: int((hit & (kinds == k)).sum()) for k in sorted(set(kinds[hit]))}), 'max_mean_disp_m', f'{disp[hit].max():.6g}')
    if 'R' in set(kinds):
        per = [disp[(wid == w) & (kinds == 'R')].max(initial=0.0) for w in sorted(ref)]; withR = [w for w in sorted(ref) if ((wid == w) & (kinds == 'R')).any()]
        say('EXTRA', name, 'windows', len(per), 'with_R', len(withR), 'mean_of_window_max_mean_disp_mm', f'{1000 * float(np.mean(per)):.4f}', 'over_windows_with_R_mm', f'{1000 * float(np.sum(per)) / len(withR):.4f}', 'windows_over_1mm', sum(v > 1e-3 for v in per), 'largest_mm', f'{1000 * max(per):.2f}')
    for r in sorted(rows_over, key=lambda x: -x[4]):
        wr.writerow(r); print('ITEM1', *r, file=txt)
    say('INPUTS', name, '118', hashlib.sha256(Path(db_path).read_bytes()).hexdigest(), '133', hashlib.sha256(Path(gz_path).read_bytes()).hexdigest())
say('SCRIPT', hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'numpy', np.__version__)
say('RESULT', 'PASS keys, row counts and controls' if not bad else f'FAIL {bad}')
sys.exit(0 if not bad else 1)
