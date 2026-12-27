from rv_common import *
import struct
sys.path.insert(0, str(F / 'orig'))
import staged as old
import mtr_sink29_r2 as sink29
out = R / 'd'; out.mkdir()
# all three seeds refused by the gate, end to end, new route in "two processes" and original route
parts = {}
for s in d.SEEDS:
    p, f = stage(s, out / str(s), good=False)
    parts[s] = back(s, p.receipts, out / str(s))
rc, root, r, pr = finish(parts, out / 'new')
print('none passed |', rc[:2], sorted(x.name for x in root.iterdir()), '| check', check_statistics30.verdict(root / sink.NAMES['statistics'])[0], '| threshold', r.threshold)
live = {}
for s in d.SEEDS:
    view, cert, order, binding = d.seed_inputs(s, 7, False, reads())
    live[s] = old.seed_stage(s, d.ids, range(d.n), view, d.draws, cert, order, d.Folder(out / ('old%d' % s)), binding)
ro = old.combined(live, d.ids, d.draws, d.index)
print('threshold equal', ro.threshold == r.threshold, 'F journal equal', [(out / str(s) / 'F').read_bytes() == (out / ('old%d' % s) / 'F').read_bytes() for s in d.SEEDS])
# journals of the passing seeds against the original route
for a, b, arms in (('s06', 'refA/20261006', 'FC'), ('s07', 'refA/20261007', 'FC'), ('s08', 'refA/20261008', 'FC'), ('s06_lost', 'refB/20261006', 'FC'), ('s07_refused', 'refB/20261007', 'F'), ('s08_four', 'refB/20261008', 'FC')):
    print('journals', a, [(k, (W / a / k).read_bytes() == (W / b / k).read_bytes()) for k in arms])
# small cells of 08: every value of every cell with n<=4, band ends included, as text and as binary, in all files
whole = J(W / 'refB/gates_whole.json')[str(d.SEEDS[2])]
vals = {}
def flat(v):
    if isinstance(v, dict): return [y for x in v.values() for y in flat(x)]
    if isinstance(v, list): return [y for x in v for y in flat(x)]
    return [v]
for k, v in whole.items():
    if 'n' in v and v['n'] <= 4:
        for q in v:
            if q not in ('n', 'support'):
                for x in flat(v[q]):
                    if isinstance(x, float) and x not in (0., 1., .5): vals.setdefault(x, []).append(k + '.' + q)
files = [W / 's08_four' / x for x in ('F_product', 'F_statistics', 'C_product')] + sorted((W / 'jointB/aggregate').iterdir())
hits = []
for f in files:
    b = f.read_bytes()
    for x, who in vals.items():
        if repr(x).encode() in b or struct.pack('<d', x) in b: hits.append((f.name, x, who))
print('small-cell values looked for', len(vals), 'hits', hits)
print('digests of the program files against PLAN_DIGEST')
for l in (F / 'records/PLAN_DIGEST.txt').read_text('utf-8').splitlines()[1:]:
    h, n = l.split(' *'); print('  ', n, d.H((F / n).read_bytes()) == h)
