"""Independent chunked binding of the registered 29L scene-index array."""
import hashlib
import numpy as np

N = 5858
SEED = 20261115
PARTS = (2000, 18000)


def register():
    rng = np.random.Generator(np.random.PCG64(SEED))
    digest = hashlib.sha256()
    for rows in PARTS:
        for first in range(0, rows, 250):
            block = rng.integers(0, N, size=(min(250, rows - first), N))
            digest.update(np.ascontiguousarray(block, dtype='<i8').tobytes())
    return digest.hexdigest()


if __name__ == '__main__':
    print('dimensions:', sum(PARTS), N)
    print('generator:', 'PCG64', SEED, PARTS)
    print('numpy:', np.__version__)
    print('registered digest:', register())
