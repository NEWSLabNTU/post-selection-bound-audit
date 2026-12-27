"""Research 11, tests of the four-window tools (plan ACCEPTANCE_PLAN_FOURWIN243_20261219.md). On 243, CPU, no model, no forward, no labels.
Copies of stored rows of the two windows of shard 18 stand in for the passes; every write goes to <out>.
Usage: python -B test4.py <own folder> <out folder, new>        last line TEST4_RESULT PASS | FAIL"""
import json, os, shutil, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np

D, T = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); sys.path.insert(0, str(D / 'code')); T.mkdir()
import compare4 as C
M = Path('/mnt/disk1/thsxw'); J, E, S8 = M / 'cl1180_ndpnet_n1zero243', M / 'ndpnet_densetnt_evalprep_20261203', M / 'ndpnet_densetnt_evalprep_20261203_s08_20261211'
FORMAL, ORIG, BAD, CTL = S8 / 'ledger_ndpnet_20261008', J / 'runs/N1_20261008_s18_20261214T134544_a1', '76f1bc45d2c38b32', 'c48b35425cee5aa6'; failed = []


def ok(name, good, note=''):
    print('ok  ' if good else 'FAIL', name, note, flush=True)
    if not good: failed.append(name)


def copy(kind, tag):  # a stand-in pass: the stored rows of the two windows
    d = T / tag; d.mkdir(); src = C.ro(FORMAL / 'predictions.sqlite') if kind == 'F' else C.ro(ORIG / 'N1_0.sqlite'); db = sqlite3.connect(d / ('predictions.sqlite' if kind == 'F' else 'N1_0.sqlite'))
    for (sql,) in src.execute("SELECT sql FROM sqlite_master WHERE type='table' AND sql IS NOT NULL"): db.execute(sql)
    db.executemany('INSERT INTO metadata VALUES (?,?)', src.execute('SELECT key, value FROM metadata').fetchall())
    for t in (('predictions',) if kind == 'F' else ('rows', 'tail')):
        for w in (BAD, CTL): r = src.execute(f'SELECT * FROM {t} WHERE window_id=?', (w,)).fetchall(); db.executemany(f"INSERT INTO {t} VALUES ({','.join('?' * len(r[0]))})", r)
    db.commit(); db.close()
    if kind == 'Z': (d / 'timing.jsonl').write_text('\n'.join(x for x in (ORIG / 'timing.jsonl').read_text().splitlines() if json.loads(x)['window_id'] in (BAD, CTL)) + '\n')
    (T / f'{tag}.strict.json').write_text(json.dumps(good_receipt)); return str(d)


def change(src, name, sql, args=()):  # a copy of a stand-in pass with one change
    d = T / name; shutil.copytree(src, d); db = sqlite3.connect(next(d.glob('*.sqlite'))); n = db.execute(sql, args).rowcount; db.commit(); db.close(); assert n == 1, (name, n); return str(d)


good_receipt = dict(exit=0, strict_before=C.WANT, strict_after=C.WANT, writes_outside=[], reads_outside=[], card=None, versions={}, filtered=[])
passes = {'F1': copy('F', 'F1'), 'F2': copy('F', 'F2'), 'Z1': copy('Z', 'Z1'), 'Z2': copy('Z', 'Z2')}
spec = dict(name='standin', product='N1', seed=20261008, weight_sha256='91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17', bad=BAD, control=CTL, formal=str(FORMAL), orig=str(ORIG), entry_sha256=dict(F='c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2', Z='f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a'), passes=passes, receipts={t: str(T / f'{t}.strict.json') for t in passes})

