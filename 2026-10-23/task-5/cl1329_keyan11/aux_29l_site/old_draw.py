import hashlib
import numpy as np
MATRIX_SEED, PREFIX_ROWS, EXTRA_ROWS = 20261115, 2000, 18000
def sha_bytes(x):
    return hashlib.sha256(x).hexdigest()
def build_matrix(n, seed=MATRIX_SEED):
    """womdr/draws.py build_matrix: one generator, 2,000 rows then 18,000 rows."""
    rng = np.random.Generator(np.random.PCG64(seed))
    first = rng.integers(0, n, size=(PREFIX_ROWS, n))
    rest = rng.integers(0, n, size=(EXTRA_ROWS, n))
    return np.ascontiguousarray(np.concatenate((first, rest), axis=0).astype('<i8', copy=False))
def matrix_digest(M):
    return sha_bytes(np.ascontiguousarray(M, dtype='<i8').tobytes())
