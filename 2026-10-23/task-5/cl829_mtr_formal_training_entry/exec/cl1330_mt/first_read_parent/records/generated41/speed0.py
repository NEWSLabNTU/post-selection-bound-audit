"""Raw speeds of this PC: sha256, crc32, the broadcast add into a fresh and a used buffer."""
import hashlib, io, sys, time, zlib
import numpy as np
print(sys.version, np.__version__, zlib.ZLIB_RUNTIME_VERSION, hashlib.sha256().__class__)
b = bytes(120_000_000)
def t(f, k=3):
    z = []
    for _ in range(k):
        a = time.perf_counter(); f(); z.append(time.perf_counter() - a)
    return min(z)
print('sha256 GB/s', .12 / t(lambda: hashlib.sha256(b).digest()))
print('crc32 GB/s', .12 / t(lambda: zlib.crc32(b)))
base = np.random.default_rng(1).random((1, 64, 60), np.float32); move = np.random.default_rng(2).random((7441, 1, 60), np.float32)
out = np.zeros((7441, 64, 60), np.float32)
print('add used GB/s', out.nbytes / 1e9 / t(lambda: np.add(base, move, out=out)))
def fresh():
    z = io.BytesIO(bytes(out.nbytes)); v = np.frombuffer(z.getbuffer(), np.float32).reshape(out.shape); np.add(base, move, out=v); del v; return z.getvalue()
print('add fresh GB/s', out.nbytes / 1e9 / t(fresh))
print('zero alloc GB/s', out.nbytes / 1e9 / t(lambda: bytes(out.nbytes)))
