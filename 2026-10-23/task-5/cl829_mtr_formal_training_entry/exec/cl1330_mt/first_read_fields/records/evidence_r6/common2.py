"""Reviewer's own helper. Imports the programs under test unchanged; run one made-up seed with patches in memory."""
import json, sys, time, gc
from pathlib import Path
HERE = Path(__file__).resolve().parent
TASK = Path(r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
SEALED = Path(r'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
sys.path.insert(0, str(TASK))
import made35 as d
import numpy as np
import projection33, profile33, endpoint34
import staged_r6 as staged

def run(name, seed=20261006, good=True, refuse=(), broken=False, sink=None, large=6):
    reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
    view, cert, order, binding = d.seed_inputs(seed, large, good, reads)
    if broken:
        cert.stream = d.broken(cert.stream)
    folder = HERE / name
    box = sink or d.Folder(folder, refuse)
    t = time.time()
    try:
        z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert, order, box, binding)
    except BaseException as e:
        print(name, 'SEED ENDED BY', type(e).__name__, e, '| log', box.log)
        return None, box, reads
    print('%s: projection %s %s | 12b %s %s | 12b C %s %s | endpoint %s %s | C failure %s | unrecorded %s | unfinished %s | reads %s | %.1f s' % (
        name, z.projection['status'], z.projection.get('failure'), z.profile['status'], z.profile.get('failure'),
        z.profile_C and z.profile_C['status'], z.profile_C and z.profile_C.get('failure'), z.endpoint['status'], z.endpoint.get('failure'),
        z.failure, z.unrecorded, staged.unfinished(z), reads, time.time() - t))
    return z, box, reads

def same(folder, arms, ref='s06'):
    return {a: (folder / a).read_bytes() == (SEALED / ref / a).read_bytes() for a in arms if (folder / a).exists()}
