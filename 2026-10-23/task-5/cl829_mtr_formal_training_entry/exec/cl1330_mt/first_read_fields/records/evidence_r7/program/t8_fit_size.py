"""What of the fitted seed stays reachable from out.held after the return, by size, per window (made-up windows)."""
from common7 import *
import pickle
patch('ends_call'); z, box, _ = run('t8'); reset()
def size(x, seen):
    if id(x) in seen: return 0
    seen.add(id(x))
    if isinstance(x, np.ndarray): return x.nbytes + (size(x.base, seen) if x.base is not None else 0)
    if isinstance(x, dict): return sum(size(v, seen) for v in x.values())
    if isinstance(x, (list, tuple)): return sum(size(v, seen) for v in x) + 8 * len(x)
    if isinstance(x, NS) or hasattr(x, '__dict__') and type(x).__module__ not in ('builtins', 'types') and not isinstance(x, type) and type(x).__name__ != 'module': return sum(size(v, seen) for v in vars(x).values())
    return sys.getsizeof(x)
h = z.held
for k, v in vars(h).items():
    if k != 'core': print('  held.%s: %.1f kB a window' % (k, size(v, set()) / d.n / 1e3))
for k, v in sorted(vars(h.z).items()): print('    z.%s: %.2f kB a window' % (k, size(v, set()) / d.n / 1e3))
