"""CL663 reviewer script: N>K shares and L distribution on nuPlan dev for K in (14, 31, 63).
Input: the registered 7a per-window table (label-free; N as defined in cl78_window_counts_v2.py).
L = max(N - K, 0). No model, no labels. Usage: python3 this.py <window_details csv>"""
import csv, sys, hashlib, collections
p = sys.argv[1]
print('INPUT_SHA256 ' + hashlib.sha256(open(p, 'rb').read()).hexdigest())
rows = list(csv.DictReader(open(p, encoding='utf-8')))
n = len(rows)
days = sorted({r['vehicle_day'] for r in rows})
print('WINDOWS %d VEHICLE_DAYS %d' % (n, len(days)))
def q(v, pp):
    v = sorted(v)
    k = (len(v) - 1) * pp; f = int(k); c = min(f + 1, len(v) - 1)
    return v[f] + (v[c] - v[f]) * (k - f)
for K in (14, 31, 63):
    L = [max(int(r['N']) - K, 0) for r in rows]
    pos = [l for l in L if l > 0]
    byday = collections.Counter(r['vehicle_day'] for r, l in zip(rows, L) if l > 0)
    zero_days = sum(1 for d in days if byday[d] == 0)
    few_days = sum(1 for d in days if 0 < byday[d] < 5)
    print('K=%d N_gt_K=%d share=%.4f N_eq_K=%d N_lt_K=%d sumL=%d Lpos_p25=%.1f Lpos_p50=%.1f Lpos_p75=%.1f Lpos_p90=%.1f Lmax=%d days_zero=%d days_1to4=%d min_day_windows=%d'
          % (K, len(pos), len(pos) / n, sum(1 for r in rows if int(r['N']) == K), sum(1 for r in rows if int(r['N']) < K),
             sum(L), q(pos, .25), q(pos, .5), q(pos, .75), q(pos, .9), max(L), zero_days, few_days, min(byday[d] for d in days)))
