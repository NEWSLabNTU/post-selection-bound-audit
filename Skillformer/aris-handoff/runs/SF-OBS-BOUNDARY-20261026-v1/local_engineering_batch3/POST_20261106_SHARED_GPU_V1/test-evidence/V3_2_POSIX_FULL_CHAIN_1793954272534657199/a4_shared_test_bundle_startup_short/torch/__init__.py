"""CPU-only torch double for the shared GPU boundary regression."""
import json
import os
import sys
from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace

import numpy as np


def trace(event, **details):
    with Path(os.environ["SF_TEST_GPU_TRACE"]).open("a", encoding="utf-8") as stream:
        stream.write(json.dumps({"event": event, "pid": os.getpid(), **details}) + "\n")


class Cuda:
    initialized = False
    fraction = None
    allocated = False

    def init(self):
        assert not self.allocated
        self.initialized = True
        trace("cuda_init")

    def set_per_process_memory_fraction(self, fraction, device):
        assert self.initialized and not self.allocated and device == 0
        self.fraction = fraction
        trace("set_cap", fraction=fraction, device=device)

    def manual_seed_all(self, seed):
        assert seed == 1

    def max_memory_allocated(self, device):
        assert self.allocated and device == 0
        return 1048576

    def max_memory_reserved(self, device):
        assert self.allocated and device == 0
        return 2097152


cuda = Cuda()
backends = SimpleNamespace(cuda=SimpleNamespace(matmul=SimpleNamespace(allow_tf32=False)))
float32 = np.float32


def allocation(device):
    if device.type != "cuda" or cuda.allocated:
        return
    assert cuda.initialized and cuda.fraction == 2048 / 32768
    trace("first_cuda_allocation", fraction=cuda.fraction)
    if os.environ["SF_TEST_GPU_SCENARIO"] == "oom":
        raise RuntimeError("synthetic CUDA out of memory")
    cuda.allocated = True


class Tensor:
    def __init__(self, data):
        self.data = np.asarray(data)

    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        return Tensor(self.data[index.data if isinstance(index, Tensor) else index])

    def __add__(self, other):
        return Tensor(self.data + unwrap(other))

    __radd__ = __add__

    def __sub__(self, other):
        return Tensor(self.data - unwrap(other))

    def __mul__(self, other):
        return Tensor(self.data * unwrap(other))

    __rmul__ = __mul__

    def __truediv__(self, other):
        return Tensor(self.data / unwrap(other))

    def to(self, device):
        allocation(device)
        return self

    def norm(self, dim):
        return Tensor(np.linalg.norm(self.data, axis=dim))

    def mean(self, dim=None):
        return Tensor(self.data.mean(axis=dim))

    def std(self):
        return Tensor(self.data.std(ddof=1))

    def sum(self):
        return Tensor(self.data.sum())

    def square(self):
        return Tensor(np.square(self.data))

    def exp(self):
        return Tensor(np.exp(self.data))

    def item(self):
        return self.data.item()

    def split(self, count):
        return (Tensor(self.data[start:start + count]) for start in range(0, len(self), count))

    def backward(self):
        pass

    def detach(self):
        return self

    def cpu(self):
        return self

    def clone(self):
        return Tensor(self.data.copy())


def unwrap(value):
    return value.data if isinstance(value, Tensor) else value


def as_tensor(data, dtype=None, device=None):
    assert device in (None, "cpu")
    trace("cpu_data_tensor")
    return Tensor(np.asarray(data, dtype=dtype))


def diff(value, dim):
    return Tensor(np.diff(value.data, axis=dim))


def randperm(count):
    return Tensor(np.arange(count))


def isfinite(value):
    return np.isfinite(value.data).all()


def device(name):
    assert name == "cuda:0"
    return SimpleNamespace(type="cuda")


def set_num_threads(count):
    assert count == 1
    trace("worker_imported_fake_torch", caller=sys._getframe(1).f_globals["__name__"])


def set_float32_matmul_precision(mode):
    assert mode == "highest"


def manual_seed(seed):
    assert seed == 1


def no_grad():
    return nullcontext()


def save(state, stream):
    assert state and cuda.allocated
    stream.write(b"SYNTHETIC SHARED GPU CHECKPOINT\n")


class Adam:
    def __init__(self, parameters, lr):
        assert not list(parameters) and lr == 1e-3

    def zero_grad(self, set_to_none):
        assert set_to_none

    def step(self):
        pass


optim = SimpleNamespace(Adam=Adam)
