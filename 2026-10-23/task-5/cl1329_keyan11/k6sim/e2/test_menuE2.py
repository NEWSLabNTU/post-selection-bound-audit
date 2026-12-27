"""Research 11, CL1329. Synthetic only. The refit distance of the revised tree E (D3 withdrawn):
k6r3.refit19._menu_cost must be the blocked NumPy form of tree A again, must not load
cl240_core, and must agree with the plain NumPy formula.
Usage: python3 -I -B test_menuE2.py <tree root>
"""
import hashlib, sys
from pathlib import Path
import numpy as np

tree = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(tree))
from k6r3 import refit19

src = Path(refit19.__file__).read_bytes()
print(sys.version.split()[0], np.__version__, refit19.__file__)
print('refit19.py', hashlib.sha256(src).hexdigest(), 'mentions sys.modules:', b'sys.modules' in src,
      'mentions cl240_core:', b'cl240_core' in src)


def cost(delta):
    return 1000 * np.linalg.norm(delta, axis=-1).sum(-1) / 30


rng = np.random.default_rng(1329)
bad = cells = same_bytes = 0
worst = 0.0
for n in (1, 7, 31, 128, 129, 620, 1953, 2884):
    take = rng.normal(scale=40., size=(n, 30, 2))
    target = rng.normal(scale=40., size=(8, 30, 2))
    target[3] = take[0]
    a, b = refit19._menu_cost(take, target, cost), cost(take[None] - target[:, None])
    ok = a.shape == b.shape == (8, n) and a.dtype == b.dtype == np.float64
    worst = max(worst, float(np.abs(a - b).max()))
    same_bytes += a.tobytes() == b.tobytes()
    cells += a.size
    bad += not (ok and np.array_equal(a.argmin(1), b.argmin(1)) and np.allclose(a, b, rtol=0, atol=1e-9))
    # another layout takes the original line and must agree to the byte
    a, b = refit19._menu_cost(take[::-1], target, cost), cost(take[::-1][None] - target[:, None])
    bad += not (a.tobytes() == b.tobytes())
loaded = sorted(k for k in sys.modules if 'cl240' in k)
print('cells', cells, 'sizes with equal bytes', same_bytes, 'of 8', 'largest absolute difference mm', worst)
print('cl240 modules loaded by this process:', loaded)
good = bad == 0 and not loaded and b'sys.modules' not in src
print('RESULT', 'PASS' if good else 'FAIL')
sys.exit(0 if good else 1)
