"""PC only, research 11, 2026-12-22. Reference run: the unchanged single-stream Series.next path over all 107 groups,
on invented data, with the code root given (the old staged S5 package, or the new port package for a same-path check).
Writes one JSON with a digest per group and digests of the reduction. Exclusive output; never overwrites.
usage: python -I -B ref_serial5.py <code root> <output json (new)>"""
import json, os, sys, time
from pathlib import Path
for k in ('MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[k] = '1'
os.environ['CUDA_VISIBLE_DEVICES'] = ''
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
code, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
f = out.open('x', encoding='utf-8')
import fixture5b as F, digests5 as D
start = time.monotonic()
X = F.load(code)
import numpy, torch
s = F.new_series()
times = []
for i, g in enumerate(s.plan, 1):
    t0 = time.monotonic()
    fx = F.Fixture(g)
    actual, row = s.next(fx, fx.cfg)
    assert actual == g
    times.append(round(time.monotonic() - t0, 3))
    if i in (1, 2, 12, 36, 76, 100, 107):
        print(i, round(time.monotonic() - start, 1), flush=True)
summary = s.summary()
rec = dict(kind='reference single-stream Series.next', code=str(code), python=sys.version.split()[0],
           numpy=numpy.__version__, torch=torch.__version__, seconds=round(time.monotonic() - start, 1),
           group_seconds=times, plan=[repr(g) for g in s.plan],
           per_group=D.group_digests(s.results), reduction=D.summary_digests(s.results, summary))
f.write(json.dumps(rec, sort_keys=True, indent=1) + '\n')
f.close()
print('DONE', rec['seconds'], rec['reduction']['summary'], flush=True)
