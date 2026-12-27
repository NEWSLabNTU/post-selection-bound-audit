"""finish() with second passes of my own. Usage: t6_second.py <case>. The first pass loses the collection of the projection (and of item
12b) at the tenth window, as in run_seed39.py; everything else is as delivered."""
import json, sys
from pathlib import Path
import made35 as d
import numpy as np
import projection39 as P, profile39 as Q, staged_r9 as staged, check_records39 as R
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
case, seed = sys.argv[1], d.SEEDS[0]
out = W / 'ff9_rev1' / ('second_' + case)
def tenth(f):
    calls = []
    def g(*a):
        calls.append(1)
        if len(calls) == 10: raise ValueError('made-up fault')
        return f(*a)
    return g
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(seed, 6, True, reads)
keep = P.window, Q.window
P.window = tenth(P.window)
if case == 'history': Q.window = tenth(Q.window)
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, d.Folder(out / 'seed'), binding)
P.window, Q.window = keep
print(case, 'open after the first pass:', staged.unfinished(z))
right = lambda: ((m, raw) for m, raw, *_ in (d.window(seed, i, 6, True) for i in range(d.n)))
right_C = lambda: ((m, d.certificate(seed, m.superset_index, raw)) for m, raw in right())
def ids_changed(once):
    """Paths, probabilities, Top-1 and the best path of every input as they were. In the deletions one of the six IDs that is not the best
    of its input is another one that is no better: another NMS list for the same forward."""
    done = False
    for i, (m, raw) in enumerate(right()):
        k = raw['kept_ids'].copy(); y = z.held.truth[i]
        j = 1000 * np.linalg.norm(raw['traj'].astype(float) - y, axis=-1).mean(-1)
        for a in range(len(k)):
            if m.physical[a][0] != 1 or done: continue
            low = j[a, k[a]].min()
            best0 = min(int(x) for x in k[0] if j[0, x] == j[0, k[0]].min())
            for p in range(6):
                if k[a, p] == best0 and j[a, k[a, p]] > low or not once and j[a, k[a, p]] > low and p == 5:
                    other = [x for x in range(64) if x not in k[a] and j[a, x] > low]
                    if other: k[a, p] = other[0]; done = once
                    break
        yield m, dict(raw, kept_ids=k, kept_traj=raw['traj'][np.arange(len(k))[:, None], k])
def history_changed():
    for m, raw in right():
        h = {q: np.array(v) for q, v in m.history.items()}
        h['s0_obj_trajs'][0, :19, 0] -= 3.                     # the same current speed, another past
        yield d.NS(**dict(vars(m), history=h)), raw
def layout():
    for m, raw in right(): yield m, dict(raw, traj=np.asfortranarray(raw['traj']))
def wide():
    for m, raw in right(): yield m, dict(raw, traj=raw['traj'].astype(np.float64), kept_traj=raw['kept_traj'].astype(np.float64))
def order_changed():
    for m, raw in right():
        k = raw['kept_ids'][:, ::-1].copy(); yield m, dict(raw, kept_ids=k, kept_traj=raw['traj'][np.arange(len(k))[:, None], k])
stream = dict(right=right, one_id=lambda: ids_changed(True), ids=lambda: ids_changed(False), history=history_changed, layout=layout, float64=wide,
              order=order_changed)[case]
try:
    left = staged.finish(z, d.Folder(out / 'later'), d.draws, stream(), right_C())
    print('  second pass TAKEN, left', left)
except Exception as e:
    print('  second pass REFUSED', type(e).__name__, 'open', staged.unfinished(z)); sys.exit()
v = R.verdict(out / 'seed', out / 'later')
print('  check_records39:', v[:4])
get = lambda p: json.loads(p.read_bytes().partition(b'\n')[0])['document']
def differ(a, b, at=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)): yield from differ(a.get(k), b.get(k), at + '/' + k)
    elif a != b: yield at, a, b
for arm in ('F_projection', 'F_profile'):
    p = out / 'later' / (arm + '_2')
    if p.exists():
        x = list(differ(get(W / 'ff9_t4/s06' / arm), get(p)))
        print('  %s against the record of the good run: %d places differ' % (arm, len(x)))
        for q in [q for q in x if 'replicates' not in q[0]][:8]: print('     ', str(q)[:150])
