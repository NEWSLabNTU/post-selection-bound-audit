"""1. endpoint34.window and seed on 300 random small problems with ties, L = 0 and every combination of acts, against loops.
2. two, one, no passing seed; three passers with a failed record; a failed record of a seed that did not pass.
3. does the acceptance refuse a per-window FDE list placed in the JSON of a record or member under another name?"""
import copy, json, math, shutil, sys
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
FF6 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
MINE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import made35 as d
import numpy as np
import endpoint34 as E, profile33 as P

rng = np.random.default_rng(3)
D = lambda a, b: 1000 * math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)
worst, seen, statuses = 0., dict(small=0, both=0, onlyS=0, only6=0, tie=0), set()
for case in range(300):
    n = int(rng.integers(3, 30)); M = rng.integers(0, n, (2003, n)); held = P.Held(E.window); X = []
    cal, q6, ch, aS, a6 = rng.normal(size=(n, 30, 2)), rng.normal(size=(n, 30, 2)), [], [], []
    passed = bool(case % 3)
    for i in range(n):
        L = int(rng.integers(0, 3)); outs = ['o%d' % k for k in range(L)]
        menu = d.native.menu(d.SLOTS, outs)
        Y = rng.normal(size=(len(menu), 30, 2)); y = rng.normal(size=(30, 2))
        if rng.random() < .3: Y[5] = Y[1]; seen['tie'] += 1
        if rng.random() < .1: Y[0, 29] = y[29]
        held.add(NS(physical=menu, outs=outs), NS(Y=Y), y)
        e = [D(Y[a, 29], y[29]) for a in range(len(menu))]
        h = max([0.] + [e[0] - e[a] for a, t in enumerate(menu) if t[0] == 2])
        g = max([0.] + [e[0] - e[a] for a, t in enumerate(menu) if t[0] == 1]) if L else 0.
        s, six = bool(L and rng.random() < .5), bool(L and rng.random() < .5)
        k = int(rng.integers(0, 31 * L)) if s else -1
        aS.append(s); a6.append(six); ch.append(k)
        seen['both'] += s and six; seen['onlyS'] += s and not six; seen['only6'] += six and not s
        b = Y[0, 29] - cal[i, 29]; v = b - q6[i, 29] if six else b
        rep = [a for a, t in enumerate(menu) if t[0] == 2]
        t = Y[rep[k], 29] - cal[i, 29] if s else b
        X.append([e[0], h, g] + ([D(b, y[29]) - D(v, y[29]), D(v, y[29]) - D(t, y[29])] if passed else []))
    fit = NS(calibration=cal, n6_fixed=q6, s_choice=np.array(ch), acted={'S|F0': np.array(aS), 'N6|F0': np.array(a6)})
    doc = E.seed(20261007, n, held, M, fit if passed else None)
    statuses.add((doc['status'], str(doc['failure'])))
    X = np.array(X)
    for j, c in enumerate(['E_FDE', 'H_FDE', 'Hdel_FDE', 'W4_FDE', 'W2_FDE'][:X.shape[1]]):
        cell = doc['cells'][c]
        if n <= 4:
            assert cell == {'support': n, 'suppressed_small_cell': True} and doc['replicates'] == []; seen['small'] += 1; continue
        x = X[:, j]
        worst = max(worst, abs(cell['point'] - math.fsum(x) / n), abs(cell['se_mm'] - np.std(x, ddof=1) / math.sqrt(n)),
                    np.abs(np.array(doc['replicates'])[:, j] - X[M[:2000], j].mean(1)).max())
        assert len(doc['replicates']) == 2000 and cell['support'] == n and cell['unit'] == 'mm'
print('1. random problems', statuses, seen, 'largest difference %.1e mm' % worst)

load = lambda f: json.loads((FF6 / f / 'F_endpoint').read_bytes().partition(b'\n')[0])['document']
good = {20261006: load('s06'), 20261007: load('s07'), 20261008: load('s08')}
bad = {s: load('s0%d_refused' % (s - 20261000)) for s in good}
for name, docs, passers in (('three pass', good, list(good)), ('two pass', {**good, 20261007: bad[20261007]}, [20261006, 20261008]),
                            ('one passes', {**bad, 20261008: good[20261008]}, [20261008]), ('none passes', bad, []),
                            ('seed that did not pass has no record', {**good, 20261007: None}, [20261006, 20261008]),
                            ('W cells of a seed that did not pass', good, [20261006, 20261008])):
    x = E.together(docs, passers)
    print('2. %-38s status %s %s pooled %s label %s reason %s' % (name, x['status'], x['failure'], None if x['pooled'] is None else
          {k: round(v['point'], 3) for k, v in x['pooled'].items()}, x['label'], x['reason']))

import check_records34 as R, check_extra34 as X34
fde = []
for i in range(d.n):
    m, raw, y, _, _ = d.window(d.SEEDS[0], i, 6, True, 'raw')
    fde.append(D(raw['traj'][0, raw['probs'][0].argmax(), 29].astype(float), y[29]))
print('3. unchanged seed 06', R.verdict(FF6 / 's06'))
for arm, where in (('F_product', 'head'), ('F_statistics', 'head'), ('F_endpoint', 'document'), ('F_profile', 'document'), ('C_profile', 'document')):
    folder = MINE / ('list_' + arm)
    if folder.exists(): shutil.rmtree(folder)
    folder.mkdir()
    for f in (FF6 / 's06').iterdir():
        b = f.read_bytes()
        if f.name == arm:
            line, _, rest = b.partition(b'\n'); h = json.loads(line)
            (h if where == 'head' else h['document'])['last'] = fde
            b = (json.dumps(h, sort_keys=True, separators=(',', ':')) + '\n').encode() + rest
        (folder / f.name).write_bytes(b)
    print('   25 per-window S0 FDEs as a JSON list "last" in', arm, '->', R.verdict(folder))
folder = MINE / 'list_member'
if folder.exists(): shutil.rmtree(folder)
folder.mkdir()
for f in (FF6 / 'jointA/aggregate').iterdir():
    (folder / f.name).write_bytes(f.read_bytes())
print('   joint member unchanged', [X34.verdict(folder, 25)[k] for k in (0, 1)])
p = folder / 'MTR_F_ENDPOINT_PRIVATE.json'
x = json.loads(p.read_bytes()); x['last'] = fde; x['seeds']['20261006']['replicates'] = good[20261006]['replicates']
p.write_bytes((json.dumps(x, sort_keys=True, separators=(',', ':')) + '\n').encode())
import hashlib
e = json.loads((folder / 'MTR_F_EXIT.json').read_bytes()); e['endpoint'] = hashlib.sha256(p.read_bytes()).hexdigest()
(folder / 'MTR_F_EXIT.json').write_bytes((json.dumps(e, sort_keys=True, separators=(',', ':')) + '\n').encode())
print('   the list and the replicates put into the joint member', [X34.verdict(folder, 25)[k] for k in (0, 1)])
