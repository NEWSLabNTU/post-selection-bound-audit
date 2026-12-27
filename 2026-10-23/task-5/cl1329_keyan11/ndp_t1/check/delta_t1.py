"""Reader-manifest deltas for the NDPNet T1 swap (research 11, PC, 2026-12-22).  Named files only:
  ORIGINAL  cl436.../k31_cl1027/cl1330_ndp/code.json            (the T1 tree as first built)
  STAGED    cl1330_keyan10/ndp/s5_staged/code/code.json          (old S5 package b6dfe63e, reader 710656ec)
  P01       cl1329_keyan11/ndp_s5_port/nl04/code/code.json       (S5 p01 package 4ec1182a, reader a7f7d951)
Prints entry counts, the digests, and per pair the changed / added / removed names.  Plus FILES.json membership counts."""
import hashlib, json
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]
P = dict(ORIGINAL=T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/code.json',
         STAGED=T5 / 'cl1330_keyan10/ndp/s5_staged/code/code.json',
         P01=T5 / 'cl1329_keyan11/ndp_s5_port/nl04/code/code.json')
M = {}
for k, p in P.items():
    raw = p.read_bytes()
    M[k] = json.loads(raw)
    print(k, len(M[k]), hashlib.sha256(raw).hexdigest())
for a, b in (('ORIGINAL', 'STAGED'), ('STAGED', 'P01'), ('ORIGINAL', 'P01')):
    x, y = M[a], M[b]
    print('==', a, '->', b)
    print('  changed', sorted(k for k in x if k in y and x[k] != y[k]))
    print('  added  ', sorted(set(y) - set(x)))
    print('  removed', sorted(set(x) - set(y)))
    print('  identical', sum(1 for k in x if k in y and x[k] == y[k]))
for name in ('cl1330_keyan10/ndp/s5_staged/code/FILES.json', 'cl1329_keyan11/ndp_s5_port/nl04/code/FILES.json'):
    raw = (T5 / name).read_bytes()
    print(name, len(json.loads(raw)), hashlib.sha256(raw).hexdigest())
