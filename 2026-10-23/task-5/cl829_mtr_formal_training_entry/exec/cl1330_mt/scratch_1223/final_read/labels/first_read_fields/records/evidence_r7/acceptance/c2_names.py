"""Records written at the fifth try: two tries fail in the seed's process, two in a first finish(), the fifth holds."""
from common3 import *
from types import SimpleNamespace as NS
seed, folder = S[0], HERE / 'c2_seed'
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(seed, 6, True, reads, 'raw')
arms = ('F_projection', 'F_profile', 'F_endpoint', 'C_profile')
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, d.Folder(folder, [a + q for a in arms for q in ('', '_2')]), binding)
print('open after the seed', staged.unfinished(z))
left = staged.finish(z, d.Folder(HERE / 'c2_later1', [a + q for a in arms for q in ('_3', '_4')]), d.draws)
print('open after the first finish', left)
left = staged.finish(z, d.Folder(HERE / 'c2_later2'), d.draws)
print('open after the second finish', left, sorted(p.name for p in (HERE / 'c2_later2').iterdir()))
places = [folder, HERE / 'c2_later1', HERE / 'c2_later2']
print('check_records36', K.verdict(*places))
parts = {}
h = staged.handed(z)
x = staged.restore(h, lambda arm: next(q / arm for q in places if (q / arm).exists()).read_bytes(), d.index); parts[x.seed] = x
for f in ('s07', 's08'):
    x = staged.restore(J(SEALED / f / 'receipts.json')['handed'], lambda arm: (SEALED / f / arm).read_bytes(), d.index); parts[x.seed] = x
r = staged.combined(parts, d.ids, d.draws, d.index); staged.beside(r, parts, d.ids); p = staged.paired(r, parts, d.draws)
origin = base.Origin(HERE / 'c2_joint'); ticks = iter(range(1000, 2000))
rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks), offered=S, paired=p)[0]
code, bad, held = X.verdict(origin.root, d.n, [places, [SEALED / 's07'], [SEALED / 's08']])
print('writer', rc, '| check_extra36', code, len(bad), bad)
good = J(SEALED / 'jointA/aggregate' / N['projection']); mine = J(origin.root / N['projection'])
print('projection equal to the good run but for records:', {k: v for k, v in good.items() if k != 'records'} == {k: v for k, v in mine.items() if k != 'records'}, mine['records']['20261006'])
