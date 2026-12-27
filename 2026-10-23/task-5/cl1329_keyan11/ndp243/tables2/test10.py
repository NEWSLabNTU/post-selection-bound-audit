# -*- coding: utf-8 -*-
"""Research 11, tests of compare10.py and run10.py (plan ACCEPTANCE_PLAN_TEN243_20261220.md). On 243, CPU, no model, no forward, no labels.
Copies of stored rows of the ten windows stand in for the passes; every write goes to <out>. usage: python -B test10.py <own folder> <out folder, new>   last line TEST10_RESULT PASS | FAIL"""
import json, os, shutil, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np
import compare10 as X
from compare4 import WANT, meta, ro

D, O = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); O.mkdir(); failed = []; S = X.ten(); WINS = [x['window'] for x in S['windows']]; good = dict(exit=0, strict_before=WANT, strict_after=WANT, writes_outside=[], reads_outside=[], card=None, versions={}, filtered=[])


def ok(name, right, note=''):
    print('ok  ' if right else 'FAIL', name, note, flush=True)
    if not right: failed.append(name)


def copy(tag):  # a stand-in pass: the stored rows of the ten windows
    d = O / tag; d.mkdir(); f = X.kind(tag) == 'F'; src = [ro(Path(S['formal']) / 'predictions.sqlite')] * 10 if f else [ro(Path(x['orig']) / 'N2_0.sqlite') for x in S['windows']]; db = sqlite3.connect(d / ('predictions.sqlite' if f else 'N2_0.sqlite'))
    for (sql,) in src[0].execute("SELECT sql FROM sqlite_master WHERE type='table' AND sql IS NOT NULL"): db.execute(sql)
    db.executemany('INSERT INTO metadata VALUES (?,?)', src[0].execute('SELECT key, value FROM metadata').fetchall()); lines = []
    for x, s in zip(S['windows'], src):
        for t in (('predictions',) if f else ('rows', 'tail')): r = s.execute(f'SELECT * FROM {t} WHERE window_id=?', (x['window'],)).fetchall(); db.executemany(f"INSERT INTO {t} VALUES ({','.join('?' * len(r[0]))})", r)
        if not f: lines += [v for v in (Path(x['orig']) / 'timing.jsonl').read_text().splitlines() if json.loads(v)['window_id'] == x['window']]
    db.commit(); db.close()
    if not f: (d / 'timing.jsonl').write_text('\n'.join(lines) + '\n')
    (O / f'{tag}.strict.json').write_text(json.dumps(good)); return str(d)


def change(tag, name, sql, args=(), n=1):
    d = O / name; shutil.copytree(spec['passes'][tag], d); db = sqlite3.connect(next(d.glob('*.sqlite'))); got = db.execute(sql, args).rowcount; db.commit(); db.close(); assert got == n or n is None, (name, got); return dict(spec, passes=dict(spec['passes'], **{tag: str(d)}))


def fails(name, s, tag, word): r = X.check(s, tag)['failed']; ok(name, any(word in v for v in r), str(r)[:220])


# 1 the list of windows comes from the stored field
t = json.loads((X.F4 / 'tables/tables.json').read_text())['N2_20261006'][X.FIELD]; ok('ten windows, the stored field without the window of shard 17', len(WINS) == 10 and len(t) == 11 and set(t) - set(WINS) == {'f9ddd18263a72c3b'} and X.list_fault(WINS) is None, f"shards {sorted({x['shard'] for x in S['windows']})}")
for name, w in (('one window fewer', WINS[:-1]), ('one window more', WINS + ['f9ddd18263a72c3b']), ('one window replaced', WINS[:-1] + ['6e4a69d991da93d6'])): ok(f'must fail: {name}', X.list_fault(w) is not None)
ok('weight, entries and ledger are those of shard 17', (S['weight_sha256'], S['entry_sha256']['F'][:8], S['entry_sha256']['Z'][:8]) == ('acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b', '0c6702b5', 'f45a3def'))

