"""Research 11: tests of compare243.py, tree243.py and audit243_k11.py on made-up files. No model, no card, no study data.
Usage: python -B test243.py <code folder> <new empty work folder>      prints one line per case; last line TEST_RESULT; exit 0 all as required, 1 otherwise"""
import json, os, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np
code, W = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); W.mkdir()
sys.path.insert(0, str(code))
import compare243 as c  # noqa: E402
from tree243 import tree, changed  # noqa: E402
U = 2.0 ** -24; fails = []; cases = 0


def case(name, ok, seen):
    global cases
    cases += 1; print('ok  ' if ok else 'FAIL', name, '|', seen)
    if not ok: fails.append(name)


rng = np.random.default_rng(1); WINS = ['w0', 'bad', 'w2', 'ctl', 'empty']; n = 5
KEYS = {p: {w: ([] if w == 'empty' else [f'{"N1" if p == "N1" else "R"}:{i}:0' for i in range(1, n + 1)]) for w in WINS} for p in ('N1', 'N2')}
s0 = {w: (rng.normal(0, 50, (6, 60, 2)), np.array([.1, .3, .2, .3 - 1 * U, .05, .05])) for w in WINS}
formal = {w: [(s0[w][0] + rng.normal(0, 1, (6, 60, 2)), s0[w][1].copy()) for _ in range(n)] for w in WINS}


def base(p):  # the reference as rows
    return {w: {k: [x.copy() for x in (s0[w] if p == 'N1' else formal[w][i])] for i, k in enumerate(KEYS[p][w])} for w in WINS}


def write(folder, p, rows, wins, weight='aa', digest='d', drop=None, droptail=None):
    folder.mkdir(parents=True); db = sqlite3.connect(folder / f'{p}_0.sqlite')
    db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)'); db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    db.execute('CREATE TABLE tail (window_id TEXT,key TEXT,xy BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in dict(product=p, checkpoint_sha256=weight, amplitude=0.0).items()])
    for w in wins:
        for k, (xy, sc) in rows[w].items():
            if (w, k) != drop: db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (w, k, int(sc.argmax()), np.ascontiguousarray(xy[:, :30]).astype('<f8').tobytes(), sc.astype('<f8').tobytes()))
            if (w, k) not in (drop, droptail): db.execute('INSERT INTO tail VALUES (?,?,?)', (w, k, np.ascontiguousarray(xy[:, 30:]).astype('<f8').tobytes()))
    db.commit(); db.close()
    (folder / 'timing.jsonl').write_text(''.join(json.dumps(dict(window_id=w, arm='window_setup', digest=f'{digest}{w}')) + '\n' for w in wins))


def formal_db(folder):
    folder.mkdir(); db = sqlite3.connect(folder / 'predictions.sqlite'); db.execute('CREATE TABLE predictions (window_id TEXT, action TEXT, top_index INTEGER, xy60 BLOB, scores BLOB)')
    for w in WINS:
        for i, k in enumerate(KEYS['N2'][w]): db.execute('INSERT INTO predictions VALUES (?,?,?,?,?)', (w, k, int(formal[w][i][1].argmax()), formal[w][i][0].tobytes(), formal[w][i][1].tobytes()))
    db.commit(); db.close()


formal_db(W / 'formal'); np.savez(W / 's0.npz', windows=np.array(WINS), top=np.array([s0[w][1].argmax() for w in WINS], 'i1'), xy=np.stack([s0[w][0] for w in WINS]), scores=np.stack([s0[w][1] for w in WINS]))
(W / 'wins.txt').write_text('\n'.join(WINS) + '\n'); count = 0


def run(p, change_orig, changes, expected=1, **bad):
    """change_orig(rows); changes: {replay tag: function(rows) or None}; bad: {tag: write options}. Returns the result or the fault text."""
    global count
    count += 1; d = W / f't{count:02d}'; d.mkdir()
    o = base(p); change_orig(o); write(d / 'orig', p, o, WINS)
    for t in ('A1', 'A2', 'C1', 'C2'):
        r = base(p); changes.get(t, changes.get('all', lambda r: None))(r); write(d / t, p, r, ['bad', 'ctl'] if t[0] == 'C' else bad.get(t, {}).pop('wins', WINS) if t in bad else WINS, **bad.get(t, {}))
    (d / 'spec.json').write_text(json.dumps([dict(name='t', product=p, orig=str(d / 'orig'), formal=str(W / 'formal'), s0=str(W / 's0.npz'), windows_file=str(W / 'wins.txt'), bad='bad', control='ctl',
                                                  whole={t: str(d / t) for t in ('A1', 'A2')}, pair={t: str(d / t) for t in ('C1', 'C2')}, anomalous=expected)]))
    try: return c.one(json.loads((d / 'spec.json').read_text())[0])
    except c.Fault as e: return str(e)


def move(w, i, frame, by, mode=2, axis=0):
    def f(r): r[w][list(r[w])[i]][0][mode, frame - 1, axis] += by
    return f


def flip(w, i):  # second score raised by two units: another first choice
    def f(r): r[w][list(r[w])[i]][1][3] += 2 * U
    return f


def both(*fs):
    def f(r):
        for g in fs: g(r)
    return f


