# Check: under the per-role cycle-induced construction, the probability that an object present in both
# adjacent windows keeps its donor equals |W1 & W2| / |W1 | W2| (Jaccard), exactly; and where kappa = 1/2.
import itertools, random
from fractions import Fraction
def induced(sig, S):
    out = {}
    for o in S:
        x = sig[o]
        while x not in S:
            x = sig[x]
        out[o] = x
    return out
# exact enumeration over all permutations of the union for small cases (n objects per window, e replaced)
for n, e in [(3, 1), (4, 1), (4, 2), (5, 2)]:
    W1 = set(range(n)); W2 = set(range(e, n + e)); U = sorted(W1 | W2)
    same = tot = 0
    for p in itertools.permutations(U):
        sig = dict(zip(U, p)); a, b = induced(sig, W1), induced(sig, W2)
        for o in W1 & W2:
            tot += 1; same += a[o] == b[o]
    print(f'n={n} e={e}: exact P(same donor) = {Fraction(same, tot)}; (n-e)/(n+e) = {Fraction(n - e, n + e)}')
# kappa = 1/2 crossing with the family-1 baseline R1 = (n-e)/n^2, solving on a fine grid of real e
for n in (10, 14, 20, 30, 100, 1000):
    lo, hi = 0.0, n / 2
    for _ in range(80):
        e = (lo + hi) / 2; R2 = (n - e) / (n + e); R1 = (n - e) / n ** 2
        if (R2 - R1) / (1 - R1) > 0.5: lo = e
        else: hi = e
    print(f'n={n}: kappa=1/2 at e/n = {lo / n:.4f}')
print('limit n->inf: (1-r)/(1+r) = 1/2 at r = 1/3')
