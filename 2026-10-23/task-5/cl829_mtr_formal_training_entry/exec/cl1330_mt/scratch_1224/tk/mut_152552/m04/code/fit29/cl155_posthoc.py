import math
import numpy as np
REPS = 200
SEED_HEAD = (20261113, 155)
def sample_curve(colmax, colmin, widx, n, reps=REPS):
    """Mean over `reps` draws of H^(n) = max(0, max D) and W^(n) = max(0, max(J(a)-J(S0))) on 14*n swaps."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([SEED_HEAD[0], SEED_HEAD[1], int(widx), int(n)])))
    hs, ws = [], []
    for _ in range(reps):
        pick = rng.choice(len(colmax), size=n, replace=False)
        hs.append(max(0.0, float(np.max(colmax[pick]))))
        ws.append(max(0.0, float(np.max(-colmin[pick]))))
    return math.fsum(hs) / reps, math.fsum(ws) / reps
