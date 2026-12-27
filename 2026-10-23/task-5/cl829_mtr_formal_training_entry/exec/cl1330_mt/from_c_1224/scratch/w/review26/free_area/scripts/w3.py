"""W3 of the two calculations 5e-9 mm apart in one window: what the receipt says. Runs h1 with check_train disturbed."""
import sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/code')]
from fit29 import independent
import numpy as np
right = independent.check_train
def moved(keys, z, v, origin, target, observed, eps):
    est = right(keys, z, v, origin, target, observed, eps)
    print('W3 largest distance as it is', float(np.abs(est - observed).max()))
    o = np.array(observed); o[4] = est[4] + 5e-9
    return right(keys, z, v, origin, target, o, eps)
independent.check_train = moved
sys.argv = ['h1.py', 'base', '20261007', sys.argv[1]]
exec(compile((A / 'scripts/h1.py').read_text('utf-8'), str(A / 'scripts/h1.py'), 'exec'), dict(__name__='__main__', __file__=str(A / 'scripts/h1.py')))
