"""Joint route (restore, combined, beside, paired, mtr_sink34.finish) for a seed finished later, beside the good s07 and s08."""
from common7 import *
import check_extra36, check_records36, fields31
import mtr_sink34 as sink, mtr_parent29, paper29, run_sink_r1 as base
from fit29 import dual
J = lambda p: json.loads(Path(p).read_bytes())
def joint(name, first, places, others=('s07', 's08')):
    """first: handed() of seed 06; places: its folders"""
    parts = {}
    where = [[Path(p) for p in places]] + [[SEALED / o] for o in others]
    for st, w in zip([first] + [J(SEALED / o / 'receipts.json')['handed'] for o in others], where):
        def read(arm, w=w): return next(f / arm for f in w if (f / arm).exists()).read_bytes()
        x = staged.restore(json.loads(json.dumps(st)), read, d.index); parts[x.seed] = x
    r = staged.combined(parts, d.ids, d.draws, d.index); staged.beside(r, parts, d.ids); p = staged.paired(r, parts, d.draws)
    o = base.Origin(HERE / 'runs' / name); t = iter(range(1000, 2000))
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(t), offered=d.SEEDS, paired=p)[0]
    return rc, o.root, where
def compare(root, ref):
    out = {}
    for k, n in sink.NAMES.items():
        if k == 'exit': continue
        a, b = (root / n).read_bytes(), (ref / n).read_bytes()
        out[k] = 'same bytes' if a == b else 'same but for records' if n.endswith('json') and {**json.loads(a), 'records': 0} == {**json.loads(b), 'records': 0} else 'DIFFERENT'
    return out
if __name__ == '__main__':
    good = SEALED / 'jointA/aggregate'
    patch('paths_stream'); patch('bias_stream')
    z, box, _ = run('t3'); reset()
    y = snap(z)
    later = Box(HERE / 'runs/t3_right'); print(staged.finish(z, later, d.draws, F2(), C2()))
    rc, root, where = joint('t3_right_joint', staged.handed(z), (box.base, later.base))
    print('right streams: status', rc, compare(root, good), 'check_extra36', check_extra36.verdict(root, d.n, where)[:2])
    later = Box(HERE / 'runs/t3_wrong'); print(staged.finish(y, later, d.draws, F2(20261007), C2(20261007)))
    rc, root, where = joint('t3_wrong_joint', staged.handed(y), (box.base, later.base))
    print('streams of seed 07 for seed 06: status', rc, compare(root, good), '| check_records36', check_records36.verdict(box.base, later.base),
          '| check_extra36', check_extra36.verdict(root, d.n, where)[:2])
    f = lambda q: {s: [round(v['point']['primary'][k], 4) for k in 'LKp'] for s, v in J(q / sink.NAMES['projection'])['seeds'].items()}
    print('  L, K, p of the projection, good', f(good)); print('  L, K, p of the projection, now ', f(root))
    u = sorted(z.unrecorded); print(u)
