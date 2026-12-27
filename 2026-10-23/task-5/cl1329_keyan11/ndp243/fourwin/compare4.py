"""Research 11, SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219 (aab9520c). Checks of one pass, and the three comparisons of one shard by stored bytes.
CPU, every input read-only, no labels. Prints counts and differences, never a coordinate.
Usage: python -B compare4.py check <shard.json> <pass name> <out.json, new>     keys, identity, weight, strict settings, audit of one pass
       python -B compare4.py compare <shard.json> <out.json, new>               the three comparisons and the class
shard.json: name, product (N1 or N2), seed, weight_sha256, bad, control, formal (folder of the formal ledger), orig (run folder of the original zero-amplitude job),
            entry_sha256 {F, Z}, passes {F1, F2, Z1, Z2: run folder}, receipts {same: strict receipt}
A row is the same when the stored first choice, the stored bytes of x and y of six modes over the first 30 frames and the stored bytes of the six scores are the same.
N2 rows are paired by action; N1 rows are paired with the S0 row of the same window. Exit 0; 2 keys, identity, weight, settings or audit."""
import hashlib, itertools, json, sqlite3, sys
from pathlib import Path
import numpy as np

WANT = {'use_deterministic_algorithms': True, 'warn_only': False, 'cudnn.deterministic': True, 'cudnn.benchmark': False, 'CUBLAS_WORKSPACE_CONFIG': ':4096:8', 'CUBLAS_WORKSPACE_CONFIG at process start': ':4096:8'}


def ro(p): return sqlite3.connect(f'file:{Path(p).as_posix()}?mode=ro', uri=True)


def meta(db): return {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}


def formal_rows(db, w):  # action -> (first choice, bytes of the first 30 frames, bytes of the scores)
    r = {}
    for k, t, x, s in db.execute('SELECT action, top_index, xy60, scores FROM predictions WHERE window_id=?', (w,)):
        assert len(x) == 5760 and len(s) == 48
        r[k] = (t, b''.join(x[m * 960:m * 960 + 480] for m in range(6)), bytes(s))
    return r


def zero_rows(db, w):
    r = {k: (t, bytes(x), bytes(s)) for k, t, x, s in db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}
    assert all(len(x) == 2880 and len(s) == 48 for _, x, s in r.values())
    return r


def differ(pairs):
    """pairs: list of (row a, row b). Same is decided on bytes; the sizes are read for the rows that are not the same."""
    q = dict(rows=len(pairs), same_bytes=0, other_first_choice=0, max_coordinate_m=0.0, max_score=0.0, differ_in_bytes_but_not_in_value=0, rows_with_other_path_bytes=0, rows_with_other_score_bytes=0)
    for a, b in pairs:
        if a == b: q['same_bytes'] += 1; continue
        d = float(np.abs(np.frombuffer(a[1], '<f8') - np.frombuffer(b[1], '<f8')).max()); s = float(np.abs(np.frombuffer(a[2], '<f8') - np.frombuffer(b[2], '<f8')).max())
        q['other_first_choice'] += a[0] != b[0]; q['max_coordinate_m'] = max(q['max_coordinate_m'], d); q['max_score'] = max(q['max_score'], s)
        q['rows_with_other_path_bytes'] += a[1] != b[1]; q['rows_with_other_score_bytes'] += a[2] != b[2]; q['differ_in_bytes_but_not_in_value'] += a[0] == b[0] and d == 0 and s == 0
    return q


def kind(t): return 'F' if t in ('F1', 'F2', 'formal') else 'Z'


def pair_up(ta, a, tb, b, product):
    """Rows of tag ta against rows of tag tb. Same kind, or N2: by key (formal rows without an N2 counterpart are the order controls O). N1 against formal: every zero row with the S0 row."""
    if kind(ta) == kind(tb):
        assert set(a) == set(b); return [(a[k], b[k]) for k in sorted(a)]
    if kind(ta) == 'F': return [(y, x) for x, y in pair_up(tb, b, ta, a, product)]
    if product == 'N1': return [(a[k], b['S0']) for k in sorted(a)]
    assert set(b) - set(a) == {k for k in b if k.startswith('O:')} and set(a) <= set(b); return [(a[k], b[k]) for k in sorted(a)]


def classify(same_f, same_z, across): return '丙' if not (same_f and same_z) else '甲' if across else '乙'


