"""scan118_landed_02.sh = scan118_landed.sh restricted to the four arms of the subset, plus: the list of affected windows per arm, the shards of the first check job that hold them, and where the two stopped shards stopped."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = (H / 'scripts/scan118_landed.sh').read_text(encoding='utf-8')
def r(x, y):
    global t; assert t.count(x) == 1, (t.count(x), x[:60]); t = t.replace(x, y)
r("ARMS = [('N1', 1, i, a) for i, a in enumerate((.1, .3, 1., 3.))] + [('N1b', 3, i, a) for i, a in enumerate((.1, .3, 1., 3.))] + [('N2', 2, i, a) for i, a in enumerate((.01, .1))]", "ARMS = [('N1', 1, 0, .1), ('N1b', 3, 0, .1), ('N2', 2, 0, .01), ('N2', 2, 1, .1)]")
r("print('windows with any', len(set().union(*wins.values())) if wins else 0)\n", """allw = set().union(*wins.values()); print('subset windows with any', len(allw), 'arms', {k: sorted(v) for k, v in wins.items()})
J = Path('/home/thsxw/dense_checks118_20261214'); L = {p.name[:-4]: p.read_text().split() for p in sorted((J / 'lists').glob('c*.txt'))}; hit = {k: [w for w in v if w in allw] for k, v in L.items()}
print('shards', len(L), 'shards with an affected window', sum(map(bool, hit.values()))); print('first twelve shards, affected windows', {k: hit[k] for k in list(L)[:12]})
for k in list(L)[:12]:
    d = next((J / 'marker').glob(k + '_*_a1')); w = [json.loads(x) for x in (d / 'timing.jsonl').read_text().splitlines()]; done = [x['window_id'] for x in w if x['arm'] == 'window_setup']; log = next((J / 'out').glob(k + '_*_a1')) / 'kd.log'; stop = 'not exact in float32' in log.read_text()
    part = [x['arm'] for x in w if x['window_id'] == done[-1]] if done else []; print('SHARD', k, 'windows', len(L[k]), 'window_setup lines', len(done), 'stopped' if stop else 'not stopped', 'last window_setup', done[-1] if done else None, 'next in list', L[k][L[k].index(done[-1]) + 1] if done and L[k].index(done[-1]) + 1 < len(L[k]) else None, 'affected', hit[k])
""")
(H / 'scripts/scan118_landed_02.sh').open('xb').write(t.encode()); print('ok')
