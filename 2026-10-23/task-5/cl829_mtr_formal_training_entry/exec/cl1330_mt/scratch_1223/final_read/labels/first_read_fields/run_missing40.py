"""The registered addendum file is taken away, or one of its bytes changed, in a scratch copy of the package. The seed
must stop before the first label; the joint step must keep the tables, and acceptance must name the wording.
Usage: run_missing40.py <new scratch folder> <folder with the seed folders> <absent|changed> <folder of the original programs' own route>"""
import json
import shutil
import sys
from pathlib import Path

scratch, runs, how = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
here = Path(__file__).resolve().parent
scratch.mkdir(parents=True)
for p in ('projection39.py', 'profile39.py', 'endpoint40.py', 'KEYS33.txt'):
    shutil.copy(here / p, scratch)
ADDENDUM = 'ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
shutil.copytree(here / 'projection_sign', scratch / 'projection_sign',
                ignore=shutil.ignore_patterns('__pycache__', *([ADDENDUM] if how == 'absent' else [])))
if how == 'changed':
    f = scratch / 'projection_sign/governing/projection_sign' / ADDENDUM
    f.write_bytes(f.read_bytes().replace(b'reached 0.80 /', b'reached 0.81 /', 1))
sys.path.insert(0, str(scratch))
import projection39
import made35 as d
import check_extra40
import staged_r10 as staged
import mtr_sink40 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual

J = lambda p: json.loads(Path(p).read_bytes())
N = sink.NAMES
if how == 'changed':
    good = {}
    # The right addendum is put back for this part, then the changed one again.
    original = (here / 'projection_sign/governing/projection_sign' / ADDENDUM).read_bytes()
    altered = f.read_bytes()
    f.write_bytes(original)
    projection39.ready()
    for q in sorted(p for p in (scratch / 'projection_sign').rglob('*') if p.is_file() and '__pycache__' not in p.parts):
        b = q.read_bytes()
        q.write_bytes(b + b' ')
        try:
            projection39.ready()
            good[q.name] = 'accepted'
        except Exception as e:
            good[q.name] = 'refused'
        q.write_bytes(b)
    f.write_bytes(altered)
    d.check('one more byte in any of the %d files: ready() refuses' % len(good), (len(good), set(good.values())), (16, {'refused'}))
d.check('the scratch package is the one in use', (staged.projection39 is projection39, projection39.PKG.parent == scratch.resolve()), (True, True))
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, cert, order, binding = d.seed_inputs(d.SEEDS[0], 6, True, reads)
box = d.Folder(scratch / 'seed')
try:
    staged.seed_stage(d.SEEDS[0], d.ids, range(d.n), view, d.draws, cert, order, box, binding)
    got = 'ran'
except Exception as e:
    got = type(e).__name__
d.check('a seed: refused before the first record, nothing opened', (got, reads, box.log),
        ('FileNotFoundError' if how == 'absent' else 'Stop', dict.fromkeys(reads, 0), []))
parts = {}
for x in ('s06', 's07', 's08'):
    z = staged.restore(J(runs / x / 'receipts.json')['handed'], lambda arm: (runs / x / arm).read_bytes(), d.index)
    parts[z.seed] = z
r = staged.combined(parts, d.ids, d.draws, d.index)
staged.beside(r, parts, d.ids)
p = staged.paired(r, parts, d.draws)
ticks = iter(range(1000, 2000))
origin = base.Origin(scratch / 'aggregate')
rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks), offered=d.SEEDS, paired=p)[0]
ref = Path(sys.argv[4]) / 'aggregate'
d.check('the joint step: tables and C status same bytes', (rc, [(origin.root / N[k]).read_bytes() == (ref / N[k]).read_bytes()
        for k in ('primary', 'supplement', 'certificate')]), (0, [True] * 3))
code, absent, held = check_extra40.verdict(origin.root, [(J(runs / x / 'receipts.json')['handed'], [runs / x]) for x in ('s06', 's07', 's08')])
d.check('acceptance: refused, the wording named by itself', (code, len(absent), absent[0].startswith('registered wording')), (1, 1, True))
print('       named:', absent)
sys.exit(d.done())
