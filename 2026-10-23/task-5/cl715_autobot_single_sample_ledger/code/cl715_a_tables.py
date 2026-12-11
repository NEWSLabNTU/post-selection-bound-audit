"""CL715: tables from the fetched A outputs (records/fetched_a/out/a_s<seed>.json); reads nothing else, prints counts only.
For each seed:
  A1 differing rows: (window index in the selected list, batch k, batch rows b, position in the shuffled batch, original row index
     inside the batch, max |dtraj|) - listed in full;
  A1 grouped by batch kind (first / middle / last) and by b: rows and differing rows;
  A2 control (b-1 rows): differing cases with (window index, k, b);
  A3: windows by r (rows of the last batch) with differing rows per window: distribution of the share of differing rows.
Also: whether the A1 differing (window index, k, original row) sets are identical across the three seeds.
usage: python -E -s -B cl715_a_tables.py FETCHED_OUT_DIR OUT.txt
"""
import json
import os
import sys

import cl715_lib as X


def main():
    src, out = sys.argv[1], sys.argv[2]
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    lines, sets = [], {}
    for seed in ('20261007', '20261006', '20261008'):
        d = json.load(open(os.path.join(src, 'a_s%s.json' % seed), encoding='utf-8'))
        lines.append('== seed %s summary %s' % (seed, X.canonical(d['summary'])))
        diffs, by_kind, ctrl, a3 = [], {}, [], []
        for wi, w in enumerate(d['records']):
            nb = w['n_batches']
            for b in w['batches']:
                kind = 'first' if b['k'] == 0 else ('last' if b['k'] == nb - 1 else 'middle')
                key = (kind, b['b'] == 128)
                g = by_kind.setdefault(key, [0, 0])
                g[0] += b['A1']['rows']; g[1] += b['A1']['different']
                for pos, orig, mx in b['A1']['diff']:
                    diffs.append((wi, b['k'], b['b'], pos, orig, mx))
                c = b.get('A2_control_minus1')
                if c is not None and not c['bitwise']:
                    ctrl.append((wi, b['k'], b['b'], c['max_traj_all']))
            if 'A3' in w:
                a3.append((w['A3']['r'], w['A3']['different'], w['A3']['rows']))
        sets[seed] = sorted((x[0], x[1], x[4]) for x in diffs)
        lines.append('A1 differing rows: %d' % len(diffs))
        for x in diffs:
            lines.append('  A1 window#%d k=%d b=%d shuffled_pos=%d orig_row=%d max_dtraj=%.3g' % x)
        for key in sorted(by_kind):
            lines.append('  A1 by batch kind=%s full=%s: rows %d, differing %d' % (key[0], key[1], by_kind[key][0], by_kind[key][1]))
        lines.append('A2 control (b-1) differing: %d' % len(ctrl))
        for x in ctrl:
            lines.append('  A2ctrl window#%d k=%d b=%d max_dtraj=%.3g' % x)
        lines.append('A3 windows: %d; all rows differing in %d windows; none differing in %d windows'
                     % (len(a3), sum(1 for r, dd, n in a3 if dd == n), sum(1 for r, dd, n in a3 if dd == 0)))
        for lo, hi in ((1, 16), (17, 32), (33, 64), (65, 96), (97, 127)):
            sel = [(r, dd, n) for r, dd, n in a3 if lo <= r <= hi]
            lines.append('  A3 r in %d-%d: windows %d, rows %d, differing rows %d'
                         % (lo, hi, len(sel), sum(n for _, _, n in sel), sum(dd for _, dd, _ in sel)))
    same = sets['20261007'] == sets['20261006'] == sets['20261008']
    lines.append('A1 differing (window#, k, orig_row) identical across seeds: %s' % same)
    X.write_new(out, '\n'.join(lines) + '\n')
    print('\n'.join(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main())
