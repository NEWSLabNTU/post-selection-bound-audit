"""One made-up seed in its own process, the way the first read is laid out: one process per seed.
Usage: run_seed30.py <seed> <new folder> <large windows> <good|bad gate> [names whose write must fail ...]"""
import json
import sys
import time
from pathlib import Path

import made30 as d
import staged_r2 as staged

seed, folder, large, good, refuse = int(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5:]
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(seed, large, good == 'good', reads)
sink = d.Folder(folder, refuse)
t = time.time()
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, sink, binding)
(folder / 'receipts.json').write_text(json.dumps(dict(
    seed=seed, receipts=z.receipts, unrecorded=z.unrecorded, C_failure=z.failure, passed=bool(z.product.gate['pass']),
    reads=reads, log=sink.log), indent=1, sort_keys=True), 'utf-8', newline='\n')
print(seed, 'gate', z.product.gate, 'reads', reads, 'seconds %.1f' % (time.time() - t))
print(sink.log, z.unrecorded, z.failure)
