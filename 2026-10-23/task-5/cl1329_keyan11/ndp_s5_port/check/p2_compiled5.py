"""PC only, research 11, 2026-12-22. Property 2: the independent recompute (retained107/independent5.py) keeps its
original bytes, imports nothing but hashlib, math and numpy, and never reaches the compiled routine at run time.
Dynamic part: the compiled entry cl240_core._ADE28 is wrapped by a counter that looks at the Python call stack;
one whole bucket runs through the unchanged s5_buckets_pc.run_bucket on invented data.  PASS needs compiled calls > 0
(the reader really uses it) and compiled calls with independent5.py on the stack == 0.
--force (must-fail case): independent5.length is replaced by a version that first calls cl240_core.ade_mm on a small
array (the compiled routine), then returns the original value; the check must then report FAIL.
usage: p2_compiled5.py <code root> <bucket j> <old independent5.py> <out json (new)> [--force]"""
import ast, hashlib, json, os, sys, time
from pathlib import Path
for k in ('MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[k] = '1'
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
code, j, old_ind, out = Path(sys.argv[1]).resolve(), int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
force = '--force' in sys.argv[5:]
f = out.open('x', encoding='utf8')
ind_path = code / 'retained107/independent5.py'
raw = ind_path.read_bytes()
same_bytes = hashlib.sha256(raw).hexdigest() == hashlib.sha256(old_ind.read_bytes()).hexdigest()
mods = set()
for n in ast.walk(ast.parse(raw)):
    if isinstance(n, ast.Import):
        mods |= {a.name.split('.')[0] for a in n.names}
    elif isinstance(n, ast.ImportFrom):
        mods.add((n.module or '').split('.')[0] if n.level == 0 else '.' * n.level + (n.module or ''))
static_ok = same_bytes and mods <= {'hashlib', 'math', 'numpy'}

import fixture5b as F
X = F.load(code)
import s5_buckets_pc as B
from retained107 import independent5
core = sys.modules['cl240_core']
assert Path(core.__file__).resolve().is_relative_to(code) if hasattr(Path, 'is_relative_to') else str(Path(core.__file__).resolve()).startswith(str(code))
assert Path(independent5.__file__).resolve() == ind_path
count = dict(total=0, independent=0)
orig = core._ADE28


def counted(*a):
    count['total'] += 1
    fr = sys._getframe(1)
    while fr is not None:
        if Path(fr.f_code.co_filename).resolve() == ind_path:
            count['independent'] += 1
            break
        fr = fr.f_back
    return orig(*a)


core._ADE28 = counted
if force:
    import numpy as np
    plain = independent5.length
    dummy_Y, dummy_y = np.zeros((2, 30, 2)), np.ones((1, 30, 2))

    def length(a):
        core.ade_mm(dummy_Y, dummy_y)
        return plain(a)
    independent5.length = length
t0 = time.monotonic()
s = F.new_series()
packet = B.run_bucket(X.engine, s, j, lambda g: (lambda fx: (fx, fx.cfg))(F.Fixture(g)))
ok = static_ok and count['total'] > 0 and count['independent'] == 0
rec = dict(code=str(code), bucket=j, groups=len(packet[1]), force=force, independent5_sha256=hashlib.sha256(raw).hexdigest(),
           same_bytes_as_old=same_bytes, imports=sorted(mods), compiled_calls=count['total'],
           compiled_calls_from_independent=count['independent'], seconds=round(time.monotonic() - t0, 1),
           result='PASS' if ok else 'FAIL')
f.write(json.dumps(rec, sort_keys=True, indent=1) + '\n')
f.close()
print(json.dumps(rec, sort_keys=True))
sys.exit(0 if ok else 1)
