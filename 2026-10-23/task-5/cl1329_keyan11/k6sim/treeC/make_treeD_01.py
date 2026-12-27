"""Research 11, CL1329. Derive the two changed files of timing tree D from tree C.
Tree D = tree C with
  D1  womdr/draws.py Draws.counts: the multiplicity block of a row chunk is reused when the
      same index rows come back (the stored rows are compared element by element first);
  D2  cl240_core.ade_mm: the one-thread vector routine also serves a stack of any number of
      truths (not only 5, 8, 64) and the single-truth call of gains().
Timing candidate only. Not reviewed, not for a02 or T1.
Usage: python -B make_treeD_01.py <T5 root> <tree C files folder> <output folder (new)>
"""
import hashlib, sys
from pathlib import Path

T5, SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
DRAWS = ('cl1324_keyan10/dense/numeric_a02_r2/cl436_womd_reader_implementation/s12/records/'
         'cl885_candidate_and_A/candidate/dev35/womdr/draws.py')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


core = (SRC / 'cl240_core.py').read_bytes()
assert sha(core) == '8a968af6224ffb7c0158c508efcbc83421f0444ffccb1ac9d60111e4c42962ab'
c = core.decode('utf-8')
c = once(c, "            len(y) in (5, 8, 64) and Y.shape[1] > 0 and SCORE_FRAMES == 30):\n",
         "            len(y) > 0 and Y.shape[1] > 0 and SCORE_FRAMES == 30):\n")
c = once(c, "        return out\n    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES\n",
         "        return out\n"
         "    if (type(Y) is np.ndarray and type(y) is np.ndarray and\n"
         "            Y.dtype == y.dtype == np.float64 and\n"
         "            Y.flags.c_contiguous and y.flags.c_contiguous and\n"
         "            Y.ndim == 3 and Y.shape[1:] == (30, 2) and y.shape == (1, 30, 2) and\n"
         "            len(Y) > 0 and SCORE_FRAMES == 30):\n"
         "        # CL1329 timing tree D: the single-truth call of gains().\n"
         "        out = np.empty(len(Y), dtype=np.float64)\n"
         "        _ADE28(Y.ctypes.data, y.ctypes.data, out.ctypes.data, len(Y), 1, 1)\n"
         "        return out\n"
         "    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES\n")
compile(c, 'cl240_core.py', 'exec')

draws = (T5 / DRAWS).read_bytes()
assert sha(draws) == '526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85'
d = draws.decode('utf-8')
d = once(d, "CHUNK = 500\n",
         "CHUNK = 500\n_COUNTS = {}    # CL1329 timing tree D: (n, r0, r1) -> (copy of the index rows, their multiplicities)\n")
d = once(d,
         "        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]\n"
         "        return np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)\n",
         "        hit = _COUNTS.get((n, r0, r1))\n"
         "        if hit is not None and hit[0].shape == rows.shape and hit[0].dtype == rows.dtype and np.array_equal(hit[0], rows):\n"
         "            return hit[1]\n"
         "        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]\n"
         "        C = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)\n"
         "        C.setflags(write=False)\n"
         "        _COUNTS[n, r0, r1] = (np.array(rows, copy=True), C)\n"
         "        return C\n")
compile(d, 'draws.py', 'exec')

# D3  k6r3/refit19.py _menu_cost: the 8-truth menu distance goes through cl240_core.ade_mm
#     (the same vector routine) instead of the blocked NumPy form; guard unchanged.
refit = (T5 / 'cl1327_keyan10/dense/k6r3/refit19.py').read_bytes()
assert sha(refit) == '0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e'
r = refit.decode('utf-8')
r = once(r, "from functools import lru_cache\n", "from functools import lru_cache\nimport sys\n")
r = once(r, "        return cost(take[None]-target[:,None])\n    width = min(128, len(take))\n",
         "        return cost(take[None]-target[:,None])\n"
         "    if True:\n"
         "        # CL1329 timing tree D: same guard as above, one-thread vector routine of cl240_core.\n"
         "        out = sys.modules['cl240_core'].ade_mm(take[None], target[:, None])\n"
         "        if out.shape != (8, len(take)) or out.dtype != np.float64:\n"
         "            raise ValueError('menu cost shape')\n"
         "        return out\n"
         "    width = min(128, len(take))\n")
compile(r, 'refit19.py', 'exec')

OUT.mkdir()
for name, text in (('cl240_core.py', c), ('draws.py', d), ('refit19.py', r)):
    with (OUT / name).open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(name, sha((OUT / name).read_bytes()), len(text.splitlines()), 'lines')