# 1 keys, identity, weight, settings, audit of a pass
for t in passes: ok(f'check {t} of an unchanged copy passes', C.check(spec, t)['failed'] == [], str(C.check(spec, t)['failed'])[:200])
def with_(tag, path): return dict(spec, passes=dict(passes, **{tag: path}))
def fails(name, s, tag, word): r = C.check(s, tag)['failed']; ok(name, any(word in x for x in r), str(r)[:240])
k = C.ro(Path(passes['Z1']) / 'N1_0.sqlite').execute('SELECT key FROM rows WHERE window_id=? ORDER BY key', (BAD,)).fetchone()[0]
fails('must fail: one formal row missing', with_('F1', change(passes['F1'], 'F1_missing', 'DELETE FROM predictions WHERE window_id=? AND action=?', (CTL, 'S0'))), 'F1', 'KEYS')
fails('must fail: one zero-amplitude row missing', with_('Z1', change(passes['Z1'], 'Z1_missing', 'DELETE FROM rows WHERE window_id=? AND key=?', (BAD, k))), 'Z1', 'KEYS')
fails('must fail: a row of another window', with_('Z1', change(passes['Z1'], 'Z1_window', 'UPDATE rows SET window_id=? WHERE window_id=? AND key=?', ('0' * 16, BAD, k))), 'Z1', 'KEYS')
w6 = json.dumps('acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b')
for t in ('F1', 'Z1'): fails(f'must fail: weight of seed 06 in {t}', with_(t, change(passes[t], f'{t}_weight', "UPDATE metadata SET value=? WHERE key='checkpoint_sha256'", (w6,))), t, 'WEIGHT')
def receipt(name, **kw): p = T / f'{name}.json'; p.write_text(json.dumps(dict(good_receipt, **kw))); return dict(spec, receipts=dict(spec['receipts'], F1=str(p)))
for key, value in (('use_deterministic_algorithms', False), ('warn_only', True), ('cudnn.deterministic', False), ('cudnn.benchmark', True), ('CUBLAS_WORKSPACE_CONFIG', None)):
    fails(f'must fail: {key}={value} after the pass', receipt('set_' + key.replace('.', '_'), strict_after=dict(C.WANT, **{key: value})), 'F1', 'SETTINGS')
fails('must fail: a write outside', receipt('write', writes_outside=['/elsewhere']), 'F1', 'AUDIT')

# 2 comparison by stored bytes
g = C.compare(spec); x, y = g['windows']['anomalous_window'], g['windows']['control_window']
ok('two identical files are the same throughout', all(q['rows'] > 0 and q['same_bytes'] == q['rows'] for v in (x, y) for q in v['same_path'].values()), json.dumps({n: {p: [q['rows'], q['same_bytes']] for p, q in v['same_path'].items()} for n, v in g['windows'].items()}))
ok('copies are the same as their ledger and batch', all(v['against_formal_ledger'][f'{t}|formal']['same_bytes'] == v['against_formal_ledger'][f'{t}|formal']['rows'] for v in (x, y) for t in ('F1', 'F2')) and all(v['against_original_batch'][f'{t}|batch']['same_bytes'] == v['against_original_batch'][f'{t}|batch']['rows'] for v in (x, y) for t in ('Z1', 'Z2')))
ok('the known difference of the stored rows is found: 12 rows with another first choice in the anomalous window, none in the control window', [q['other_first_choice'] for q in x['between_paths'].values()] == [12] * 4 and [q['other_first_choice'] for q in y['between_paths'].values()] == [0] * 4)
ok('class of the copies is YI', g['class'] == '乙')
def blob(path, table, col, w, key): return C.ro(next(Path(path).glob('*.sqlite'))).execute(f'SELECT {col} FROM {table} WHERE window_id=? AND key=?', (w, key)).fetchone()[0]
k2 = C.ro(Path(passes['Z1']) / 'N1_0.sqlite').execute('SELECT key FROM rows WHERE window_id=? ORDER BY key', (CTL,)).fetchone()[0]
for col, i in (('xy30', 217), ('scores', 4)):
    a = np.frombuffer(blob(passes['Z2'], 'rows', col, CTL, k2), '<f8').copy(); b = a.copy(); b[i] = np.nextafter(b[i], np.inf); q = C.compare(with_('Z2', change(passes['Z2'], f'Z2_{col}', f'UPDATE rows SET {col}=? WHERE window_id=? AND key=?', (b.tobytes(), CTL, k2))))
    v = q['windows']['control_window']['same_path']['Z1|Z2']; u = q['windows']['anomalous_window']['same_path']['Z1|Z2']
    ok(f'must differ: last bit of one float of {col}', v['same_bytes'] == v['rows'] - 1 and u['same_bytes'] == u['rows'] and q['class'] == '丙' and (v['max_coordinate_m'] > 0) == (col == 'xy30') and (v['max_score'] > 0) == (col == 'scores'), json.dumps(v))