def check(s, tag):
    bad, path, formal = [], Path(s['passes'][tag]), ro(Path(s['formal']) / 'predictions.sqlite'); mf = meta(formal); wins = [s['bad'], s['control']]
    if (mf['seed'], mf['checkpoint_sha256'], mf['adapter_sha256']) != (s['seed'], s['weight_sha256'], s['entry_sha256']['F']): bad.append('IDENTITY the formal ledger is not of this seed, weight and entry')
    if kind(tag) == 'F':
        db, m, m0 = ro(path / 'predictions.sqlite'), None, mf; m = meta(db); drop = ('checkpoint',); t, c = 'predictions', 'action'
        for w in wins:
            q = 'SELECT action, sdc_id, anchor, consumed_ids, outgoing, incoming, seed, checkpoint_sha256, model FROM predictions WHERE window_id=? ORDER BY action'
            if db.execute(q, (w,)).fetchall() != formal.execute(q, (w,)).fetchall(): bad.append(f'KEYS {w}: actions, objects or weights are not those of the formal ledger')
    else:
        orig = ro(Path(s['orig']) / f"{s['product']}_0.sqlite"); db, m0 = ro(path / f"{s['product']}_0.sqlite"), meta(orig); m = meta(db); drop = (); t, c = 'rows', 'key'
        if m0['checkpoint_sha256'] != s['weight_sha256'] or m0['n0_sha256'] != s['entry_sha256']['Z'] or m0['amplitude'] != 0: bad.append('IDENTITY the original batch is not of this weight and entry')
        for w in wins:
            for u in ('rows', 'tail'):
                q = f'SELECT key FROM {u} WHERE window_id=? ORDER BY key'
                if db.execute(q, (w,)).fetchall() != orig.execute(q, (w,)).fetchall(): bad.append(f'KEYS {w}: {u} keys are not those of the original batch')
        dig = lambda p: {x['window_id']: x['digest'] for x in map(json.loads, (Path(p) / 'timing.jsonl').read_text().splitlines()) if x['arm'] == 'window_setup'}
        a, b = dig(path), dig(s['orig'])
        if set(a) != set(wins) or any(a[w] != b[w] for w in a): bad.append('INPUT the window digests are not those of the original batch')
    n = {w: db.execute(f'SELECT COUNT({c}) FROM {t} WHERE window_id=?', (w,)).fetchone()[0] for w in wins}; other = db.execute(f'SELECT COUNT(*) FROM {t} WHERE window_id NOT IN (?, ?)', wins).fetchone()[0]
    if other or not all(n.values()): bad.append(f'KEYS rows {n}, of other windows {other}')
    diff = sorted(k for k in set(m) | set(m0) if k not in drop and m.get(k) != m0.get(k))
    if diff: bad.append(f'IDENTITY metadata differ from the original in {diff}')
    if m.get('checkpoint_sha256') != s['weight_sha256']: bad.append('WEIGHT another weight')
    r = json.loads(Path(s['receipts'][tag]).read_text()); bad += audit(r)
    return dict(tag=tag, rows=n, failed=bad, card=r['card'], versions=r['versions'], strict_before=r['strict_before'], strict_after=r['strict_after'], windows_given=r['filtered'])


def audit(r):
    bad = [f'SETTINGS {k}: {v}' for k in ('strict_before', 'strict_after') for v in [r[k]] if v != WANT]
    if r['exit'] != 0: bad.append(f"EXIT {r['exit']}")
    return bad + [f'AUDIT {k}: {r[k][:5]}' for k in ('writes_outside', 'reads_outside') if r[k]]


def compare(s):
    tags = ['F1', 'F2', 'Z1', 'Z2']; formal, orig = ro(Path(s['formal']) / 'predictions.sqlite'), ro(Path(s['orig']) / f"{s['product']}_0.sqlite")
    dbs = {t: ro(Path(s['passes'][t]) / ('predictions.sqlite' if kind(t) == 'F' else f"{s['product']}_0.sqlite")) for t in tags}; res = dict(name=s['name'], product=s['product'], seed=s['seed'], windows={})
    for name, w in (('anomalous_window', s['bad']), ('control_window', s['control'])):
        v = {t: (formal_rows if kind(t) == 'F' else zero_rows)(dbs[t], w) for t in tags}; v['formal'], v['batch'] = formal_rows(formal, w), zero_rows(orig, w)
        run = lambda a, b: differ(pair_up(a, v[a], b, v[b], s['product']))
        g = dict(same_path={f'{a}|{b}': run(a, b) for a, b in (('F1', 'F2'), ('Z1', 'Z2'))}, between_paths={f'{a}|{b}': run(a, b) for a, b in itertools.product(('F1', 'F2'), ('Z1', 'Z2'))},
                 against_formal_ledger={f'{t}|formal': run(t, 'formal') for t in tags}, against_original_batch={f'{t}|batch': run(t, 'batch') for t in tags})
        all_same = lambda q: q['rows'] > 0 and q['same_bytes'] == q['rows']
        g['repeatable'] = dict(F=all_same(g['same_path']['F1|F2']), Z=all_same(g['same_path']['Z1|Z2'])); g['paths_same'] = all(all_same(q) for q in g['between_paths'].values()); g['class_of_this_window_alone'] = classify(*g['repeatable'].values(), g['paths_same'])
        g['window'] = w; res['windows'][name] = g
    x = list(res['windows'].values()); res['class'] = classify(all(g['repeatable']['F'] for g in x), all(g['repeatable']['Z'] for g in x), all(g['paths_same'] for g in x))
    return res


def main():
    s = json.loads(Path(sys.argv[2]).read_text())
    if sys.argv[1] == 'check':
        r = check(s, sys.argv[3]); Path(sys.argv[4]).open('x').write(json.dumps(r, indent=1)); print('CHECK4', sys.argv[3], 'FAILED' if r['failed'] else 'OK', json.dumps(r['failed']), 'rows', json.dumps(r['rows']), 'card', json.dumps(r['card']), flush=True); return 2 if r['failed'] else 0
    r = compare(s); Path(sys.argv[3]).open('x').write(json.dumps(r, indent=1))
    for n, g in r['windows'].items():
        for c in ('same_path', 'between_paths', 'against_formal_ledger', 'against_original_batch'):
            for p, q in g[c].items(): print(f"{r['name']} {n} {c} {p}: rows {q['rows']} same_bytes {q['same_bytes']} other_first_choice {q['other_first_choice']} max_coordinate_m {q['max_coordinate_m']:.3e} max_score {q['max_score']:.3e} other_path_bytes {q['rows_with_other_path_bytes']} other_score_bytes {q['rows_with_other_score_bytes']} bytes_only {q['differ_in_bytes_but_not_in_value']}")
        print(r['name'], n, 'repeatable', g['repeatable'], 'paths_same', g['paths_same'], 'CLASS_ALONE', ascii(g['class_of_this_window_alone']))
    print('COMPARE4', r['name'], 'CLASS', {'甲': 'JIA', '乙': 'YI', '丙': 'BING'}[r['class']], flush=True); return 0


if __name__ == '__main__': sys.exit(main())
