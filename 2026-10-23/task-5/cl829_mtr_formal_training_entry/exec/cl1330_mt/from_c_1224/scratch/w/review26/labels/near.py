"""How far two correct float32 computations of the same turned coordinates can lie apart, by distance: separate rounding, fused multiply-add, sine and cosine off by one last bit. NEAR is 1e-4."""
import numpy as np
rng = np.random.default_rng(0)
f = np.float32
def sep(x, y, a, b): return f(f(x * a) + f(y * b))
def fma(x, y, a, b): return f(x.astype(float) * a.astype(float) + f(y * b).astype(float))
def fma2(x, y, a, b): return f(f(x * a).astype(float) + y.astype(float) * b.astype(float))
n = 4_000_000
for lo, hi in ((0, 100), (100, 200), (200, 300), (300, 400), (400, 512), (512, 700), (700, 1000)):
    d, t, h = rng.uniform(lo, hi, n), rng.uniform(0, 2 * np.pi, n), f(rng.uniform(-np.pi, np.pi, n))
    x, y, c, s = f(d * np.cos(t)), f(d * np.sin(t)), np.cos(h), np.sin(h)
    one = [sep(x, y, c, s), fma(x, y, c, s), fma2(x, y, c, s)]
    a = max(float(np.abs(p.astype(float) - q).max()) for p in one for q in one)
    c2, s2 = np.nextafter(c, f(2)), np.nextafter(s, f(-2))
    two = one + [sep(x, y, c2, s2), fma(x, y, c2, s2), sep(x, y, c2, np.nextafter(s, f(2)))]
    p = np.max(two, axis=0).astype(float) - np.min(two, axis=0)
    print('%4d-%4d m  same sine: %.1e   sine one bit off: %.1e   above 1e-4: %.1e of the points' % (lo, hi, a, p.max(), (p > 1e-4).mean()))
