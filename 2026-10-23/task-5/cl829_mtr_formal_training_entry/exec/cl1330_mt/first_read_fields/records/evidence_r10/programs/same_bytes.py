"""A fault of F_acted: do the other records keep their bytes and names? And the flags against the fit's own (test_only.json)."""
from kit import *
T = R.parent / 'ff10_t1'
for k in ('s06_acted_call', 's06_acted_write'):
    f = T / k; names = sorted(p.name for p in f.iterdir() if p.is_file() and p.name[:2] in ('F', 'F_', 'C', 'C_'))
    print(k, names, [n for n in names if (T / 's06' / n).exists() and (f / n).read_bytes() != (T / 's06' / n).read_bytes()], J(f / 'receipts.json')['unfinished'], J(f / 'receipts.json')['handed']['unrecorded'], J(f / 'finished.json')['left'],
          (sorted(p.name for p in (f / 'later').iterdir()), K.verdict(f, f / 'later')[:4], K.verdict(f)[:3]))
for f in (T40 / 's06', T40 / 's07', T40 / 's08', R / 's06_never', R / 's07_always', T / 's06_menus'):
    a, v = J(f / 'test_only.json')['acted'], K.record((f / 'F_acted').read_bytes())[1]
    ids = [r['sid'] for r, _ in K.journal((f / 'F').read_bytes(), [], 'F')[1]]
    print(f.name, len(a), all(np.array_equal(np.array(a[k], float), v[k]) for k in a), set(v) - set(a), {k: int(x.sum()) for k, x in v.items()})
