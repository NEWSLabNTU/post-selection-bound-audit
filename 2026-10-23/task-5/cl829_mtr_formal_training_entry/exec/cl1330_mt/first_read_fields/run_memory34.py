"""The same made-up seeds through the ORIGINAL staged.py (167e690a), all in memory, then its combined(), paired()
and the ORIGINAL writer mtr_sink29_r2.py. Writes the reference the new route is compared with.
Usage: run_memory34.py <new folder> <large06> <gate06> <large07> <gate07> <large08> <gate08> [C_breaks: seed 06]"""
import json
import sys
from pathlib import Path

import made34 as d
import fields31
import staged
import mtr_sink29_r2 as sink29
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual

out, args = Path(sys.argv[1]), sys.argv[2:]
out.mkdir(parents=True)
parts = {}
for j, seed in enumerate(d.SEEDS):
    reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
    view, cert, order, binding = d.seed_inputs(seed, int(args[2 * j]), args[2 * j + 1] == 'good', reads)
    if 'C_breaks' in args and not j:
        cert.stream = d.broken(cert.stream)
    parts[seed] = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order,
                                    d.Folder(out / str(seed)), binding)
    print(seed, parts[seed].product.gate, reads, flush=True)
r = staged.combined(parts, d.ids, d.draws, d.index)
p = staged.paired(r, parts, d.draws)
ticks = iter(range(1000, 2000))
print(sink29.finish(r, dual.COLUMNS, paper29, mtr_parent29, base.Origin(out / 'aggregate'), base.Store(),
                    lambda: next(ticks), offered=d.SEEDS))
# What the original route returns and none of its files holds.
(out / 'in_memory.json').write_bytes(staged.wire(fields31.record(r, p)))
(out / 'gates_whole.json').write_bytes(staged.wire(fields31.plain({str(s): r.gates[s] for s in d.SEEDS})))
print('files written by the original route:', sorted(x.relative_to(out).as_posix() for x in out.rglob('*') if x.is_file()))