near = lambda a, b: abs(a - b) < 1e-9
for p in ('N1', 'N2'):
    odd = move('bad', 2, 45, 3e-3)
    r = run(p, odd, {'all': odd}); a = r['anomalous_rows'][0]['pairs']
    case(f'{p} A4.P1 replays equal to each other and to the original read zero', all(x['d60_mm'] == x['d30_mm'] == x['score_units'] == 0 and x['same_first_choice'] for k, x in a.items() if 'ref' not in k) and r['groups']['A1|A2']['other_windows']['all_equal'] == 10, {k: x['d60_mm'] for k, x in a.items()})
    case(f'{p} replays equal to the original are not called unreproduced', r['verdict'] == 'BETWEEN' and near(a['orig|ref']['d60_mm'], 3.0), r['verdict'])
    r = run(p, odd, {'A2': both(odd, move('bad', 2, 45, 2e-3)), 'all': odd}); a = r['anomalous_rows'][0]['pairs']
    case(f'{p} A4.F1 frame 45 moved 2e-3 m in one replay is read as 2 mm over 60 frames and 0 over 30', near(a['A1|A2']['d60_mm'], 2.0) and a['A1|A2']['d30_mm'] == 0 and a['A1|C1']['d60_mm'] == 0 and r['verdict'] == 'SCATTERS', (a['A1|A2'], r['verdict']))
    r = run(p, odd, {'C2': both(odd, move('bad', 2, 10, 2e-3, 5, 1)), 'all': odd}); a = r['anomalous_rows'][0]['pairs']
    case(f'{p} frame 10 moved is read in both ranges, in the pair run only', near(a['C1|C2']['d30_mm'], 2.0) and near(a['C1|C2']['d60_mm'], 2.0) and r['mutual_pairs_scattered'] == {'pair-pair': 1, 'whole-pair': 2, 'whole-whole': 0}, r['mutual_pairs_scattered'])
    r = run(p, odd, {'A1': both(odd, move('bad', 2, 60, 5e-4)), 'all': odd}); case(f'{p} 0.5 mm between replays is neither quiet nor scattered', r['verdict'] == 'BETWEEN' and not r['quiet'], (r['verdict'], r['quiet']))
    r = run(p, odd, {}); case(f'{p} quiet replays without the original difference', r['verdict'] == 'NOT_REPRODUCED', r['verdict'])
    r = run(p, flip('bad', 1), {'A2': flip('bad', 1)}); a = r['anomalous_rows'][0]
    case(f'{p} another first choice by two units is seen', r['verdict'] == 'SCATTERS' and near(a['pairs']['A1|A2']['score_units'], 2.0) and not a['pairs']['A1|A2']['same_first_choice'] and near(a['gap_units']['A1'], 1.0), (a['gap_units'], r['verdict']))
    r = run(p, odd, {'A2': both(odd, move('ctl', 0, 33, 2e-3)), 'all': odd}); g = r['groups']['A1|A2']
    case(f'{p} a difference in the control window is counted there and nowhere else', g['control_window']['over_1e3'] == 1 and g['anomalous']['over_1e3'] == g['other_windows']['over_1e3'] == g['rest_of_anomalous_window']['over_1e3'] == 0 and r['verdict'] == 'BETWEEN', g['control_window'])
    k = KEYS[p]['bad'][3]
    for name, kw, word in (('A1.F1 one row missing', dict(A2=dict(drop=('bad', k))), 'KEYS'), ('one tail row missing', dict(A2=dict(droptail=('bad', k))), 'KEYS'), ('windows in another order', dict(A2=dict(wins=['bad', 'w0', 'w2', 'ctl', 'empty'])), 'KEYS'),
                           ('A2.F1 weight of another seed', dict(A2=dict(weight='bb')), 'IDENTITY'), ('another window input', dict(C2=dict(digest='e')), 'INPUT')):
        r = run(p, odd, {'all': odd}, **kw); case(f'{p} {name} is refused', isinstance(r, str) and r.startswith(word), r if isinstance(r, str) else 'ACCEPTED')
    r = run(p, odd, {'all': odd}, expected=2); case(f'{p} another count of anomalous rows is refused', isinstance(r, str), r if isinstance(r, str) else 'ACCEPTED')

(W / 'acc').mkdir(); (W / 'acc/x').write_text('1'); (W / 'acc/y').write_text('1'); a = tree([W / 'acc'])
case('A3.P1 untouched folder: nothing changed', changed(a, tree([W / 'acc'])) == [], changed(a, tree([W / 'acc'])))
(W / 'acc/y').write_text('2'); os.utime(W / 'acc/y', ns=(1, 1)); (W / 'acc/z').write_text('1'); b = [Path(p).name for p in changed(a, tree([W / 'acc']))]
case('A3.F1 a file rewritten and a file added are listed', b == ['y', 'z'], b)
if os.name == 'posix':
    (W / 'in').mkdir(); (W / 'in/good.py').write_text(f"open({str(W / 'in/new')!r}, 'w').write('1')\n"); (W / 'in/bad.py').write_text(f"open({str(W / 'outside')!r}, 'w').write('1')\n")
    for name, want in (('good', 0), ('bad', 5)):
        k = subprocess.run([sys.executable, '-B', str(code / 'audit243_k11.py'), str(W / 'in'), str(W / f'in/{name}.json'), str(W / f'in/{name}.py')], capture_output=True, text=True); doc = json.loads((W / f'in/{name}.json').read_text())
        case(f'A3.{"P1" if want == 0 else "F1"} audit of a script writing {"inside" if want == 0 else "outside"}', k.returncode == want and doc['writes_outside'] == ([] if want == 0 else [str(W / 'outside')]), (k.returncode, [Path(x).name for x in doc['writes_outside']], doc['reads_outside'][:3]))
print('TEST_RESULT', 'PASS' if not fails else 'FAIL', 'cases', cases, 'failed', fails, flush=True); sys.exit(bool(fails))
