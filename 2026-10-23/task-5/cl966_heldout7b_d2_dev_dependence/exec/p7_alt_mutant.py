"""CL966 segment A, own tooling (not a substitute acceptance row): shows that on this dev set (a) the supplement's P7
mutant 'recordings weighted by window count inside a day' is structurally identical to the correct aggregation, because
within every vehicle-day all recordings have the same number of evaluation windows, and (b) a mutant one level up,
'vehicle-days weighted by their window count (or recording count)', does differ from the day-equal point.
Inputs: the fetched A2 synthetic day table and the s07 per-day counts (label-free).
usage: python -I -B p7_alt_mutant.py DAY_TABLE.csv S07.out OUT.txt
"""
import csv
import math
import sys


def main(a):
    rec, win = {}, {}
    per_rec_counts = {}
    with open(a[2], encoding='utf-8') as f:
        for line in f:
            p = line.split()
            if p[:1] == ['day']:
                rec[p[1]], win[p[1]] = int(p[3]), int(p[5])
            if p[:1] == ['windows_per_recording']:
                per_rec_counts[int(p[1])] = int(p[3])
    L = []
    # (a) structural: windows per recording inside each day are all equal iff windows_d == recordings_d * w for one w
    uneq = [d for d in rec if win[d] % rec[d] != 0 or win[d] // rec[d] not in per_rec_counts]
    L.append('a  days whose recordings could differ in window count: %d of %d (windows per recording seen: %s)'
             % (len(uneq), len(rec), sorted(per_rec_counts.items())))
    with open(a[1], newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    worst = {}
    for r in rows:
        vd = r['vehicle_day']
        for th in ('theta1', 'theta2', 'theta3', 'theta4'):
            worst.setdefault((r['system'], th), []).append((vd, float(r[th])))
    for (sc, th), vals in sorted(worst.items()):
        eq = math.fsum(v for _, v in vals) / len(vals)
        ww = math.fsum(v * win[vd] for vd, v in vals) / sum(win[vd] for vd, _ in vals)
        rw = math.fsum(v * rec[vd] for vd, v in vals) / sum(rec[vd] for vd, _ in vals)
        L.append('b  %s %s day-equal %.12g | window-weighted days %.12g (diff %.3g) | recording-weighted days %.12g '
                 '(diff %.3g)' % (sc, th, eq, ww, abs(ww - eq), rw, abs(rw - eq)))
    with open(a[3], 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
