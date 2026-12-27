"""D: can a held-back cell of item 12b be computed from the cells beside it?  E: what single tests establish."""
import json, sys, time
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path.insert(0, str(F))
import made32 as d
import numpy as np
import projection32, profile32
from fit29 import native, cl240_core, cl247_core
ff3 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff3')
x = json.loads((ff3 / 'jointA/aggregate/MTR_F_PROFILE_PRIVATE.json').read_bytes())
for s in map(str, d.SEEDS):
    c = x['seeds'][s]['cells']
    truth = []
    for i in range(d.n):
        m, raw, y, cv, _ = d.window(int(s), i, 6, True, 'raw')
        a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
        truth.append(profile32.window(a, y, cv, m.history, m.history['s0_obj_trajs'][0, 20, 35]))
    worst = 0
    for j, label in enumerate(('mean64', 'top1')):
        for k, t in enumerate((10, 20, 30)):
            g = lambda cell: c['%s_%d_%s' % (label, t, cell)]
            tot = lambda v: v['n'] * v['mean_m']
            got = tot(g('all')) - tot(g('p1')) - tot(g('p2'))
            one = [r[2][j, k] for r in truth if r[0] == 0]
            assert len(one) == 1 == g('p0')['n'] and set(g('p0')) == {'n'}
            worst = max(worst, abs(got - one[0]))
            if s == str(d.SEEDS[0]): print('%s %s %2d frames: p0 published as n=1 only; recovered %.12f, true signed error of that window %.12f' % (s, label, t, got, one[0]))
    print(s, 'largest difference between recovered and true', worst)
    miss = [i for i, r in enumerate(truth) if r[1] < 0]
    print(s, 'windows without a0', [(i, truth[i][0]) for i in miss], 'a0_missing published', x['seeds'][s]['a0_missing'])
    v = [q for q in c.values() if q['n'] > 4]
    print(s, 'cells with values', len(v), 'of which band null', sum(q['A95'] is None for q in v), '-> named by verdict: none (it lists n<=4 only)')
print('gate or passer named in the 12b member:', [k for k in x], [k for k in x['seeds'][str(d.SEEDS[0])] if 'gate' in k])
r = json.loads((ff3 / 'jointB/aggregate/MTR_F_PROFILE_PRIVATE.json').read_bytes())
q = r['seeds'][str(d.SEEDS[1])]
print('jointB: seed 07 failed its gate; its 12b entry: status', q['status'], 'mean64_30_all', q['cells']['mean64_30_all'], 'keys', [k for k in q])

# E5: which field differs in the wrong way of comparing places
K = projection32.ready()
m, raw, y, cv, _ = d.window(d.SEEDS[0], 12, 6, True, 'six')
kinds = [t[0] for t in m.physical]
q, prob, keep = raw['traj'].astype(np.float64), raw['probs'], raw['kept_ids'].copy()
swap = keep.copy(); swap[5] = [3, 0, 5, 1, 2, 4]
row = np.arange(len(q))[:, None]
u = projection32.window(K, m.sid, 2, kinds, q[row, swap], np.tile(np.arange(6), (len(q), 1)), prob[row, swap], y)
v = projection32.window(K, m.sid, 2, kinds, q, swap, prob, y)
print('places against IDs, fields that differ:', [(k, a) for k in u.fields for a in ('d', 'delta', 'switched', 'error') if not np.array_equal(getattr(u.fields[k], a), getattr(v.fields[k], a))],
      [a for a in ('entered', 'left', 'top_outside') if not np.array_equal(getattr(u, a), getattr(v, a))])
# E3: both sides of the bound, both versions
for method in ('min6', 'top1'):
    for sign in (1, -1):
        w = projection32.window(K, m.sid, 2, kinds, q, keep, prob, y)
        w.fields[method].d[3] += sign * 1000.
        try:
            projection32.accumulator(K).add(w, {k: np.zeros((0, 30, 2)) for k in ('top1', 'min6')}); res = 'NOT stopped'
        except Exception as e: res = '%s: %s' % (type(e).__name__, e)
        print('bound,', method, 'D %+d m:' % sign, res)
# E11: the part inside the label stream, which run_scale32 leaves out
m, raw, y, cv, _ = d.window(d.SEEDS[0], 12, 6, True, 'raw')
a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
h, b = projection32.Held(K), profile32.Held()
t = time.perf_counter()
for i in range(100): h.add(m, a, y)
t1 = time.perf_counter()
for i in range(100): b.add(a, y, cv, m.history, 6.)
t2 = time.perf_counter()
print('in the stream per window: projection %.2f ms, 12b %.2f ms; 5,858 windows %.0f s' % ((t1-t)*10, (t2-t1)*10, (t2-t)*58.58), h.failure, b.failure)
base = lambda z: z if z.base is None else z.base
r = h.rows[0]
print('bytes really held per window', sum(base(getattr(f, k)).nbytes for f in r.fields.values() for k in ('d', 'delta', 'switched', 'error')))
pins = {l.split('\t')[1] if len(l.split('\t')[0]) == 64 else l.split('\t')[0] for l in (d.B / 'cand/mtr/OVERLAY.tsv').read_text('utf-8').splitlines()}
print('fit29 files not in the pinned list:', sorted({p.name for p in (d.B / 'collect_01/fit29').glob('*.py')} - pins), '| loaded three module', projection32.sys.modules.get('fit29.three_r3'))
print('numpy here', np.__version__, 'python', sys.version.split()[0])
