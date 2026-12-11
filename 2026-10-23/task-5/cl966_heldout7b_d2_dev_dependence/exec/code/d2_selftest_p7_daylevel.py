"""CL966 supplement 02 section 2: P7 must-fail case moved up one level (vehicle-days weighted by their window count).
Reads only a SYNTHETIC rehearsal day table (refuses unless the run record of that day table shows a synthetic label
table), its day_points.json, and the label-free features file eval_windows.csv.

Checks, per system and theta column:
  positive: the day-equal mean of the day table equals the point value in day_points.json within 1e-9;
  must-fail: the wrong variant 'vehicle-days weighted by their evaluation-window count' differs from the day-equal
             point by more than 1e-9 for at least one column (the check of day-equal weighting can fail).
usage: python d2_selftest_p7_daylevel.py --run-dir A2_S1_DIR --eval-windows EVAL_WINDOWS.csv --out OUT.txt
"""
import argparse
import csv
import json
import math
import os
import sys

THETAS = ('theta1', 'theta2', 'theta3', 'theta4')
TOL = 1e-9
L = []


def chk(name, ok, observed, expected):
    L.append('%s %s | observed: %s | expected: %s' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--run-dir', required=True)
    ap.add_argument('--eval-windows', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    if os.path.exists(a.out):
        print('refused: output exists', file=sys.stderr)
        return 2
    with open(os.path.join(a.run_dir, 'run_record.json'), encoding='utf-8') as f:
        rr = json.load(f)
    if rr.get('label_open', {}).get('synthetic') is not True:
        print('refused: the day table was not produced from a synthetic label table', file=sys.stderr)
        return 2
    win = {}
    with open(a.eval_windows, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            win[r['vehicle_day']] = win.get(r['vehicle_day'], 0) + 1
    with open(os.path.join(a.run_dir, 'day_points.json'), encoding='utf-8') as f:
        pts = json.load(f)
    cols = {}
    with open(os.path.join(a.run_dir, 'day_table.csv'), newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            for th in THETAS:
                cols.setdefault((r['system'], th), []).append((r['vehicle_day'], float(r[th])))
    chk('day table covers the eval_windows vehicle-days', all(len(v) == len(win) and {d for d, _ in v} == set(win)
                                                              for v in cols.values()),
        '%d columns x %d days; %d days in eval_windows' % (len(cols), len(next(iter(cols.values()))), len(win)),
        '12 columns x 40 days, same day set')
    diffs = []
    worst_pos = 0.0
    for (sc, th), vals in sorted(cols.items()):
        eq = math.fsum(v for _, v in vals) / len(vals)
        ww = math.fsum(v * win[d] for d, v in vals) / sum(win[d] for d, _ in vals)
        p = pts['%s|%s' % (th, sc)]['value']
        worst_pos = max(worst_pos, abs(eq - p))
        diffs.append(abs(ww - eq))
        L.append('     info %s %s: day-equal %r point %r window-weighted %r' % (sc, th, eq, p, ww))
    chk('positive: day-equal mean of each column == point value (12 columns)', worst_pos <= TOL, worst_pos, '<= 1e-9')
    n_big = sum(1 for d in diffs if d > TOL)
    chk('must-fail: vehicle-days weighted by window count differ from the day-equal point for some column',
        max(diffs) > TOL, 'max %r, min %r, %d of %d columns > 1e-9' % (max(diffs), min(diffs), n_big, len(diffs)),
        '> 1e-9 for at least one column')
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    nf = sum(1 for l in L if l.startswith('FAIL'))
    print('FAIL count: %d' % nf)
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main())
