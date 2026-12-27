# -*- coding: utf-8 -*-
"""Research 11, SUPP_KEYAN11_243_NDPNET_TABLES2_20261220 (6f176f41) section 2: tables one to four from rows already on 243. No forward pass, no labels, every input read-only.
Usage: python -B tables5.py ledger <seed> <out.json, new> [processes]    table one (ledger census) and table two (zero-amplitude rows) of one seed
       python -B tables5.py rows <out.json, new>                         tables three and four
Distance: mean over the first 30 frames of the Euclidean distance, mm. First choice: the first largest of the scores stored in the row itself.
Table one: differences to the largest score of the row in five nested steps; a row is a tie of a step when more than one mode lies within it; its span is the largest distance between two modes within the step.
Prints and stores counts, differences, quantiles, scores of single rows; never a coordinate, never an object or an action key."""
import json, os, sys, time
from contextlib import nullcontext
from multiprocessing import Lock, Pool
from pathlib import Path
import numpy as np
from compare4 import meta, ro

M = Path('/mnt/disk1/thsxw'); J, E, S8 = M / 'cl1180_ndpnet_n1zero243', M / 'ndpnet_densetnt_evalprep_20261203', M / 'ndpnet_densetnt_evalprep_20261203_s08_20261211'; F4, RP = M / 'k11_ndp_fourwin_20261219', M / 'k11_ndp_replay_20261219/real/runs'
OWN = Path(__file__).resolve().parent.parent; WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND


def guard(event, a):  # any write outside the own folder is refused
    if event == 'open' and (a[2] or 0) & WRITE: p = a[0]
    elif event in ('os.mkdir', 'os.remove', 'os.rmdir', 'os.truncate', 'os.rename', 'os.link', 'os.symlink', 'os.chmod', 'shutil.rmtree'): p = a[0]
    elif event == 'sqlite3.connect' and 'mode=ro' not in os.fsdecode(a[0]): p = a[0]
    else: return
    if isinstance(p, int) or os.path.abspath(os.fsdecode(p)) == '/dev/null' or (os.path.abspath(os.fsdecode(p)) + '/').startswith(str(OWN) + '/'): return
    raise PermissionError(f'write outside the own folder: {os.fsdecode(p)}')


sys.addaudithook(guard)
PATH07 = '/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007'
FORMAL = {20261006: E / 'ledger_ndpnet_20261006', 20261008: S8 / 'ledger_ndpnet_20261008'}
if (OWN / 'ALLOW_07.txt').is_file() and PATH07 in (OWN / 'ALLOW_07.txt').read_text(encoding='utf-8'): FORMAL[20261007] = Path(PATH07)  # outside the access block: read after the owner's word, not before
WEIGHT = {20261006: 'acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b', 20261007: '6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e', 20261008: '91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17'}
SHARDS = [s['name'] for s in json.loads((J / 'shards/SHARDS.json').read_text())['shards']] if (J / 'shards/SHARDS.json').exists() else []
U = 2.0 ** -24; STEPS = (('0', 0.0), ('2 units of 2^-24', 2 * U), ('4 units of 2^-24', 4 * U), ('2e-6', 2e-6), ('1e-4', 1e-4)); KINDS = ('S0', 'D', 'R', 'other'); ROOT2 = float(np.sqrt(2)); WINDOWS = 5858


def kind(k): p = k.split(':')[0]; return p if p in ('S0', 'D', 'R') else 'other'


def first_choice(s): return np.argmax(s, axis=-1)  # numpy returns the first of equal largest values


def dist(a, b): return np.sqrt(((a - b) ** 2).sum(-1)).mean(-1) * 1e3  # (..., 30, 2) -> mm


def pick(xy, m): return xy[np.arange(len(m)), m]


