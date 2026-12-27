"""Research 11, SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219 (aab9520c) section 5: readings from rows already on 243. No forward pass, no labels, every input read-only.
Usage: python -B tables4.py <out folder, new> [processes]
Prints and stores counts, differences, scores and same / not same; never a coordinate, never an object identifier."""
import hashlib, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from compare4 import differ, formal_rows, meta, ro, zero_rows

J = Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'); SHARDS = [s['name'] for s in json.loads((J / 'shards/SHARDS.json').read_text())['shards']]
CFG = {'N1': json.loads((J / 'code/config_N1_02.json').read_text()), 'N2': json.loads((J / 'switch_n2_06/config_N2_06.json').read_text())}
Q = ('0.5', '0.9', '0.99', '0.999', '0.9999')


def done(product, seed, n):  # run folder and per-row table of one shard, the digest of the table as its check recorded it
    _, tag, cid = (J / f'done/{product}_{seed}_{n}').read_text().split(); r = json.loads((J / f'checks/{cid}.json').read_text()); p = J / f'checks/{cid}.npz'
    assert r['exit'] == 0 and hashlib.sha256(p.read_bytes()).hexdigest() == r['npz_sha256'] and Path(r['run']).name == tag; return J / 'runs' / tag, p


def per_row(product, seed):
    z = {k: [] for k in ('window', 'key', 'max_m', 'max_m_first30', 'max_score', 'same_first_choice', 'shard')}
    for n in SHARDS:
        a = np.load(done(product, seed, n)[1])
        for k in a.files: z[k].append(a[k])
        z['shard'].append(np.full(len(a['key']), n))
    z = {k: np.concatenate(v) for k, v in z.items()}; z['same_first_choice'] = z['same_first_choice'].astype(bool); return z


def whole(product, seed, z):
    t = json.loads((J / f'totals/{product}_{seed}.json').read_text()); line = z['max_m_first30'] > 1e-4; odd = (z['max_m'] > 1e-3) | ~z['same_first_choice']
    assert (t['rows'], t['over_1e3_rows'], t['over_1e4_rows'], t['top_differs_rows'], t['max_score'], t['failing_windows']) == (len(line), int((z['max_m'] > 1e-3).sum()), int((z['max_m'] > 1e-4).sum()), int((~z['same_first_choice']).sum()), float(z['max_score'].max()), sorted(set(z['window'][odd].tolist()))), 'not the totals on record'
    return dict(rows=len(line), first30_over_1e4_rows=int(line.sum()), first30_over_1e4_windows=len(set(z['window'][line].tolist())), windows_with_rows=len(set(z['window'].tolist())), first30_max_m=float(z['max_m_first30'].max()), other_first_choice_rows=int((~z['same_first_choice']).sum()), other_first_choice_windows=sorted(set(z['window'][~z['same_first_choice']].tolist())),
                score_max=float(z['max_score'].max()), score_quantiles={q: float(np.quantile(z['max_score'], float(q))) for q in Q}, windows_over_gate_line_or_other_choice=sorted(set(z['window'][odd].tolist())), windows_first30_over_1e4=sorted(set(z['window'][line].tolist())))


def choice_rows(product, seed, z):
    c = CFG[product]['seeds'][str(seed)]; f = ro(Path(c['formal']) / 'predictions.sqlite'); assert meta(f)['checkpoint_sha256'] == c['weight_sha256']; r = []
    for i in np.flatnonzero(~z['same_first_choice']).tolist():
        w, k = str(z['window'][i]), str(z['key'][i]); a = zero_rows(ro(done(product, seed, str(z['shard'][i]))[0] / f'{product}_0.sqlite'), w)[k]; b = formal_rows(f, w)['S0' if product == 'N1' else k]
        xa, xb, sa, sb = np.frombuffer(a[1], '<f8').reshape(6, 30, 2), np.frombuffer(b[1], '<f8').reshape(6, 30, 2), np.frombuffer(a[2], '<f8'), np.frombuffer(b[2], '<f8'); assert a[0] != b[0]
        rank = lambda s, m: int((s > s[m]).sum()) + 1; dist = lambda p, q: float(np.sqrt(((p - q) ** 2).sum(-1)).mean())
        r.append(dict(window=w, key=k, shard=str(z['shard'][i]), formal_choice=b[0], zero_choice=a[0], formal_scores=sb.tolist(), zero_scores=sa.tolist(), rank_in_formal=dict(formal_choice=rank(sb, b[0]), zero_choice=rank(sb, a[0])), rank_in_zero=dict(formal_choice=rank(sa, b[0]), zero_choice=rank(sa, a[0])),
                      score_gap_units_of_2_24=dict(formal=float((sb[b[0]] - sb[a[0]]) * 2 ** 24), zero=float((sa[a[0]] - sa[b[0]]) * 2 ** 24)), mean_distance_first30_m=dict(formal_choice_in_formal_to_zero_choice_in_zero=dist(xb[b[0]], xa[a[0]]), between_the_two_modes_in_formal=dist(xb[b[0]], xb[a[0]]), same_mode_formal_to_zero=dist(xb[b[0]], xa[b[0]]))))
    return r


