"""Toy check: the word fault() gives when numpy finds no memory."""
import numpy as np
try:
    np.empty((1 << 45,), np.float64)
except BaseException as e:
    print(np.__version__, type(e).__name__, isinstance(e, MemoryError))
