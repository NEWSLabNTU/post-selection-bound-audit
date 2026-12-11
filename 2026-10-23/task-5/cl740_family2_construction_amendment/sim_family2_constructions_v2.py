# v2: (1) exact enumeration of the joint law of slot and candidate maps in one window
#     (two slots s1,s2, two candidates c1,c2) under a shared recording permutation vs
#     independent per-role permutations vs family 1 (independent uniform maps);
# (2) retention under churn, family-1 baseline R1 = (n-e)/n^2 (both donors must lie in the overlap).
import itertools, random, collections
def induced(sig, S):
    out = {}
    for o in S:
        x = sig[o]
        while x not in S:
            x = sig[x]
        out[o] = x
    return out
def rankmap(k1, k2, S):
    a = sorted(S, key=lambda o: k1[o]); b = sorted(S, key=lambda o: k2[o])
    return {a[r]: b[r] for r in range(len(S))}
U = ['s1', 's2', 'c1', 'c2']; SL = {'s1', 's2'}; CA = {'c1', 'c2'}
both = 0; tot = 0
for p in itertools.permutations(U):
    sig = dict(zip(U, p)); ms = induced(sig, SL); mc = induced(sig, CA)
    tot += 1; both += (ms['s1'] == 's2') and (mc['c1'] == 'c2')
print('shared sigma: P(both roles swap) = %d/%d' % (both, tot))
both = 0; tot = 0
for p in itertools.permutations(['s1', 's2']):
    for q in itertools.permutations(['c1', 'c2']):
        # independent per-role permutations on each role's own object set
        ms = dict(zip(['s1', 's2'], p)); mc = dict(zip(['c1', 'c2'], q))
        tot += 1; both += (ms['s1'] == 's2') and (mc['c1'] == 'c2')
print('independent per-role sigma (= family 1): P(both roles swap) = %d/%d' % (both, tot))
rnd = random.Random(1)
def ret(n, e, trials):
    rr = rc = tot = 0
    for _ in range(trials):
        W1 = set(range(n)); out = set(rnd.sample(sorted(W1), e)); W2 = (W1 - out) | set(range(n, n + e))
        Uall = sorted(W1 | W2); k1 = {o: rnd.random() for o in Uall}; k2 = {o: rnd.random() for o in Uall}
        p = Uall[:]; rnd.shuffle(p); sig = dict(zip(Uall, p))
        r1, r2 = rankmap(k1, k2, W1), rankmap(k1, k2, W2); c1, c2 = induced(sig, W1), induced(sig, W2)
        for o in W1 & W2:
            tot += 1; rr += r1[o] == r2[o]; rc += c1[o] == c2[o]
    return rr / tot, rc / tot
for n in (14, 30):
    for e in (0, 1, 2, 4):
        r, c = ret(n, e, 4000); R1 = (n - e) / n ** 2
        print(f'n={n} swaps={e}: R1={R1:.4f} | rank R2={r:.3f} kappa={(r-R1)/(1-R1):.3f} | cycle R2={c:.3f} kappa={(c-R1)/(1-R1):.3f}')
