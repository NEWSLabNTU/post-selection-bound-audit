# -*- coding: utf-8 -*-
"""Research 11, SUPP_KEYAN11_243_NDPNET_TABLES2_20261220 (6f176f41) section 3. The ten other trigger windows of N2 06: checks of one pass and the three comparisons of each window by stored bytes.
The comparison itself (differ, pair_up, classify, row readers, audit, the four settings) is compare4.py of the four-window check, imported unchanged; here one pass holds ten windows and each window has the run folder of its own original shard.
Usage: python -B compare10.py list <out.json, new>                      the ten windows from the stored reading, their shards and run folders
       python -B compare10.py check <spec.json> <pass name> <out.json, new>
       python -B compare10.py compare <spec.json> <out.json, new>
Exit 0; 2 keys, identity, weight, settings or audit. Prints counts and differences, never a coordinate."""
import hashlib, itertools, json, sys
from pathlib import Path
from compare4 import audit, classify, differ, formal_rows, kind, meta, pair_up, ro, zero_rows

M = Path('/mnt/disk1/thsxw'); J, F4 = M / 'cl1180_ndpnet_n1zero243', M / 'k11_ndp_fourwin_20261219'; TAGS = ('F1', 'F2', 'Z1', 'Z2'); FIELD = 'windows_over_gate_line_or_other_choice'
TABLES, S17 = 'bd8f351c848351e3ac39d39ab743825c9940f2d2ea89d101caab2c5f5edf1f53', 'b937e5d7652cea261adc036c4b5e487cc397446fb048b2996f08b4a3ca7a599d'


def stored(path, sha): b = Path(path).read_bytes(); assert hashlib.sha256(b).hexdigest() == sha, f'{path} is not the bound file'; return json.loads(b)


def wanted():  # the field of the stored reading without the window that shard 17 already did
    t, s = stored(F4 / 'tables/tables.json', TABLES), stored(F4 / 's17/shard.json', S17); assert s['bad'] in t['N2_20261006'][FIELD]; return [w for w in t['N2_20261006'][FIELD] if w != s['bad']], s


def list_fault(windows): w, _ = wanted(); return None if list(windows) == w and len(w) == 10 else f'LIST {len(windows)} windows given, not the {len(w)} of the stored field'


def ten():
    w, s = wanted(); at = {x: q['name'] for q in json.loads((J / 'shards/SHARDS.json').read_text())['shards'] for x in (J / f"shards/{q['name']}.txt").read_text().split()}; r = []
    for x in w:
        _, tag, cid = (J / f'done/N2_20261006_{at[x]}').read_text().split(); c = json.loads((J / f'checks/{cid}.json').read_text()); assert c['exit'] == 0 and Path(c['run']).name == tag
        r.append(dict(window=x, shard=at[x], orig=str(J / 'runs' / tag), orig_file_sha256=c['file_sha256']))
    return dict(name='N2_20261006_ten', product='N2', seed=s['seed'], weight_sha256=s['weight_sha256'], formal=s['formal'], entry_sha256=s['entry_sha256'], windows=r)


def check(s, tag):
    bad, path, formal, wins = [], Path(s['passes'][tag]), ro(Path(s['formal']) / 'predictions.sqlite'), [x['window'] for x in s['windows']]; mf = meta(formal)
    if list_fault(wins): bad.append(list_fault(wins))
    if (mf['seed'], mf['checkpoint_sha256'], mf['adapter_sha256']) != (s['seed'], s['weight_sha256'], s['entry_sha256']['F']): bad.append('IDENTITY the formal ledger is not of this seed, weight and entry')
    if kind(tag) == 'F':
        db, t, c = ro(path / 'predictions.sqlite'), 'predictions', 'action'; m, olds, drop = meta(db), [mf], ('checkpoint',); q = 'SELECT action, sdc_id, anchor, consumed_ids, outgoing, incoming, seed, checkpoint_sha256, model FROM predictions WHERE window_id=? ORDER BY action'
        bad += [f'KEYS {w}: actions, objects or weights are not those of the formal ledger' for w in wins if db.execute(q, (w,)).fetchall() != formal.execute(q, (w,)).fetchall()]
    else:
        db, t, c = ro(path / 'N2_0.sqlite'), 'rows', 'key'; m, olds, drop = meta(db), [], (); dig = lambda p: {x['window_id']: x['digest'] for x in map(json.loads, (Path(p) / 'timing.jsonl').read_text().splitlines()) if x['arm'] == 'window_setup'}; mine = dig(path)
        if set(mine) != set(wins): bad.append('INPUT other windows were set up')
        for x in s['windows']:
            w, orig = x['window'], ro(Path(x['orig']) / 'N2_0.sqlite'); m0 = meta(orig); olds.append(m0)
            if m0['checkpoint_sha256'] != s['weight_sha256'] or m0['n0_sha256'] != s['entry_sha256']['Z'] or m0['amplitude'] != 0: bad.append(f'IDENTITY {w}: the original batch is not of this weight and entry')
            for u in ('rows', 'tail'):
                q = f'SELECT key FROM {u} WHERE window_id=? ORDER BY key'
                if db.execute(q, (w,)).fetchall() != orig.execute(q, (w,)).fetchall(): bad.append(f'KEYS {w}: {u} keys are not those of the original batch')
            if mine.get(w) != dig(x['orig']).get(w): bad.append(f'INPUT {w}: the window digest is not that of the original batch')
    n = dict(db.execute(f'SELECT window_id, COUNT({c}) FROM {t} GROUP BY window_id').fetchall())
    if set(n) != set(wins): bad.append(f'KEYS windows stored {len(n)}, wanted {len(wins)}')
    d = sorted({k for m0 in olds for k in set(m) | set(m0) if k not in drop and m.get(k) != m0.get(k)})
    if d: bad.append(f'IDENTITY metadata differ from the original in {d}')
    if m.get('checkpoint_sha256') != s['weight_sha256']: bad.append('WEIGHT another weight')
    r = json.loads(Path(s['receipts'][tag]).read_text()); bad += audit(r)
    return dict(tag=tag, rows=n, failed=bad, card=r['card'], versions=r['versions'], strict_before=r['strict_before'], strict_after=r['strict_after'], windows_given=r['filtered'])


