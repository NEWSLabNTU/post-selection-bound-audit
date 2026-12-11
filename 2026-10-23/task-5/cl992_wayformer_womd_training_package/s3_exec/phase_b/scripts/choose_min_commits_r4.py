# CL992-S3 phase B r4, row F5: apply the min_commits rule of plan r4 to the saved stdout of the read-only 142 run built by
# make_r4_s06_read_142.py.  Reads the S3_THROTTLE line of cl807-s06-spacing (and nothing on a server).
# Rule (plan r4 row F5, written before the read): over k in KS, the smallest k such that
#   A: for every share kind, the fraction of seed-06 k-commit windows whose rate is below 0.90 x the kind's pooled pace is
#      at most MAX_FRACTION (0.005), and
#   B: for every share kind, k <= floor(0.8 x W_kind x 0.5), the commits a share at 80% of the kind's pace makes in its
#      first 1800 s (so the must-reduce case of the review, a share 30 min old at 80%, is compared).
# No k satisfying A and B -> NO_VALUE (exit 3): the executor stops and reports; no value is chosen by hand.
# Also printed, as information: per kind the trailing-hour readings below 0.90 x W along the seed-06 shares, and the
# share-start ratios at each tau.
# usage: python -I -B choose_min_commits_r4.py STDOUT_TXT
import json, math, sys

KS = [3, 5, 8, 10, 15, 20, 30, 40, 60]
MAX_FRACTION = 0.005


def main(path):
    sp = None
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith('S3_THROTTLE ') and '"kind": "cl807_s06_spacing"' in line:
            sp = json.loads(line.split(' ', 1)[1])
    if sp is None:
        print('NO_SPACING_OUTPUT')
        return 2
    kinds = sp['kinds']
    print('kinds %d, resumed shares left out %s, other left out %s' % (len(kinds), sp['resumed_shares'], sp['left_out']))
    chosen = None
    for k in KS:
        rows, ok = [], True
        for kd, q in sorted(kinds.items()):
            kw = q['k_windows'].get(str(k)) or {}
            fr = kw.get('fraction_below')
            cap = math.floor(0.8 * q['windows_per_hour'] * 0.5)
            a = fr is not None and fr <= MAX_FRACTION
            b = k <= cap
            ok = ok and a and b
            rows.append('%s W=%.2f/h windows=%s below=%s fraction=%s A=%s cap=%d B=%s' % (kd, q['windows_per_hour'], kw.get('windows'), kw.get('below'),
                                                                                    None if fr is None else round(fr, 5), a, cap, b))
        print('k=%d %s' % (k, 'OK' if ok else 'no'))
        for x in rows:
            print('   ' + x)
        if ok and chosen is None:
            chosen = k
    for kd, q in sorted(kinds.items()):
        th = q['trailing_hour_readings']
        print('INFO trailing-hour %s readings=%s none=%s below=%s min_ratio=%s median_ratio=%s spacing=%s' % (kd, th['readings'], th['none'], th['below'],
              th['min_ratio'], th['median_ratio'], q['spacing_s']))
        for n, ss in sorted(q['share_starts'].items()):
            print('INFO start %s %s' % (n, ' '.join('tau=%d k=%s ratio=%s' % (s['tau_s'], s['commits_in_window'], None if s['ratio'] is None else round(s['ratio'], 3)) for s in ss)))
    if chosen is None:
        print('NO_VALUE')
        return 3
    print('MIN_COMMITS %d' % chosen)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
