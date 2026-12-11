# Where kappa of the per-role cycle-induced construction falls to 1/2 as the share of
# objects replaced between adjacent windows grows (e exits + e entries, window size n).
import random, math
def induced(sig, S):
    out = {}
    for o in S:
        x = sig[o]
        while x not in S:
            x = sig[x]
        out[o] = x
    return out
rnd = random.Random(7)
def retention(n, e, trials=3000):
    same = tot = 0
    for _ in range(trials):
        W1 = set(range(n)); out = set(rnd.sample(sorted(W1), e)); W2 = (W1 - out) | set(range(n, n + e))
        U = sorted(W1 | W2); p = U[:]; rnd.shuffle(p); sig = dict(zip(U, p))
        c1, c2 = induced(sig, W1), induced(sig, W2)
        for o in W1 & W2:
            tot += 1; same += c1[o] == c2[o]
    return same / tot
for n in (10, 14, 20, 30):
    for e in range(1, n // 2 + 1):
        R1 = (n - e) / n ** 2
        k = (retention(n, e) - R1) / (1 - R1)
        if k <= 0.5:
            print(f'n={n}: first e with kappa<=1/2 is e={e} ({e/n:.0%} replaced), kappa={k:.3f}; e={e-1} ({(e-1)/n:.0%}) stays above')
            break
print('approximation (1-1/n)^(2e) = 1/2 -> e/n =', [round(math.log(2) / (2 * math.log(1 / (1 - 1 / n))) / n, 3) for n in (10, 14, 20, 30)], '; limit ln2/2 =', round(math.log(2) / 2, 3))