z = np.ones(360); z[5] = 0.0; n = z.copy(); n[5] = -0.0; s = np.arange(6.0).tobytes(); q = C.differ([((5, z.tobytes(), s), (5, n.tobytes(), s)), ((5, z.tobytes(), s), (5, z.tobytes(), s))])
ok('must differ: a zero of the other sign, arithmetic difference zero', q['same_bytes'] == 1 and q['max_coordinate_m'] == 0 and q['differ_in_bytes_but_not_in_value'] == 1, json.dumps(q))
late = bytearray(C.ro(Path(passes['F1']) / 'predictions.sqlite').execute("SELECT xy60 FROM predictions WHERE window_id=? AND action='S0'", (CTL,)).fetchone()[0]); early = bytearray(late); late[480 + 3] ^= 1; early[960 * 5 + 479] ^= 1
for name, b, n in (('frame 31 is outside the comparison', late, 0), ('frame 30 of mode 6 is inside the comparison', early, 1)):
    q = C.compare(with_('F2', change(passes['F2'], 'F2_' + name[6:8], "UPDATE predictions SET xy60=? WHERE window_id=? AND action='S0'", (bytes(b), CTL))))['windows']['control_window']['same_path']['F1|F2']; ok(name, q['rows'] - q['same_bytes'] == n, json.dumps(q))
ok('classes', [C.classify(*v) for v in ((1, 1, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1), (0, 0, 0))] == ['甲', '乙', '丙', '丙', '丙'])
o = {'S0': 1, 'D:1': 2, 'O:1': 3, 'R:1:0': 4}; ok('N2 rows pair by action without O', C.pair_up('Z1', {a: b for a, b in o.items() if a != 'O:1'}, 'F1', o, 'N2') == [(2, 2), (4, 4), (1, 1)])
try: C.pair_up('Z1', {'S0': 1, 'D:1': 2}, 'F1', o, 'N2'); ok('must fail: N2 row missing at pairing', False)
except AssertionError: ok('must fail: N2 row missing at pairing', True)