def census(s, xy):
    """s (n, 6), xy (n, 6, 30, 2) of one window -> per step: (row numbers, spans in mm)"""
    d = s.max(1, keepdims=True) - s; wide = np.flatnonzero((d <= STEPS[-1][1]).sum(1) > 1); p = xy[wide]; pair = dist(p[:, :, None], p[:, None]) if len(wide) else np.zeros((0, 6, 6)); out = []
    for _, t in STEPS:
        i = d[wide] <= t; tie = i.sum(1) > 1; out.append((wide[tie], np.where(i[:, :, None] & i[:, None], pair, 0.0).max((1, 2))[tie]))
    return out


def formal_window(db, w):
    r = db.execute('SELECT action, top_index, xy60, scores FROM predictions WHERE window_id=? ORDER BY action', (w,)).fetchall()
    assert r and all(len(x[2]) == 5760 and len(x[3]) == 48 for x in r)
    return [x[0] for x in r], np.array([x[1] for x in r]), np.frombuffer(b''.join(x[2] for x in r), '<f8').reshape(-1, 6, 60, 2), np.frombuffer(b''.join(x[3] for x in r), '<f8').reshape(-1, 6)


def zero_window(db, w):
    r = db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=? ORDER BY key', (w,)).fetchall(); assert all(len(x[2]) == 2880 and len(x[3]) == 48 for x in r)
    return [x[0] for x in r], np.array([x[1] for x in r], int), np.frombuffer(b''.join(x[2] for x in r), '<f8').reshape(-1, 6, 30, 2), np.frombuffer(b''.join(x[3] for x in r), '<f8').reshape(-1, 6)


def compare_rows(xa, sa, xb, sb):
    """first choice of each side by its own scores -> distance mm, same first choice, largest difference of one coordinate over six modes in mm"""
    a, b = first_choice(sa), first_choice(sb); return dist(pick(xa, a), pick(xb, b)), a == b, np.abs(xa - xb).reshape(len(xa), -1).max(1) * 1e3


def zero_run(product, seed, n): tag = (J / f'done/{product}_{seed}_{n}').read_text().split()[1]; return ro(J / 'runs' / tag / f'{product}_0.sqlite')


LOCK = None  # set in the pool: one process at a time reads a whole file from the disk, the rows are then taken from memory


def set_lock(k): global LOCK; LOCK = k


def warm(product, seed, n):
    p = J / 'runs' / (J / f'done/{product}_{seed}_{n}').read_text().split()[1] / f'{product}_0.sqlite'
    with LOCK or nullcontext(), p.open('rb') as f:
        while f.read(16 << 20): pass


