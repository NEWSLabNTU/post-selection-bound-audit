"""Research 11, CL1329. Derive the one changed file of timing tree E from the a02 numeric tree.
Tree E = tree D with
  E1  reader_r2.score_prepared: the Top-1 ADE of every action row and the six-mode ADE table are
      computed on one stacked array (the form CL1328 verify_world.py compared byte for byte),
      guarded by dtype and shape; any other input takes the original per-row lines.
Timing candidate only. Not reviewed, not for a02 or T1.
Usage: python -B make_treeE_01.py <T5 root> <output folder (new)>
"""
import hashlib, sys
from pathlib import Path

T5, OUT = Path(sys.argv[1]), Path(sys.argv[2])
SRC = ('cl1324_keyan10/dense/numeric_a02_r2/cl436_womd_reader_implementation/k31_cl1027/'
       'cl1084_g/candidate/reader_r2.py')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


raw = (T5 / SRC).read_bytes()
assert sha(raw) == '1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd'
t = raw.decode('utf-8')
t = once(t,
         "    ade, order, paths, kind = [], [], [], []\n"
         "    for key, xy, scores, top in rows:\n"
         "        J = float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean())\n",
         "    ade, order, paths, kind = [], [], [], []\n"
         "    # CL1329 timing tree E: one stacked array for the row distances; same operations per element.\n"
         "    J28 = M28 = None\n"
         "    if (type(gt) is np.ndarray and gt.dtype == np.float64 and len(rows) > 0 and\n"
         "            all(type(x[1]) is np.ndarray and x[1].dtype == np.float64 and x[1].shape == (6, 30, 2)\n"
         "                and type(x[3]) is int and 0 <= x[3] < 6 for x in rows)):\n"
         "        XY28 = np.stack([x[1] for x in rows])\n"
         "        TOP28 = XY28[np.arange(len(rows)), [x[3] for x in rows]]\n"
         "        J28 = (1000 * np.linalg.norm(TOP28 - gt, axis=2).mean(axis=1)).tolist()\n"
         "        M28 = (1000 * np.linalg.norm(XY28 - gt, axis=3).mean(axis=2)).tolist()\n"
         "        del XY28, TOP28\n"
         "    for pos28, (key, xy, scores, top) in enumerate(rows):\n"
         "        J = J28[pos28] if J28 is not None else float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean())\n")
t = once(t,
         "                  mode_ade=[(1000*np.linalg.norm(x[1]-gt,axis=2).mean(axis=1)).tolist() for x in rows],\n",
         "                  mode_ade=M28 if M28 is not None else [(1000*np.linalg.norm(x[1]-gt,axis=2).mean(axis=1)).tolist() for x in rows],\n")
compile(t, 'reader_r2.py', 'exec')
OUT.mkdir()
with (OUT / 'reader_r2.py').open('x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('reader_r2.py', sha((OUT / 'reader_r2.py').read_bytes()), len(t.splitlines()), 'lines')
