"""Review only: the entry's steps for one made-up release of pre06_53.py in ONE process (at most one python at a time here): parent41.prepare, the three label-free passes, the seed step of 06.
Every opening of a made-up label file, or of a file below the place a label-free release would close, is noted with the step that did it. The acceptance is not started from here."""
import json, os, sys, time
from pathlib import Path
here = Path(__file__).resolve().parent
KIT = here.parent / 'kit/code'
sys.path.insert(0, str(KIT))
STEP, SEEN = ['start'], []
def watch(event, args):
    if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
        p = os.fsdecode(args[0])
        if 'MADE_UP_' in p or 'closed_dummy' in p or 'NO_ACCESS_LOG' in p:
            SEEN.append((STEP[0], Path(p).name))
sys.addaudithook(watch)
import common41 as c, parent41, prelabel41, seed41
which = sys.argv[1]
x = json.loads((here / 'run25/MADE.json').read_bytes())[which]
t = time.time()
rel = c.release(x['release'], x['sha256'])
print('release accepted, mode', rel.mode, 'free', rel.free, '| files', rel.doc['rehearsal']['files'], 'module', rel.doc['rehearsal']['module'], '| labels', rel.doc['labels']['kind'])
r = parent41.prepare(rel, x['release'])
for s in c.SEEDS:
    STEP[0] = 'pass_%d' % s
    try:
        prelabel41.run(rel, s)
    except BaseException as e:
        print('PASS', s, 'refused', c.fault(e)); raise SystemExit(1)
STEP[0] = 'seed_20261006'
seed41.acceptance = lambda r, seed, folders: (print('acceptance asked for', [str(f)[-40:] for f in folders]), 0)[1]
s = seed41.Seed(rel, 20261006)
print('seed step', s.run(), '| %.0f s' % (time.time() - t))
print('OPENED', SEEN)
