"""The later joint process: opens only the sealed records of the three seed processes, then runs combined(),
paired() and the new writer. Compares with the original all-in-memory route when a reference folder is given.
Usage: run_joint31.py <new folder> <seed 06 folder> <seed 07 folder> <seed 08 folder> <reference folder>
       <gate07: pass|refused> <large windows of seed 08>"""
import json
import sys
from pathlib import Path

import made31 as d
import check_statistics31
import fields31
import staged_r3 as staged
import mtr_sink31 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual

out, folders, ref = Path(sys.argv[1]), [Path(x) for x in sys.argv[2:5]], Path(sys.argv[5])
passed07, large08 = sys.argv[6] == 'pass', int(sys.argv[7])
out.mkdir(parents=True)
J = lambda p: json.loads(Path(p).read_bytes())
rec = [J(f / 'receipts.json') for f in folders]
rec = [dict(x, **x['handed']) for x in rec]
names = {True: {'F', 'F_product', 'F_statistics', 'C', 'C_product'}, False: {'F', 'F_product', 'F_statistics'}}
for x, f, ok in zip(rec, folders, (True, passed07, True)):
    d.check('%d: gate' % x['seed'], x['passed'], ok)
    d.check('%d: records sealed, none failed' % x['seed'], (set(x['receipts']), x['unrecorded'], x['failure']),
            (names[ok], {}, None))
    d.check('%d: every stream taken once from start to end, C only after the gate' % x['seed'], x['reads'],
            {'F': d.n, 'second view': d.n if ok else 0, 'C': d.n if ok else 0, 'O_CERT': d.n if ok else 0})
opened = []


def reader(folder):
    def read(arm):
        opened.append(folder.name + '/' + arm)
        return (folder / arm).read_bytes()
    return read


parts = {x['seed']: staged.restore(x['handed'], reader(f), d.index) for x, f in zip(rec, folders)}
d.check('the joint step opens the derived records only, never the F or C journal',
        sorted({o.split('/')[1] for o in opened}), ['C_product', 'F_product', 'F_statistics'])
r = staged.combined(parts, d.ids, d.draws, d.index)
p = staged.paired(r, parts, d.draws)
ticks = iter(range(1000, 2000))
origin = base.Origin(out / 'aggregate')
rc, note, pins = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks),
                             offered=d.SEEDS, paired=p)
N = sink.NAMES
d.check('new writer: status', (rc, note), (0, 'main and supplement received'))
d.check('new writer: order of the bound members', [x for x, _ in origin.bound],
        [N[k] for k in ('primary', 'supplement', 'certificate', 'statistics', 'exit')])
for k in ('primary', 'supplement', 'certificate'):
    d.check('%s: same bytes as the original route and the original writer' % N[k],
            d.H((origin.root / N[k]).read_bytes()), d.H((ref / 'aggregate' / N[k]).read_bytes()))
got, want = J(origin.root / N['statistics']), J(ref / 'in_memory.json')
d.check('statistics of all three seeds: equal to what the original route held in memory',
        d.H(sink.wire(got['gates'])), d.H(sink.wire(want['gates'])))
d.check('item 12a, native totals, threshold and certificate pairs: equal to what was in memory',
        got['beside_the_tables'], want['beside_the_tables'])
whole = J(ref / 'gates_whole.json')
# The table is whole: same names as the bootstrap returned, and every cell with more than four windows is unchanged.
for s in map(str, d.SEEDS):
    d.check(s + ': names kept', sorted(got['gates'][s]), sorted(whole[s]))
    few = {k for k, v in whole[s].items() if v.get('n', 5) <= 4}
    d.check(s + ': cells above four windows unchanged',
            {k: v for k, v in got['gates'][s].items() if k not in few}
            == {k: v for k, v in whole[s].items() if k not in few}, True)
    d.check(s + ': cells of four or fewer hold the count only (%d cells)' % len(few),
            all(got['gates'][s][k] == {'n': whole[s][k]['n']} for k in few), True)
e = J(origin.root / N['exit'])
d.check('exit record: pin and note of the statistics, no second read',
        (e['statistics'], e['statistics_note'], e['second_read_requested'], e['status']),
        (d.H((origin.root / N['statistics']).read_bytes()), 'recorded', False, 0))
code, absent, held = check_statistics31.verdict(origin.root / N['statistics'])
want_held = [] if large08 > 4 else [(d.SEEDS[2], k, large08) for k in fields31.KEYS if k.startswith('alignment_')]
d.check('acceptance check', (code, absent, held), (0 if large08 > 4 else 2, [], want_held))
if large08 <= 4:
    x = whole[str(d.SEEDS[2])]['alignment_raw_U32']
    d.check('small cell: the bootstrap did return values there', sorted(x),
            ['ci95', 'mean', 'median', 'n', 'q25', 'q75'])
    texts = [f.read_bytes().split(b'\n', 1)[0] if f.parent != origin.root else f.read_bytes()
             for f in [origin.root / v for v in N.values()] + [folders[2] / 'F_statistics', folders[2] / 'F_product']]
    values = [json.dumps(whole[str(d.SEEDS[2])][k][q]).encode() for k in fields31.KEYS if k.startswith('alignment_')
              for q in ('mean', 'median', 'q25', 'q75')]
    d.check('small cell: none of its %d values appears in any file text' % len(values),
            [v for v in values if v not in (b'0.0', b'0') and any(v in t for t in texts)], [])
sys.exit(d.done())