def shard(job):
    seed, n = job; [warm(p, seed, n) for p in (('N1', 'N2') if seed == 20261006 else ('N1',))]; r = dict(rows={k: 0 for k in KINDS}, windows=0, top_not_first=0, zero_top_not_first=0, not_float32=0, score_min=9.0, score_max=-9.0, ties=[], n1=[], n2=[], known=[], bound_broken=0, same_choice_rows={'N1': 0, 'N2': 0}, other_choice_rows={'N1': 0, 'N2': 0}, s0_copy_differs=0)
    f = ro(FORMAL[seed] / 'predictions.sqlite') if seed in FORMAL else None; z1 = zero_run('N1', seed, n); z2 = zero_run('N2', seed, n) if seed == 20261006 else None
    if f: assert meta(f)['checkpoint_sha256'] == WEIGHT[seed] and meta(f)['seed'] == seed
    assert meta(z1)['checkpoint_sha256'] == WEIGHT[seed]; c = np.load(J / f's0/formal_s0_{seed}.npz'); cw = {w: i for i, w in enumerate(c['windows'].tolist())}; cx, cs, ct = c['xy'], c['scores'], c['top']
    for w in (J / f'shards/{n}.txt').read_text().split():
        i = cw[w]; r['windows'] += 1
        if f: keys, top, x60, s = formal_window(f, w); x = x60[:, :, :30]; q = keys.index('S0'); r['s0_copy_differs'] += not (x60[q].tobytes() == cx[i].tobytes() and s[q].tobytes() == cs[i].tobytes() and top[q] == ct[i])
        else: keys, top, x, s, q = ['S0'], ct[i:i + 1].astype(int), cx[i:i + 1, :, :30], cs[i:i + 1], 0  # the S0 rows alone, as extracted from the ledger for the original job
        g = np.array([KINDS.index(kind(k)) for k in keys])
        for a, k in enumerate(KINDS): r['rows'][k] += int((g == a).sum())
        r['top_not_first'] += int((top != first_choice(s)).sum()); r['not_float32'] += int((s.astype('f4').astype('f8') != s).sum()); r['score_min'] = min(r['score_min'], float(s.min())); r['score_max'] = max(r['score_max'], float(s.max()))
        for t, (rows, span) in enumerate(census(s, x)):
            if len(rows): r['ties'].append((t, w, g[rows].astype('i1'), span))
        for p, z in (('N1', z1), ('N2', z2)):
            if z is None: continue
            zk, zt, zx, zs = zero_window(z, w)
            if not zk: assert p == 'N1'; continue
            r['zero_top_not_first'] += int((zt != first_choice(zs)).sum())
            if p == 'N1': fx, fs = np.repeat(x[q:q + 1], len(zk), 0), np.repeat(s[q:q + 1], len(zk), 0)
            else: at = {k: j for j, k in enumerate(keys)}; assert set(keys) - set(zk) == {k for k in keys if k.startswith('O:')} and set(zk) <= set(keys); j = [at[k] for k in zk]; fx, fs = x[j], s[j]
            d, same, m = compare_rows(fx, fs, zx, zs); r['bound_broken'] += int((d[same] > ROOT2 * m[same] * (1 + 1e-12)).sum()); r['same_choice_rows'][p] += int(same.sum()); r['other_choice_rows'][p] += int((~same).sum()); r['known'] += [(p, w, zk[j], float(d[j])) for j in np.flatnonzero(~same)]
            if p == 'N1': r['n1'].append((w, len(zk), float(d.max())))
            else: zg = np.array([kind(k) for k in zk]); assert set(zg.tolist()) <= {'S0', 'D', 'R'}; r['n2'].append((w, *(float(d[zg == k].max()) if (zg == k).any() else float('nan') for k in ('S0', 'R', 'D'))))
    return r


def spread(v, over, base=None):  # base: number of windows the mean is also taken over, the missing ones as 0
    v = np.asarray(v, float); o = dict(n=len(v), mean=float(v.mean()), median=float(np.median(v)), q90=float(np.quantile(v, .9)), q99=float(np.quantile(v, .99)), largest=float(v.max()), over={f'{t:g} mm': int((v > t).sum()) for t in over}) if len(v) else dict(n=0)
    if base: full = np.concatenate([v, np.zeros(base - len(v))]); o['over_all_windows'] = dict(n=base, mean=float(full.mean()), median=float(np.median(full)), q90=float(np.quantile(full, .9)), q99=float(np.quantile(full, .99)))
    return o


