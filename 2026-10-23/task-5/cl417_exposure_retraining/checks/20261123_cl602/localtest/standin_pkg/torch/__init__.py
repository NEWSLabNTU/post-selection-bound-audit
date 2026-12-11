"""CL602 local test: a stand-in for torch (no real torch in WSL).  Tensors wrap numpy arrays; the global and generator random states are
numpy RandomState objects, so a draw from any of them changes later numbers and shows in the step rows and the final checkpoint."""
import pickle

import numpy as _np

__version__ = '0.0-standin-cl602'
_GLOBAL = _np.random.RandomState(0)


class Tensor:
    def __init__(self, array):
        self._a = _np.asarray(array)
        self.device = 'cpu'

    @property
    def dtype(self):
        return 'torch.' + str(self._a.dtype)

    def detach(self):
        return self

    def cpu(self):
        return self

    def contiguous(self):
        return Tensor(_np.ascontiguousarray(self._a))

    def numpy(self):
        return self._a


def manual_seed(seed):
    _GLOBAL.seed(seed)


def get_rng_state():
    name, keys, pos, has_gauss, cached = _GLOBAL.get_state()
    return Tensor(_np.frombuffer(keys.tobytes() + _np.array([pos, has_gauss], dtype=_np.int64).tobytes() + _np.array([cached]).tobytes(), dtype=_np.uint8))


def randn(*shape):
    return Tensor(_GLOBAL.standard_normal(shape).astype(_np.float32))


def rand_like_mask(n, p):
    return _GLOBAL.random_sample(n) > p


class Generator:
    def __init__(self):
        self._r = _np.random.RandomState(0)

    def manual_seed(self, seed):
        self._r.seed(seed)
        return self

    def get_state(self):
        name, keys, pos, has_gauss, cached = self._r.get_state()
        return Tensor(_np.frombuffer(keys.tobytes() + _np.array([pos], dtype=_np.int64).tobytes(), dtype=_np.uint8))

    def randint(self, high):
        return int(self._r.randint(high))


def save(obj, handle):
    pickle.dump(obj, handle, protocol=4)
