"""(a) from end to end: seed 07 is read with two window names exchanged in its ordered list (same number, same index pin), then the joint step
with 06 and 08, the writer, and both acceptance programs. Also with 07 and 08 passing and 06 refused, and 06's records taken away."""
import json, sys
from pathlib import Path
import made30, made31, made35 as d
import staged_r9 as staged, check_extra39 as X, check_records39 as R, mtr_sink39 as sink
import mtr_parent29, paper29, run_sink_r1 as base
from fit29 import dual
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
out = W / 'ff9_rev1' / ('otherlist_%d' % len(list((W / 'ff9_rev1').glob('otherlist_*')))); out.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
right = d.ids
swap = list(right); swap[3], swap[4] = swap[4], swap[3]
d.ids = tuple(swap)                                          # made35.window() and seed_inputs() take the names from here
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
made35_ids = d.window(d.SEEDS[1], 3, 6, True)[0].sid
print('window 3 is now', made35_ids, 'instead of', right[3])
view, cert, order, binding = d.seed_inputs(d.SEEDS[1], 6, True, reads)
z = staged.seed_stage(d.SEEDS[1], d.ids, range(d.n), view, d.draws, cert, order, d.Folder(out / 's07'), binding)
(out / 's07' / 'receipts.json').write_text(json.dumps(dict(handed=staged.handed(z))), 'utf-8')
print('07:', z.product.gate['pass'], z.projection['status'], z.endpoint['status'], staged.unfinished(z), '| its own records:', R.verdict(out / 's07')[:4])
d.ids = right
def whole(name, folders):
    seeds = [(J(f / 'receipts.json')['handed'], [f]) for f in folders]
    parts = {h['seed']: staged.restore(h, lambda arm, f=f: (f[0] / arm).read_bytes(), d.index) for h, f in seeds}
    r = staged.combined(parts, right, d.draws, d.index); staged.beside(r, parts, right); p = staged.paired(r, parts, d.draws)
    ticks = iter(range(1000, 2000)); o = base.Origin(out / name)
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(ticks), offered=d.SEEDS, paired=p)[0]
    e = J(o.root / sink.NAMES['endpoint']); q = J(o.root / sink.NAMES['projection'])
    print('%s: writer %s | endpoint %s %s | bands %s | %s | projection %s %s' % (name, rc, e['status'], e['failure'], e['pooled'] and [c['ci95'] for c in e['pooled'].values()],
          e['reason'], q['status'], {k: v['category'] for k, v in q['analysis_status'].items()}))
    v = X.verdict(o.root, seeds); print('   check_extra39:', v[0], v[1][:3])
T = W / 'ff9_t4'
whole('three pass', [T / 's06', out / 's07', T / 's08'])
whole('two pass', [T / 's06_refused', out / 's07', T / 's08'])