def compare(s):
    formal, res = ro(Path(s['formal']) / 'predictions.sqlite'), dict(name=s['name'], product='N2', seed=s['seed'], windows=[]); dbs = {t: ro(Path(s['passes'][t]) / ('predictions.sqlite' if kind(t) == 'F' else 'N2_0.sqlite')) for t in TAGS}; whole = lambda q: q['rows'] > 0 and q['same_bytes'] == q['rows']
    for x in s['windows']:
        w = x['window']; v = {t: (formal_rows if kind(t) == 'F' else zero_rows)(dbs[t], w) for t in TAGS}; v['formal'], v['batch'] = formal_rows(formal, w), zero_rows(ro(Path(x['orig']) / 'N2_0.sqlite'), w); run = lambda a, b: differ(pair_up(a, v[a], b, v[b], 'N2'))
        g = dict(window=w, shard=x['shard'], same_path={f'{a}|{b}': run(a, b) for a, b in (('F1', 'F2'), ('Z1', 'Z2'))}, between_paths={f'{a}|{b}': run(a, b) for a, b in itertools.product(('F1', 'F2'), ('Z1', 'Z2'))}, against_formal_ledger={f'{t}|formal': run(t, 'formal') for t in TAGS}, against_original_batch={f'{t}|batch': run(t, 'batch') for t in TAGS}, batch_against_formal_ledger=run('batch', 'formal'))
        g['repeatable'] = dict(F=whole(g['same_path']['F1|F2']), Z=whole(g['same_path']['Z1|Z2'])); g['paths_same'] = all(map(whole, g['between_paths'].values())); g['class'] = classify(g['repeatable']['F'], g['repeatable']['Z'], g['paths_same']); res['windows'].append(g)
    return res


def main():
    mode = sys.argv[1]
    if mode == 'list': r = ten(); Path(sys.argv[2]).open('x').write(json.dumps(r, indent=1)); print('LIST10', len(r['windows']), 'windows in', len({x['shard'] for x in r['windows']}), 'shards'); return 0
    s = json.loads(Path(sys.argv[2]).read_text())
    if mode == 'check': r = check(s, sys.argv[3]); Path(sys.argv[4]).open('x').write(json.dumps(r, indent=1)); print('CHECK10', sys.argv[3], 'FAILED' if r['failed'] else 'OK', json.dumps(r['failed']), 'rows', json.dumps(r['rows']), 'card', json.dumps(r['card']), flush=True); return 2 if r['failed'] else 0
    r = compare(s); Path(sys.argv[3]).open('x').write(json.dumps(r, indent=1)); L = {'甲': 'JIA', '乙': 'YI', '丙': 'BING'}
    for g in r['windows']:
        for c in ('same_path', 'between_paths', 'against_formal_ledger', 'against_original_batch'):
            for p, q in g[c].items(): print(g['window'], c, p, f"rows {q['rows']} same_bytes {q['same_bytes']} other_first_choice {q['other_first_choice']} max_coordinate_m {q['max_coordinate_m']:.3e} max_score {q['max_score']:.3e}")
        print(g['window'], g['shard'], 'CLASS', L[g['class']])
    print('COMPARE10', json.dumps({L[k]: sum(g['class'] == k for g in r['windows']) for k in L}), flush=True); return 0


if __name__ == '__main__': sys.exit(main())