# 2 checks of a pass
spec = dict(S, passes={k: copy(k) for k in X.TAGS}, receipts={k: str(O / f'{k}.strict.json') for k in X.TAGS})
for k in X.TAGS: r = X.check(spec, k); ok(f'check {k} of unchanged copies passes', r['failed'] == [], str(r['failed'])[:200] + ' rows ' + str(sum(r['rows'].values())))
a, b = WINS[3], WINS[7]; key = ro(Path(spec['passes']['Z1']) / 'N2_0.sqlite').execute('SELECT key FROM rows WHERE window_id=? ORDER BY key', (a,)).fetchone()[0]; w8 = json.dumps('91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17')
fails('must fail: one formal row missing', change('F1', 'F1_row', 'DELETE FROM predictions WHERE window_id=? AND action=?', (a, 'S0')), 'F1', 'KEYS')
fails('must fail: one zero-amplitude row missing', change('Z1', 'Z1_row', 'DELETE FROM rows WHERE window_id=? AND key=?', (a, key)), 'Z1', 'KEYS')
fails('must fail: a whole window missing', change('Z2', 'Z2_window', 'DELETE FROM rows WHERE window_id=?', (b,), None), 'Z2', 'KEYS')
fails('must fail: a window of the order given left out of the list', dict(spec, windows=spec['windows'][:-1]), 'F1', 'LIST')
for k in ('F2', 'Z2'): fails(f'must fail: weight of another seed in {k}', change(k, f'{k}_weight', "UPDATE metadata SET value=? WHERE key='checkpoint_sha256'", (w8,)), k, 'WEIGHT')
for k, v in (('use_deterministic_algorithms', False), ('warn_only', True), ('cudnn.deterministic', False), ('cudnn.benchmark', True), ('CUBLAS_WORKSPACE_CONFIG', None)):
    p = O / f'set_{k}.json'; p.write_text(json.dumps(dict(good, strict_after=dict(WANT, **{k: v})))); fails(f'must fail: {k}={v} after the pass', dict(spec, receipts=dict(spec['receipts'], Z1=str(p))), 'Z1', 'SETTINGS')
p = O / 'write.json'; p.write_text(json.dumps(dict(good, writes_outside=['/elsewhere']))); fails('must fail: a write outside', dict(spec, receipts=dict(spec['receipts'], F1=str(p))), 'F1', 'AUDIT')

# 3 comparison: the copies of stored rows must give what is already on record for these windows
g = {x['window']: x for x in X.compare(spec)['windows']}; whole = lambda q: q['rows'] > 0 and q['rows'] == q['same_bytes']; e = json.loads((X.F4 / 'tables/tables.json').read_text())['other_first_choice']['N2_20261006']; n = {w: sum(q['window'] == w for q in e) for w in WINS}
ok('copies: each path repeatable, equal to its own source, class YI in every window', all(whole(q) for x in g.values() for q in x['same_path'].values()) and all(whole(x['against_formal_ledger'][f'F{i}|formal']) and whole(x['against_original_batch'][f'Z{i}|batch']) for x in g.values() for i in (1, 2)) and {x['class'] for x in g.values()} == {'乙'})
ok('rows with another first choice per window are those of the earlier reading, ten in all', sum(n.values()) == 10 and all(q['other_first_choice'] == n[w] for w, x in g.items() for q in x['between_paths'].values()), json.dumps(n))
v = np.frombuffer(ro(Path(spec['passes']['Z2']) / 'N2_0.sqlite').execute('SELECT xy30 FROM rows WHERE window_id=? AND key=?', (a, key)).fetchone()[0], '<f8').copy(); v[217] = np.nextafter(v[217], np.inf); h = {x['window']: x for x in X.compare(change('Z2', 'Z2_bit', 'UPDATE rows SET xy30=? WHERE window_id=? AND key=?', (v.tobytes(), a, key)))['windows']}
ok('must differ: the last bit of one float, and it changes the class of its own window alone', h[a]['class'] == '丙' and h[a]['same_path']['Z1|Z2']['rows'] - h[a]['same_path']['Z1|Z2']['same_bytes'] == 1 and all(h[w]['class'] == '乙' for w in WINS if w != a))
same = change('Z1', 'Z1_as_F', 'UPDATE metadata SET value=value'.replace('=value', "=value WHERE key='seed'")); db, f = sqlite3.connect(next(Path(same['passes']['Z1']).glob('*.sqlite'))), ro(Path(S['formal']) / 'predictions.sqlite')
for k, (t0, x0, s0) in X.formal_rows(f, b).items(): db.execute('UPDATE rows SET top_index=?, xy30=?, scores=? WHERE window_id=? AND key=?', (t0, x0, s0, b, k))
db.commit(); db.close(); same['passes']['Z2'] = same['passes']['Z1']; h = {x['window']: x['class'] for x in X.compare(same)['windows']}; ok('a window whose two paths hold the same bytes is class JIA, the others stay YI', h[b] == '甲' and sum(c == '甲' for c in h.values()) == 1)

# 4 the driver does not start without the go file
r = subprocess.run([sys.executable, '-B', str(D / 'code3/run10.py'), str(D)], capture_output=True, text=True, env=dict(os.environ, CUDA_VISIBLE_DEVICES='')); ok('must refuse: no go file', r.returncode == 26 and not (D / 's3').exists(), r.stdout.strip()[-160:])
print('TEST10_RESULT', 'FAIL' if failed else 'PASS', json.dumps(failed)); sys.exit(1 if failed else 0)
