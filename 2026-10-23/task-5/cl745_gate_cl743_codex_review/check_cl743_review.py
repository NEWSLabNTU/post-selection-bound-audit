# Reviewer's independent checks of REVIEW_CL743_CODEX.md items (a), (b), line-57 wording.
import math
from fractions import Fraction as F
def kappa(n, e):
    R2 = F(n - e, n + e); R1 = F(n - e, n * n); return (R2 - R1) / (1 - R1)
print('(a) root of x^2-3nx+n-1=0 vs C08 values; first integer e with kappa<=1/2 vs ceil(n*root)')
for n in (10, 14, 20, 30, 100, 1000):
    r = (3 * n - math.sqrt(9 * n * n - 4 * n + 4)) / 2
    first = next(e for e in range(0, n + 1) if kappa(n, e) <= F(1, 2))
    print(f'n={n}: root={r:.4f} '
          f'first_e_not_feasible={first} ceil(n*root)={math.ceil(n*r)} kappa(first-1)={float(kappa(n, first-1)):.4f} kappa(first)={float(kappa(n, first)):.4f}')
print('(b) family 1, |W1|=|W2|=n, m persistent incl. focal: P(both donors persistent | donors differ)')
for n in (14, 20):
    for m in range(1, n + 1, max(1, n // 7)):
        both = F(m * m - m, n * n - m) if n * n > m else None
        print(f'n={n} m={m} m/n={m/n:.2f}: {float(both):.3f}')
print('line 57 example: C1=0, Creal=1, C2=1/4 -> kappa =', (F(1,4) - 0) / (1 - 0),
      '; |C2-Creal|<|C1-Creal|:', abs(F(1,4)-1) < abs(0-1), '; |C2-Creal|<|C2-C1|:', abs(F(1,4)-1) < abs(F(1,4)-0))