def gather(seed, parts):
    tot = lambda k: sum(p[k] for p in parts); out = dict(seed=seed, ledger='all rows' if seed in FORMAL else 'S0 rows alone: the ledger itself is outside the access block', rows={k: sum(p['rows'][k] for p in parts) for k in KINDS}, windows=tot('windows'), score_type='float64 in the ledger', scores_not_exact_in_float32=tot('not_float32'), score_min=min(p['score_min'] for p in parts), score_max=max(p['score_max'] for p in parts),
               rows_where_stored_first_choice_is_not_the_first_largest=dict(ledger=tot('top_not_first'), zero=tot('zero_top_not_first')), s0_copy_differs=tot('s0_copy_differs'), distance_above_root2_bound=tot('bound_broken'), zero_rows_same_first_choice={p: sum(q['same_choice_rows'][p] for q in parts) for p in ('N1', 'N2')}, zero_rows_other_first_choice={p: sum(q['other_choice_rows'][p] for q in parts) for p in ('N1', 'N2')})
    out['rows_all'] = sum(out['rows'].values()); ties = [t for p in parts for t in p['ties']]; out['table_one'] = {}
    for a, (name, _) in enumerate(STEPS):
        t = [x for x in ties if x[0] == a]; g = np.concatenate([x[2] for x in t]) if t else np.zeros(0, 'i1'); v = np.concatenate([x[3] for x in t]) if t else np.zeros(0)
        out['table_one'][name] = dict(rows=len(v), windows=len(t), by_kind={k: dict(rows=int((g == b).sum()), windows=sum(bool((x[2] == b).any()) for x in t), span_mm=spread(v[g == b], (1, 10, 100))) for b, k in enumerate(KINDS)}, span_mm=spread(v, (1, 10, 100)))
    n1 = [x for p in parts for x in p['n1']]; out['table_two_N1'] = dict(rows=sum(x[1] for x in n1), windows_with_rows=len(n1), largest_distance_mm=spread([x[2] for x in n1], (0.1, 1), WINDOWS)); n2 = [x for p in parts for x in p['n2']]
    if n2:
        a = np.array([x[1:] for x in n2]); assert not np.isnan(a[:, 0]).any(); full = np.nan_to_num(a); out['table_two_N2'] = dict(windows=len(a), windows_without_R=int(np.isnan(a[:, 1]).sum()), windows_without_D=int(np.isnan(a[:, 2]).sum()), **{k: spread(full[:, b], (1, 10, 100)) for b, k in enumerate(('S0', 'R_largest', 'D_largest'))}, S0_plus_R_largest=spread(full[:, 0] + full[:, 1], (1, 10, 100)))
    return out, [x for p in parts for x in p['known']]


def total_agrees(db, rows):  # rows read by kind against the number the database itself counts
    n = db.execute('SELECT COUNT(*) FROM predictions').fetchone()[0]; return n, n == sum(rows.values())


def against_earlier(out, known):
    """what the readings must agree with: the windows, the row totals of the original zero jobs, and the 22 distances of the earlier reading"""
    e = json.loads((F4 / 'tables/tables.json').read_text()); seed = out['seed']; assert out['windows'] == WINDOWS and out['rows']['S0'] == WINDOWS and out['table_two_N1']['rows'] == e[f'N1_{seed}']['rows'] and out['table_two_N1']['windows_with_rows'] == e[f'N1_{seed}']['windows_with_rows'], 'totals'
    assert out['distance_above_root2_bound'] == 0 and out['s0_copy_differs'] == 0 and out['zero_rows_other_first_choice']['N1'] == e[f'N1_{seed}']['other_first_choice_rows'], 'bound, S0 copy or first choices'
    if 'table_two_N2' in out: assert out['rows']['S0'] + out['rows']['D'] + out['rows']['R'] == e['N2_20261006']['rows'] and out['zero_rows_other_first_choice']['N2'] == e['N2_20261006']['other_first_choice_rows'] and out['table_two_N2']['windows'] == WINDOWS, 'N2 totals'
    n = 0
    for p in ('N1', 'N2'):
        want = {(r['window'], r['key']): r['mean_distance_first30_m']['formal_choice_in_formal_to_zero_choice_in_zero'] * 1e3 for r in e['other_first_choice'].get(f'{p}_{seed}', [])}; got = {(w, k): d for q, w, k, d in known if q == p}
        if p == 'N2' and seed != 20261006: continue
        assert set(got) == set(want) and all(abs(got[k] - want[k]) <= 1e-9 * max(1, want[k]) for k in want), f'distances of the rows with another first choice, {p}'; n += len(want)
    return n


