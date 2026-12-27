"""Every correct set of members this data can make: gates, C there / not offered / broken, who is offered, records of finish(), kinds of windows.
Expected of check_extra38: nothing refused except the arm-C lines of a passer without C."""
import itertools
src = open('extra_a.py', encoding='utf-8').read().split("def case(")[0].replace('extra_a_', 'matrix_')
exec(src)
import numpy as np
from womdr import draws as WD
def one(tag, seeds, offered, draws=d.draws):
    """seeds: (state file, folders)"""
    parts = {}
    for state, folders in seeds:
        read = lambda arm: next(f / arm for f in folders if (f / arm).exists()).read_bytes()
        x = staged.restore(J(state)['handed'], read, d.index); parts[x.seed] = x
    r = staged.combined(parts, d.ids, draws, d.index); staged.beside(r, parts, d.ids); p = staged.paired(r, parts, draws)
    origin = base.Origin(out / tag)
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: 7, offered=offered, paired=p)
    code, bad, held = X.verdict(origin.root, [(J(s)['handed'], f) for s, f in seeds])
    return rc[0], code, bad, len(held)
S = lambda name, late=False: (runs / name / ('finished.json' if late else 'receipts.json'), [runs / name] + [runs / name / 'later'] * late)
six = [S('s06'), S('s06_refused'), S('s06_no_C'), S('s06_C_breaks'), S('s06_menus'), S('s06_flat'), S('s06_paths_stream', True), S('s06_write_none', True), S('s06_cert_stream', True), S('s06_ends_compute_unwritten', True), S('s06_no_status', True)]
rest = [(S('s07'), S('s08')), (S('s07_refused'), S('s08')), (S('s07_refused'), S('s08_refused'))]
tally, odd, k = {}, [], 0
for a in six:
    for b in rest[:0]:
        seeds = (a,) + b
        has = [J(s)['handed'] for s, f in seeds]
        withC = [h['seed'] for h in has if 'C' in h['receipts'] or h['failure']]
        passers = [J(s)['handed']['seed'] for s, f in seeds if J(s)['passed']]
        for offered in {tuple(d.SEEDS), tuple(withC), tuple(passers)}:
            if a is six[2] and offered == tuple(passers) and offered == tuple(withC): continue
            k += 1
            rc, code, bad, held = one(str(k), seeds, offered)
            want = [h['seed'] for h in has if h['seed'] in passers and 'C' not in h['receipts']]
            ok = len(bad) == len(want) and all(x.startswith('item 12b, arm C, %d: C_' % s) for x, s in zip(bad, want))
            tally[(rc, code, len(bad))] = tally.get((rc, code, len(bad)), 0) + 1
            if not ok: odd.append(([f[0].name for s, f in seeds], offered, rc, code, bad))
0 and print(k, 'sets; (status of the joint step, exit of the check, lines of refusal): number', tally, '\nnot as expected:', len(odd), odd[:3])
g = (S('s06'), S('s07'), S('s08'))
for tag, m in (('built in two calls as womdr/draws.py does', WD.build_matrix(d.n)), ('int32', d.draws.astype('int32')), ('Fortran order in memory', np.asfortranarray(d.draws))):
    print('draws', tag, one('draws ' + tag.replace('/', ' '), g, d.SEEDS, m))
