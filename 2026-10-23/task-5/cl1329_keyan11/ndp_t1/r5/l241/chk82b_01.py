"""Addition to item 1 of the start conditions of 2026-12-24 16:07: main.bind's formal-only branches.  In main.bind,
everything after 'if rehearsal: ... return ordered,fixture' (and line 82) runs only in a formal run, and the formal
--dry returns before main.bind (t1_run.py line 352).  In the real run main.bind runs after journal 'begin' and before
the first reserve: a failure there spends no seed but uses the attempt.  This outside program calls the real
main.bind once, with the formal configuration (bind_pc.fields(), scope T1) and the release's source, clearance and
positive_control, exactly as entry37 would: production counts, the three 64-hex fields, the three real NDPNet ledger
streams (manifest, readback, checkpoints), the full S0/F0 scan with actual_prepare, the NDPNet order.  Label guard on.
Ledgers are model outputs (label-free).  Opens no scene, no truth, no locator.  Writes nothing.
Usage: python -I -B chk82b_01.py ROOT"""
import hashlib
import os
import resource
import sys
import time
import traceback
from contextlib import ExitStack
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
CORES = {8, 11, 15, 16, 17, 18, 21, 22}
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
SITE_SHA = '5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b'
MAIN_SHA = '267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e'
LINKS = dict(source='4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c',
             clearance='440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915',
             positive_control='25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471')


def say(*a):
    print(*a, flush=True)


code, t1 = ROOT / 'code', ROOT / 't1'
sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
import t1_site as site
guard = site.LabelGuard(ROOT, sys.prefix)
sys.addaudithook(guard.hook)
guard.active = True
os.sched_setaffinity(0, CORES)
import numpy as np
import torch
torch.set_num_threads(1)
torch.set_num_interop_threads(1)
if hashlib.sha256(Path(site.__file__).read_bytes()).hexdigest() != SITE_SHA:
    raise SystemExit('t1_site digest')
import entry37 as t
t.version()
import main
import bind_pc
if hashlib.sha256(Path(main.__file__).read_bytes()).hexdigest() != MAIN_SHA:
    raise SystemExit('main digest')
bind_pc.CODE = code
bind_pc.PC = t1 / 'ndp'
cfg, _ = bind_pc.fields()
cfg.update(LINKS)
say('CFG scope', cfg['scope'], 'model', cfg['model'], 'ledgers', sorted(cfg['ledgers']))
t0 = time.time()
ok = False
try:
    with ExitStack() as stack:
        ordered, dbs = main.bind(cfg, stack)
        say('BIND returned windows', len(ordered), 'actions', sum(m['actions'] for m in ordered), 'seeds', list(dbs))
        for seed, (db, b) in dbs.items():
            say('SEED', seed, 'checkpoint', db.checkpoint, 'manifest', b['manifest'])
        ok = len(ordered) == 5858 and list(dbs) == [20261006, 20261007, 20261008]
except Exception as e:
    say('BIND_FAILED', type(e).__name__, str(e)[:200])
    for line in traceback.format_exc().splitlines()[-6:]:
        say('TRACE', line)
say('SECONDS %.1f' % (time.time() - t0), 'PEAK_KIB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
say('GUARD refused', guard.refused, 'outside_opened', sorted(guard.outside))
say('CHK82B_RESULT', 'PASS' if ok and not guard.refused else 'FAIL')