# 3 the wrapper: settings read back by the process, audit, window list
P, WR = str(E / 'venv/bin/python'), str(D / 'code/strict243.py'); sub = T / 'wrap'; sub.mkdir()
env = dict(os.environ, CUDA_VISIBLE_DEVICES='', CUBLAS_WORKSPACE_CONFIG=':4096:8', PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', N0_MAIN_ENTRY=str(E / 'entry'), N0_SOURCES=str(E / 'sources'), **{a: str(sub) for a in ('TMPDIR', 'XDG_CACHE_HOME', 'XDG_CONFIG_HOME', 'MPLCONFIGDIR', 'TORCH_HOME', 'CUDA_CACHE_PATH')})
(T / 'two.txt').write_text(f'{BAD}\n{CTL}\n'); (T / 'none.txt').write_text(f'{BAD}\n{"0" * 16}\n')
table = [json.loads(v)['window_id'] for v in (S8 / 'native_v1/windows.jsonl').read_text().splitlines()]; order = [w for w in table if w in (BAD, CTL)]


def wrap(name, body=None, entry=None, args=(), wins='-', drop=None):
    if body is not None: entry = T / f'{name}.entry.py'; entry.write_text(body)
    e = {a: b for a, b in env.items() if a != drop}; r = subprocess.run([P, '-B', WR, str(sub), str(sub / f'{name}.json'), str(wins), str(entry), *map(str, args)], capture_output=True, text=True, env=e, cwd=sub, stdin=subprocess.DEVNULL)
    doc = json.loads((sub / f'{name}.json').read_text()) if (sub / f'{name}.json').exists() else {}; return r.returncode, doc, r.stdout + r.stderr


rc, d, t = wrap('plain', "import sys; print('ENTRY', sys.argv[1:], __name__, __file__)\n", args=['a', 'b']); ok('an entry under the four settings', rc == 0 and d['strict_before'] == d['strict_after'] == C.WANT and "ENTRY ['a', 'b'] __main__" in t and C.audit(d) == [], t[-300:].replace('\n', ' / '))
rc, d, t = wrap('no_cublas', 'print("ENTRY RAN")\n', drop='CUBLAS_WORKSPACE_CONFIG'); ok('must stop: CUBLAS setting absent, entry not started', rc == 6 and 'ENTRY RAN' not in t and C.audit(d) != [], f'rc {rc}')
rc, d, t = wrap('late_cublas', 'import os\nos.environ["CUBLAS_WORKSPACE_CONFIG"] = ":16:8"\n'); ok('must fail: CUBLAS setting changed by the entry', rc == 7 and C.audit(d) != [], f'rc {rc}')
rc, d, t = wrap('benchmark', 'import torch\ntorch.backends.cudnn.benchmark = True\n'); ok('must fail: benchmark switched on by the entry', rc == 7 and C.audit(d) != [], f'rc {rc}')
rc, d, t = wrap('warn', 'import torch\ntorch.use_deterministic_algorithms(True, warn_only=True)\n'); ok('must fail: strict algorithms lowered to warnings', rc == 7, f'rc {rc}')
rc, d, t = wrap('outside', f'open({str(T / "outside.txt")!r}, "w").write("x")\n'); ok('must fail: a write outside the allowed folder', rc == 5 and d['writes_outside'] == [str(T / 'outside.txt')], f"rc {rc} {d.get('writes_outside')}")
rc, d, t = wrap('code3', 'import sys\nsys.exit(3)\n'); ok('the code of the entry is kept', rc == 3 and d['exit'] == 3, f'rc {rc}')
rc, d, t = wrap('raises', 'raise ValueError("x")\n'); ok('an error of the entry is kept with its receipt', rc == 1 and d['exit'] == 1 and 'ValueError' in t, f'rc {rc}')
reader = '''import argparse, hashlib, json
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument('--inputs', type=Path); args = ap.parse_args()
print('FILE', hashlib.sha256((args.inputs/'windows.jsonl').open('rb').read()).hexdigest())
rows=[json.loads(x) for x in (args.inputs/'windows.jsonl').read_text().splitlines()]
print('ROWS', [r['window_id'] for r in rows]); print('OTHER', len(Path(__file__).read_text()) > 100)
'''
rc, d, t = wrap('reader', reader, args=['--inputs', S8 / 'native_v1'], wins=T / 'two.txt'); ok('the window list gives the two windows in table order, the file digest is untouched', rc == 0 and f'ROWS {order}' in t and 'FILE 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90' in t and 'OTHER True' in t and d['filtered'][0]['lines_of_the_table'] == 5858, t[-420:].replace('\n', ' / '))
rc, d, t = wrap('reader_none', reader, args=['--inputs', S8 / 'native_v1'], wins=T / 'none.txt'); ok('must fail: a listed window that is not in the table', rc == 1 and 'ROWS' not in t, f'rc {rc}')
for n in ('predict_ledger_243_ndpnet.py', 'predict_ledger_243_ndpnet_s07_progress.py'):
    rc, d, t = wrap('help_' + n[:-3], entry=E / 'entry' / n, args=['--help']); ok(f'{n} starts unchanged under the wrapper', rc == 0 and '--checkpoint' in t and C.audit(d) == [], f'rc {rc}')
rc, d, t = wrap('marker', entry=J / 'code/n0_ledger_r5.py', args=['--model', 'ndpnet', '--seed', 20261008, '--checkpoint', S8 / 'weights/epoch32.ckpt', '--inputs', E / 'native_v1', '--output', sub / 'marker', '--arms', 'N1:0', '--keep-tail', '--windows', T / 'two.txt', '--device', 'cpu', '--predictor', 'marker'])
keys = lambda p: C.ro(Path(p) / 'N1_0.sqlite').execute('SELECT window_id, key FROM rows WHERE window_id IN (?, ?) ORDER BY 1, 2', (BAD, CTL)).fetchall()
ok('n0_ledger_r5.py without its model under the wrapper: keys of the two windows, nothing written or read outside', rc == 0 and C.audit(d) == [] and keys(sub / 'marker') == keys(ORIG), t[-300:].replace('\n', ' / '))
r = subprocess.run([P, '-B', str(D / 'code/run4.py'), str(D), 's17'], capture_output=True, text=True, env=env); ok('must refuse: shard 17 without the word of the owner', r.returncode == 26 and not (D / 's17').exists(), r.stdout.strip()[-200:])
print('TEST4_RESULT', 'FAIL' if failed else 'PASS', json.dumps(failed)); sys.exit(1 if failed else 0)