def three():  # the one row of the strict formal run of shard 18 with another first choice than the ledger
    w = '76f1bc45d2c38b32'; a, b = formal_window(ro(F4 / 's18/runs/F1/predictions.sqlite'), w), formal_window(ro(FORMAL[20261008] / 'predictions.sqlite'), w); assert a[0] == b[0]; fa, fb = first_choice(a[3]), first_choice(b[3]); i = np.flatnonzero(fa != fb); assert len(i) == 1 and (fa == a[1]).all() and (fb == b[1]).all(); i = int(i[0]); xa, xb = a[2][i, :, :30], b[2][i, :, :30]; gap = lambda s: float((np.sort(s)[-1] - np.sort(s)[-2]) / U)
    return dict(rows_of_the_window=len(a[0]), rows_with_other_first_choice=1, kind=kind(a[0][i]), scores_strict=a[3][i].tolist(), scores_ledger=b[3][i].tolist(), first_choice_strict=int(fa[i]), first_choice_ledger=int(fb[i]), top_two_gap_units=dict(strict=gap(a[3][i]), ledger=gap(b[3][i])), score_difference_units=[float(v) for v in (a[3][i] - b[3][i]) / U],
                first_choices_apart_mm=float(dist(xa[fa[i]], xb[fb[i]])), same_mode_apart_mm=[float(dist(xa[m], xb[m])) for m in range(6)], same_mode_largest_coordinate_mm=[float(np.abs(xa[m] - xb[m]).max() * 1e3) for m in range(6)], two_modes_apart_within_ledger_mm=float(dist(xb[fa[i]], xb[fb[i]])))


def full60(run, w, keys):  # zero-amplitude run: frames 1-30 in rows, 31-60 in tail
    db = ro(run); k, _, x, s = zero_window(db, w); t = dict(db.execute('SELECT key, xy FROM tail WHERE window_id=?', (w,))); assert set(k) == set(t) and all(len(v) == 2880 for v in t.values()); at = {a: i for i, a in enumerate(k)}
    return {a: (np.concatenate([x[at[a]], np.frombuffer(t[a], '<f8').reshape(6, 30, 2)], 1), s[at[a]]) for a in keys}


def pairs_of(v):  # nine results of one row, (9, 6, 60, 2) -> largest difference of one coordinate per pair and mode, mm
    a, b = np.triu_indices(len(v), 1); d = np.abs(v[a] - v[b]).max(-1) * 1e3; return a, b, d  # d (36, 6, 60)


