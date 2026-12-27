"""CL1076 (reviewer's own check): the P2 report table against the raw SSH stdout.

Usage: check_p2_table.py REPORT.md STDOUT.txt
Each table row (pair, group, rows, xy differ, score differ, top differs, max xy, max score) is compared with
the counts object printed for that pair in the stdout.  Counts are compared exactly; maxima to 9 significant
digits (the report prints 9).  Also prints, per comparison family, the largest xy maximum, and the pairs in the
stdout that the report does not list.
"""
import json
import re
import sys


def main():
    report, stdout = sys.argv[1], sys.argv[2]
    raw = {}
    for line in open(stdout, encoding='utf-8'):
        m = re.match(r'^(\w+_vs_\w+) (\{.*\})\s*$', line)
        if m:
            raw[m.group(1)] = json.loads(m.group(2))['counts']
    rows = []
    for line in open(report, encoding='utf-8'):
        m = re.match(r'^\| (\w+_vs_\w+) \[C01\] \| (\w+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\S+) \| (\S+) \|\s*$', line)
        if m:
            rows.append(m.groups())
    bad = 0
    seen = set()
    for pair, grp, n, xy, sc, top, mx, ms in rows:
        seen.add((pair, grp))
        c = raw.get(pair, {}).get(grp)
        if c is None:
            print('NO_RAW', pair, grp)
            bad += 1
            continue
        ok = (int(n) == c['rows'] and int(xy) == c['xy_diff'] and int(sc) == c['score_diff'] and
              int(top) == c['top_diff'] and '%.9g' % float(mx) == '%.9g' % c['max_abs_xy_m'] and
              '%.9g' % float(ms) == '%.9g' % c['max_abs_score'])
        if not ok:
            bad += 1
            print('MISMATCH', pair, grp, 'report', (n, xy, sc, top, mx, ms), 'raw', c)
    missing = [(p, g) for p in raw for g in raw[p] if (p, g) not in seen]
    print('REPORT_ROWS', len(rows), 'RAW_GROUPS', sum(len(v) for v in raw.values()), 'MISMATCHES', bad,
          'RAW_NOT_IN_REPORT', len(missing))
    extra = {'all_equal': 0, 'nonfinite': 0, 'top': 0}
    for p in raw:
        for g, c in raw[p].items():
            extra['all_equal'] += c['all_equal']
            extra['nonfinite'] += c['nonfinite_score_diff'] + c['nonfinite_xy_diff']
            extra['top'] += c['top_diff']
    print('SUM_ALL_EQUAL', extra['all_equal'], 'SUM_NONFINITE', extra['nonfinite'], 'SUM_TOP_DIFF', extra['top'])
    fam = {}
    for p in raw:
        key = 'vs_original' if p.endswith('_V') or 'original' in p else 'between_new_runs'
        for g, c in raw[p].items():
            k = (key, g)
            fam[k] = max(fam.get(k, 0.0), c['max_abs_xy_m'])
    for k in sorted(fam):
        print('FAMILY_MAX_XY_M', k[0], k[1], '%.9g' % fam[k])


if __name__ == '__main__':
    main()
