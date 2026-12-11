"""CL667 reviewer script: N>K shares for K in (14, 31, 63) from a stored candidate_summary.json
(field candidate_N_distribution: {N: windows}). Label-free histogram; L = max(N - K, 0).
Usage: python3 this.py <candidate_summary.json>"""
import json, sys, hashlib
p = sys.argv[1]
raw = open(p, 'rb').read()
print('INPUT_SHA256 ' + hashlib.sha256(raw).hexdigest())
d = json.loads(raw)
h = {int(k): int(v) for k, v in d['candidate_N_distribution'].items()}
n = sum(h.values())
print('WINDOWS %d valid_windows_field %s' % (n, d.get('valid_windows')))
def q(pairs, pp):
    tot = sum(c for _, c in pairs); acc = 0
    for v, c in sorted(pairs):
        acc += c
        if acc >= pp * tot: return v
for K in (14, 31, 63):
    pos = [(N - K, c) for N, c in h.items() if N > K]
    cnt = sum(c for _, c in pos)
    print('K=%d N_gt_K=%d share=%.4f N_eq_K=%d N_lt_K=%d sumL=%d Lpos_median_lower=%s Lmax=%d'
          % (K, cnt, cnt / n, h.get(K, 0), sum(c for N, c in h.items() if N < K), sum(l * c for l, c in pos), q(pos, .5), max(l for l, _ in pos)))
