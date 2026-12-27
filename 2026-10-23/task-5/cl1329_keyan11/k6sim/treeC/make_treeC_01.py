"""Research 11, CL1329. Derive the two changed files of timing tree C from tree B.
Tree C = tree B (CL1327 overlay + CL1328 NumPy distance file) with
  C1  cl240_core.ade_mm: the stacked-menu branch calls the one-thread vector routine of
      cl1328_keyan10/dense/menu28.c (compiled on the timing host, placed beside the file);
  C2  main_candidate_CL1318.reconcile: per-action six-path check computed from one array
      difference per action (the form measured in cl1328_keyan10/dense/verify_world.py),
      only when both arrays are float64 with the registered shapes; otherwise the original line.
Timing candidate only. Not reviewed, not for a02 or T1.
Usage: python -B make_treeC_01.py <T5 root> <output folder (new)>
"""
import hashlib, sys
from pathlib import Path

T5, OUT = Path(sys.argv[1]), Path(sys.argv[2])
MAIN = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


core = (T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1328_dense/cl240_core.py').read_bytes()
assert sha(core) == 'a25b29d79bafd739f14fecf23974c504f384eea3694ab2894ba1aea423583645'
c = core.decode('utf-8')
c = once(c, "import math\n\nimport numpy as np\n",
         "import ctypes\nimport math\nfrom pathlib import Path\n\nimport numpy as np\n\n"
         "# CL1329 timing tree C: one-thread vector routine, compiled on the host from menu28.c.\n"
         "_ADE28 = ctypes.CDLL(str(Path(__file__).resolve().with_name('menu28.so'))).ade\n"
         "_ADE28.argtypes = [ctypes.c_void_p] * 3 + [ctypes.c_int] * 3\n"
         "_ADE28.restype = None\n")
lo = c.index("        m, n = len(y), Y.shape[1]\n        width = min(n, 1024 // m)\n")
hi = c.index("        return out\n    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES\n")
c = (c[:lo] + "        m, n = len(y), Y.shape[1]\n        out = np.empty((m, n), dtype=np.float64)\n"
     "        _ADE28(Y.ctypes.data, y.ctypes.data, out.ctypes.data, n, m, 1)\n" + c[hi:])
compile(c, 'cl240_core.py', 'exec')

main = (T5 / 'cl1324_keyan10/dense/numeric_a02_r2' / MAIN).read_bytes()
assert sha(main) == 'ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c'
m = main.decode('utf-8')
old = "        j=[math.fsum(math.hypot(a-b,c-d) for (a,c),(b,d) in zip(mode,y))*1000/30 for mode in xy]\n"
new = ("        if (type(xy) is np.ndarray and type(y) is np.ndarray and xy.dtype==y.dtype==np.float64\n"
       "                and xy.shape==(6,30,2) and y.shape==(30,2)):\n"
       "            # CL1329 timing tree C. Same scalar hypot and fsum per frame, one array difference per action.\n"
       "            j=[math.fsum(map(math.hypot,dx.tolist(),dy.tolist()))*1000/30 for dx,dy in (xy-y).transpose(0,2,1)]\n"
       "        else:\n"
       "    " + old)
m = once(m, old, new)
compile(m, 'main_candidate_CL1318.py', 'exec')

OUT.mkdir()
for name, text in (('cl240_core.py', c), ('main_candidate_CL1318.py', m)):
    with (OUT / name).open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(name, sha((OUT / name).read_bytes()), len(text.splitlines()), 'lines')
