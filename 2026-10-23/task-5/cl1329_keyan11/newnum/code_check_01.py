"""Research 11, CL1329. Synthetic-free admission check: call the entry's own digest gate
main.code() of a DenseTNT code tree (the function main.bind requires for scopes E9 and T1) and
print whether it admits the tree. No study file, no configuration, no grant, no reading.
Usage: python3 -I -B code_check_01.py <tree>
"""
import os
for _k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_k] = "1"
os.environ["CUDA_VISIBLE_DEVICES"] = ""
import hashlib, json, sys, traceback
from pathlib import Path

tree = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(tree), str(tree / 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main')]
try:
    import main_candidate_CL1318 as main
    bound = main.code()
except Exception as e:
    frames = [(Path(f.filename).name, f.lineno, f.name) for f in traceback.extract_tb(e.__traceback__)]
    print('REFUSED ', tree.name, '|', type(e).__name__, str(e)[:160], '|', frames[-3:])
    sys.exit(0)
ident = hashlib.sha256(json.dumps(bound, sort_keys=True).encode()).hexdigest()
core = sys.modules.get('cl240_core')
print('ADMITTED', tree.name, '|', len(bound), 'entries | identity', ident, '| compiled routine loaded:',
      hasattr(core, '_ADE28'))
for k in sorted(bound):
    if any(x in k for x in ('cl240_core', 'draws.py', 'menu28', 'projection_bindings', 'main_candidate', 'reader_r2')):
        print('   ', k.split('/')[-1], bound[k])