def bytes_of(n):  # one shard of N2 06 against the formal ledger, same action, stored bytes
    run, _ = done('N2', 20261006, n); db, f = ro(run / 'N2_0.sqlite'), ro(Path(CFG['N2']['seeds']['20261006']['formal']) / 'predictions.sqlite'); t = dict(shard=n, windows=0, windows_all_same=0, rows=0, same_bytes=0, rows_with_other_path_bytes=0, rows_with_other_score_bytes=0, differ_in_bytes_but_not_in_value=0, other_first_choice=0)
    for w in (J / f'shards/{n}.txt').read_text().split():
        a, b = zero_rows(db, w), formal_rows(f, w); assert set(a) == {k for k in b if not k.startswith('O:')} and a; q = differ([(a[k], b[k]) for k in a]); t['windows'] += 1; t['windows_all_same'] += q['rows'] == q['same_bytes']
        for k in ('rows', 'same_bytes', 'rows_with_other_path_bytes', 'rows_with_other_score_bytes', 'differ_in_bytes_but_not_in_value', 'other_first_choice'): t[k] += q[k]
    return t


def main():
    out = Path(sys.argv[1]); out.mkdir(); res = {}; z = {('N2', 20261006): per_row('N2', 20261006), **{('N1', s): per_row('N1', s) for s in (20261006, 20261007, 20261008)}}
    for k, v in z.items(): res['%s_%d' % k] = whole(*k, v); print('WHOLE', k, json.dumps({a: b for a, b in res['%s_%d' % k].items() if not isinstance(b, list)}), flush=True)
    res['other_first_choice'] = {'N1_20261008': choice_rows('N1', 20261008, z[('N1', 20261008)]), 'N2_20261006': choice_rows('N2', 20261006, z[('N2', 20261006)])}
    for k, v in res['other_first_choice'].items(): print('CHOICE', k, len(v), flush=True); [print('  ', json.dumps(r), flush=True) for r in v]
    x = z[('N2', 20261006)]; i = np.flatnonzero((x['window'] == 'f9ddd18263a72c3b') & ((x['max_m'] > 1e-3) | ~x['same_first_choice'])); keys = [str(x['key'][j]) for j in i]; f = ro(Path(CFG['N2']['seeds']['20261006']['formal']) / 'predictions.sqlite')
    got = [f.execute('SELECT outgoing, incoming FROM predictions WHERE window_id=? AND action=?', ('f9ddd18263a72c3b', k)).fetchone() for k in keys]
    res['shard17_three_rows'] = dict(rows=len(keys), kinds=[k.split(':')[0] for k in keys], incoming_present=[g[1] is not None for g in got], distinct_incoming=len({g[1] for g in got}), distinct_outgoing=len({g[0] for g in got}), same_slot=len({k.split(':')[1] for k in keys}) == 1); print('SHARD17', json.dumps(res['shard17_three_rows']), flush=True)
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as p: parts = p.map(bytes_of, SHARDS, chunksize=1)
    tot = {k: sum(q[k] for q in parts) for k in parts[0] if k != 'shard'}; assert tot['rows'] == CFG['N2']['expected_rows'] and tot['windows'] == 5858 and tot['other_first_choice'] == res['N2_20261006']['other_first_choice_rows']
    res['N2_20261006_bytes_against_formal'] = tot; print('BYTES', json.dumps(tot), flush=True); (out / 'tables.json').open('x').write(json.dumps(res, indent=1)); print('TABLES4_END rc=0', flush=True)


if __name__ == '__main__': main()
