"""The other route: three_r3.collect, three made-up seeds in one process, through the new writer.
The writer takes the result of either route, so both are run once. This route computes no F-C pairs, so the
acceptance check must name that and nothing else.
Usage: run_collect31.py <new folder> <reference folder with the same made-up seeds>"""
import json
import sys
import time
from pathlib import Path
import made31 as d
import check_statistics31
import mtr_sink31 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual, joint, main, three_r3
import numpy as np

out, ref = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
views, cert, reads = {}, {}, {s: {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0} for s in d.SEEDS}


class Stream:
    def __init__(self, it):
        self.it = it

    def __len__(self):
        return d.n

    def __iter__(self):
        return self.it


for s in d.SEEDS:
    views[s], cert[s], _, _ = d.seed_inputs(s, 7, True, reads[s])
    cert[s].stream = Stream(cert[s].stream)
r = three_r3.collect(main, 'MTR', d.ids, list(range(d.n)), views, d.draws, certificate=cert)
origin, ticks = base.Origin(out / 'aggregate'), iter(range(1000, 2000))
rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks), offered=d.SEEDS)[0]
N, same = sink.NAMES, lambda k: (origin.root / N[k]).read_bytes() == (ref / 'aggregate' / N[k]).read_bytes()
got = json.loads((origin.root / N['statistics']).read_bytes())
want = json.loads((ref / 'in_memory.json').read_bytes())
d.check('collect route: status, tables equal to the staged route, statistics equal, acceptance',
        (rc, same('primary'), same('supplement'), got['gates'] == want['gates'],
         check_statistics31.verdict(origin.root / N['statistics']), r.certificate_failed),
        (0, True, True, True, (1, [('beside the tables', 'certificate_pairs, although C was received')], []), {}))
d.check('collect route: C status equal to the staged route', same('certificate'), True)
d.check('collect route: no per-seed file exists', sorted(x.name for x in out.rglob('*') if x.is_file()),
        sorted(N.values()))
# Time only: item 12a now runs in the seed's process. Same function, a cohort of the registered size.
g = np.random.Generator(np.random.PCG64(1))
a, b, M = g.random(5858), g.random(5858), g.integers(0, 5858, (20000, 5858))
t = time.time()
joint.placebo(a, b, M)
print('item 12a, one of six cells at 5,858 windows and 20,000 draws: %.1f s' % (time.time() - t))
sys.exit(d.done())
