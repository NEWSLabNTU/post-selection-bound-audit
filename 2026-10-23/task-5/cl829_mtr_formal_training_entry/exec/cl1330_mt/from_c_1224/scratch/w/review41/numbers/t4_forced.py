"""Cases the sets do not hold, forced into the generated set in memory: every candidate not valid at the current frame, every neighbour not valid
now, exactly 32 candidates, S0 with two equally probable paths, ego valid only now in a window with candidates, a neighbour with one early frame.
One seed through ledger41, prelabel's own comparison, seed_stage and check_records40. Usage: t4_forced.py <n> <cv rule>"""
import io, json, subprocess, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np
import common41 as c, generated41 as G, ledger41, staged_r10 as staged
from fit29 import main
from store41 import Sink, fresh
n, rule, seed = int(sys.argv[1]), sys.argv[2], 20261007


class Forced(G.Generated):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        full = [i for i in range(self.n) if self.L[i] >= 2 and i > 9]
        self.none_out, self.none_in, self.at32, self.tie, self.only20, self.early = full[:3], full[3:6], full[6], full[7:11], full[11], full[12]
        self.L[self.at32] = 32
        self.actions = [1 + a + a * b for a, b in zip(self.m, self.L)]
        self.counts = [self.n, sum(self.actions[:self.n]), sum(self.m[:self.n])]

    def _scene(self, i):
        z = super()._scene(i)
        k = z.m + z.L
        off = [] if i not in self.none_out + self.none_in + [self.early, self.only20] else (1 + z.pick if i in self.none_out else np.arange(1, z.m + 1) if i in self.none_in else [1] if i == self.early else [0])
        objects = z.stage['context'] + z.stage['outside']
        for j in off:
            if i == self.only20:
                z.seen[0, :20] = False
                continue
            z.seen[j, 20] = False
            if i == self.early:
                z.seen[j] = False
                z.seen[j, 4] = True
            if not z.seen[j].any():
                z.seen[j, 11] = True
            objects[j - 1].update(current_valid=False, current_distance=None, history_valid_frames=int(z.seen[j].sum()))
        return z

    def _paths(self, s, i):
        a = super()._paths(s, i)
        if i in self.tie:
            p, lead = a.p, a.lead
            j = (lead + 1) % 64
            p[0, j] = p[0, lead]; p[0] /= p[0].sum()
            first = min(j, lead)
            if first not in a.keep[0]:                   # the first of two equal ones is the winner; it must be offered
                a.keep[0, int(np.flatnonzero(a.keep[0] != lead)[0])] = first
        return a


root = fresh(Path(__file__).resolve().parent, 'forced_%s_%d' % (rule[:4], int(time.time())))
g = Forced(root / 'set', seeds=(seed,), n=n)
g.prepare('shared'); g.prepare(seed)
e = g.entries()
src = ledger41.Source(g, e['inputs'], e['ledgers'], e['counts'], rule)
src.roster(); src.histories(); src.open(seed)
q = e['labels']['seeds'][str(seed)]
y = list(np.load(io.BytesIO(g.get(q['truth']['path'], q['truth']['sha256'])))['y'])
marks = json.loads(g.get(q['annotations']['path'], q['annotations']['sha256']))
chosen = [frozenset(marks.get(s, dict(selected=()))['selected']) for s in src.ids]
for name, ii in (('no candidate valid now', g.none_out), ('no neighbour valid now', g.none_in), ('32 candidates', [g.at32]), ('ego only now', [g.only20]), ('neighbour with one early frame', [g.early])):
    print(name, [(i, len(src.fixed[i].outs), sum(x['current_valid'] for x in src.fixed[i].stage['context']), sum(x['current_valid'] for x in src.fixed[i].stage['outside']), src.cv[i] is None) for i in ii])
pair = c.paired(src, e, seed)
worst = [0., 0]


def seen(stream):
    for i, (m, raw, *_) in enumerate(stream):
        L = len(m.outs)
        common, ctx = main.features.history_columns(m.history, sum(s is not None for s in m.slots) - 1 + L, L)
        other, speed = ledger41.context(m)
        worst[0] = max(worst[0], float(np.abs(other - (np.zeros(18) if ctx is None else ctx)).max()))
        worst[1] += speed != common[4]
        if i in g.tie:
            p = raw['probs']
            print('  tie in S0 of window', i, 'paths', np.flatnonzero(p[0] == p[0].max()).tolist(), 'winner', int(raw['top1'][0]))
        yield m, raw
f = main.prelabel('MTR', seen(c.formal(src, seed, pair)), src.ids)
print('prelabel F', f, 'context difference %.3g, speeds unequal %d' % tuple(worst))
pair = c.paired(src, e, seed)
view = NS(seed=seed, model='MTR', cuts=src.cuts, table=ledger41.table(g, e['tables'][str(seed)], seed), tolerance=(1e-8, 1e-9),
          stream=c.formal(src, seed, pair, y, chosen), independent=c.second_view(src, seed, y))
cert = NS(seed=seed, ordered=src.ids, stream=c.certificate(src, seed, pair))
t = time.time()
out = staged.seed_stage(seed, src.ids, src.origin, view, c.registered(n), cert, pair.orders(), Sink(fresh(root, 'records'), lambda x: None), c.binding(src, e, seed))
print('gate', out.product.gate['pass'], 'failure', out.failure, 'unfinished', staged.unfinished(out), '%.0f s' % (time.time() - t), 'peak', c.peak_mb())
r = subprocess.run([sys.executable, '-B', str(Q / 'code/check_records40.py'), str(root / 'records')], capture_output=True)
print('check_records40', r.returncode, r.stdout.decode('utf-8', 'replace').strip().splitlines()[-1:], r.stderr.decode()[-300:])