def four():
    w = 'f9ddd18263a72c3b'; f = ro(FORMAL[20261006] / 'predictions.sqlite'); fk, _, fx, fs = formal_window(f, w); at = {k: i for i, k in enumerate(fk)}; tag = (J / 'done/N2_20261006_s17').read_text().split()[1]; runs = {'original batch': J / 'runs' / tag / 'N2_0.sqlite', **{t: RP / t / 'N2_0.sqlite' for t in ('A1', 'A2', 'A3', 'C17_1', 'C17_2', 'C17_3')}, 'strict': F4 / 's17/runs/Z1/N2_0.sqlite'}
    zk, _, zx, _ = zero_window(ro(runs['original batch']), w); j = [at[k] for k in zk]; whole = full60(runs['original batch'], w, zk); d60 = np.array([np.abs(whole[k][0] - fx[at[k]]).max() for k in zk]); same = np.array([first_choice(whole[k][1]) == first_choice(fs[at[k]]) for k in zk]); odd = [zk[i] for i in np.flatnonzero((d60 > 1e-3) | ~same)]; assert len(odd) == 3
    names = ['formal ledger', *runs]; got = {n: full60(p, w, odd) for n, p in runs.items()}; st = formal_window(ro(F4 / 's17/runs/F1/predictions.sqlite'), w); s_at = {k: i for i, k in enumerate(st[0])}; strict_formal_same = all(st[2][s_at[k]].tobytes() == got['strict'][k][0].tobytes() for k in odd); rows = []
    for k in odd:
        v = np.stack([fx[at[k]]] + [got[n][k][0] for n in names[1:]]); a, b, d = pairs_of(v); h = d[:, :, :30].max((1, 2)); i = int(h.argmax()); m = int(d[i, :, :30].max(1).argmax()); z = d.max((1, 2)); top = np.array([int(first_choice(fs[at[k]]))] + [int(first_choice(got[n][k][1])) for n in names[1:]])
        rows.append(dict(kind=kind(k), pairs=[f'{names[p]} | {names[q]}' for p, q in zip(a, b)], first30_mm=h.tolist(), sixty_mm=z.tolist(), largest_by_mode_first30_mm=d[:, :, :30].max((0, 2)).tolist(), largest_by_mode_sixty_mm=d.max((0, 2)).tolist(), by_pair_and_mode_first30_mm=d[:, :, :30].max(2).tolist(),
                         farthest_pair=f'{names[a[i]]} | {names[b[i]]}', mode_of_the_largest=m, by_frame_all_modes_mm=d[i, :, :30].max(0).tolist(), by_frame_that_mode_mm=d[i, m, :30].tolist(), by_frame_all_modes_sixty_mm=d[i].max(0).tolist(), by_frame_that_mode_sixty_mm=d[i, m].tolist(), distinct_results=len({x.tobytes() for x in v}), first_choices_all_the_same=len(set(top.tolist())) == 1))
    inc = dict(f.execute('SELECT action, incoming FROM predictions WHERE window_id=?', (w,)).fetchall()); obj = {inc[k] for k in odd}; assert len(obj) == 1 and None not in obj; obj = obj.pop(); m30 = np.abs(zx - fx[j][:, :, :30]).reshape(len(zk), -1).max(1) * 1e3; m60 = d60 * 1e3; ins = np.array([inc[k] == obj for k in zk]); med = lambda v: dict(rows=len(v), median=float(np.median(v)), largest=float(v.max()))
    return dict(results=names, strict_formal_run_same_bytes_as_strict_zero_run=bool(strict_formal_same), rows=rows, same_incoming_object=dict(rows_in_the_ledger=sum(v == obj for v in inc.values()), kinds_in_the_ledger=sorted({kind(k) for k in fk if inc[k] == obj}), zero_rows=int(ins.sum()), odd_rows_among_them=sum(inc[k] == obj for k in odd), zero_to_ledger_first30_mm=dict(these=med(m30[ins]), others=med(m30[~ins])), zero_to_ledger_sixty_mm=dict(these=med(m60[ins]), others=med(m60[~ins]))))


def main():
    if sys.argv[1] == 'rows': res = dict(table_three=three(), table_four=four()); Path(sys.argv[2]).open('x').write(json.dumps(res, indent=1)); print('ROWS5_END rc=0', flush=True); return
    seed, t0 = int(sys.argv[2]), time.time(); parts = []
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 6, set_lock, (Lock(),)) as p:
        for i, r in enumerate(p.imap_unordered(shard, [(seed, n) for n in SHARDS], chunksize=1)): parts.append(r); print('SHARD', i + 1, 'of', len(SHARDS), round(time.time() - t0), 's', flush=True)
    out, known = gather(seed, parts); out['seconds'] = round(time.time() - t0)
    if seed in FORMAL: n, good = total_agrees(ro(FORMAL[seed] / 'predictions.sqlite'), out['rows']); out['rows_counted_by_the_database'] = n; assert good, f'the ledger has {n} rows, {out["rows_all"]} were read'
    out['known_distances_agree'] = against_earlier(out, known); Path(sys.argv[3]).open('x').write(json.dumps(out, indent=1)); print('LEDGER5_END', seed, 'rc=0', out['seconds'], 's', flush=True)


if __name__ == '__main__': main()
