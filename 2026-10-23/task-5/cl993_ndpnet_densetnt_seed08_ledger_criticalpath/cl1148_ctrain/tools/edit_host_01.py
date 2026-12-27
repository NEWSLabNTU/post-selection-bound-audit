"""host_effect.py: v0 and the first step come from the 133 rows for both hosts (in the real table speed and truth do not depend on the host); the failure case is a curved drift, which the stand-in does not cancel."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'host_effect.py'; s = p.read_text(encoding='utf-8')
for a, b in [
 ("def residual(p):\n    v0 = np.hypot(p[:, 0, 0], p[:, 0, 1]) / 0.1; return v0, p - np.arange(1, 31)[None, :, None] * p[:, :1]\n",
  "def residual(p, ref):\n    v0 = np.hypot(ref[:, 0, 0], ref[:, 0, 1]) / 0.1; return v0, p - np.arange(1, 31)[None, :, None] * ref[:, :1]\n"),
 ("medians(*residual(a)); mb, use, k, q = medians(*residual(b))", "medians(*residual(a, b)); mb, use, k, q = medians(*residual(b, b))"),
 ("r = Top-1(t) - t * Top-1(first step), in the heading\nframe", "r = Top-1(t) - t * (first Top-1 step on 133), in the heading\nframe"),
 ("np.arange(1, 31)[None, :, None] / 30, b)", "(np.arange(1, 31)[None, :, None] / 30) ** 2, b)"),
 ("a 1 cm sideways drift at 3 s added", "a sideways drift reaching 1 cm at 3 s (quadratic in time) added"),
]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('edited 5')
