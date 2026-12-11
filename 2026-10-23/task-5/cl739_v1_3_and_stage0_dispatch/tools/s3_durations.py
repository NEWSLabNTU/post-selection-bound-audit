"""CL739 supplement 10 r2: section-3 durations from the raw stderr of each identity run, and a check of a freeze
record's item 6 against them.

A duration is the difference of the cumulative-time column of two mark lines of the same run:
  r4 / r5 (supplements 08, 09): '[cl739] section 3 start' -> '[cl739] section 3 complete'
  r3 (supplement 07; no section-3 marks, the phase ran between these two): 'report written' -> 'supp07 readings written'
usage (from the task directory):
  python -I -B tools/s3_durations.py                    # print the table
  python -I -B tools/s3_durations.py --check RECORD [--expect-fail OLD_RECORD]
                                                        # check RECORD's item 6 line ('6. **时限依据**'); OLD_RECORD
                                                        # must fail the same check
The check passes when every G and P duration below appears in item 6 (one decimal, followed by ' s') and no number in
item 6 equals a cumulative end time of these runs (the mistake of the r5 record).  Each check prints observed and
expected."""
import re
import sys

RUNS = [  # label, stderr file, start mark, end mark
    ('supp07 chain_r3 G', 'rehearsal_r3_fetch/runs/chain_r3/groups/F1_d00_G_direct_main_k00/try01/stderr.log',
     'report written', 'supp07 readings written'),
    ('supp07 chain_r3 P', 'rehearsal_r3_fetch/runs/chain_r3/groups/F1_d00_P_del_del_k00/try01/stderr.log',
     'report written', 'supp07 readings written'),
    ('supp08 s08_r4_G', 'fetch_r4/files/logs/s08_r4_G.stderr', 'section 3 start', 'section 3 complete'),
    ('supp08 s08_r4_P', 'fetch_r4/files/logs/s08_r4_P.stderr', 'section 3 start', 'section 3 complete'),
    ('supp09 run 1 s09_r5_G', 'fetch_r5/files/logs/s09_r5_G.stderr', 'section 3 start', 'section 3 complete'),
    ('supp09 run 1 s09_r5_P', 'fetch_r5/files/logs/s09_r5_P.stderr', 'section 3 start', 'section 3 complete'),
    ('supp09 run 2 s09_r5b_G', 'fetch_r5b/files/logs/s09_r5b_G.stderr', 'section 3 start', 'section 3 complete'),
    ('supp09 run 2 s09_r5b_P', 'fetch_r5b/files/logs/s09_r5b_P.stderr', 'section 3 start', 'section 3 complete'),
]
LINE = re.compile(r'^\[cl739\] (.+?)\s+(\d+\.\d) s\s+maxrss')
LIMIT_S = 3600.0


def marks(path):
    out = {}
    for ln in open(path, encoding='utf-8', errors='replace'):
        m = LINE.match(ln.rstrip('\n'))
        if m:
            name = m.group(1).strip()
            if name in out:
                raise SystemExit('mark %r twice in %s' % (name, path))
            out[name] = float(m.group(2))
    return out


def table():
    rows = []
    for label, path, a, b in RUNS:
        mk = marks(path)
        t0, t1 = mk[a], mk[b]
        rows.append((label, path, a, t0, b, t1, round(t1 - t0, 1)))
    return rows


def item6(path):
    lines = [ln for ln in open(path, encoding='utf-8') if ln.startswith('6. **时限依据**')]
    if len(lines) != 1:
        raise SystemExit('item 6 line found %d times in %s' % (len(lines), path))
    return lines[0]


def check_text(text, rows):
    nums = [float(x) for x in re.findall(r'(\d+(?:\.\d+)?) s\b', text)]
    want = [r[6] for r in rows]
    missing = [w for w in want if not any(abs(n - w) < 1e-9 for n in nums)]
    cumulative = sorted({r[5] for r in rows} | {round(r[5]) for r in rows})
    used_cum = [n for n in nums if any(abs(n - c) < 1e-9 for c in cumulative)]
    return missing, used_cum


def main(argv):
    rows = table()
    print('label | file | start mark (cum. s) | end mark (cum. s) | duration s')
    for label, path, a, t0, b, t1, d in rows:
        print('%s | %s | %s %.1f | %s %.1f | %.1f' % (label, path, a, t0, b, t1, d))
    mx = max(r[6] for r in rows)
    print('max duration %.1f s; limit %.0f s = %.1f x the max' % (mx, LIMIT_S, LIMIT_S / mx))
    if len(argv) > 2 and argv[1] == '--check':
        ok_all = True
        path = argv[2]
        missing, used_cum = check_text(item6(path), rows)
        ok = not missing and not used_cum
        ok_all &= ok
        print('CHECK item6 %s observed missing=%s cumulative_used=%s expected missing=[] cumulative_used=[] %s'
              % (path, missing, used_cum, 'PASS' if ok else 'FAIL'))
        if len(argv) > 4 and argv[3] == '--expect-fail':   # must fail: the r5 record (cumulative times)
            missing, used_cum = check_text(item6(argv[4]), rows)
            mf = bool(missing) or bool(used_cum)
            ok_all &= mf
            print('CHECK must_fail_record %s observed missing=%s cumulative_used=%s expected the check to fail %s'
                  % (argv[4], missing, used_cum, 'PASS' if mf else 'FAIL'))
        # must fail: item 6 written with the cumulative end times as durations
        bad = '6. **时限依据**：' + '、'.join('%.1f s' % r[5] for r in rows)
        missing, used_cum = check_text(bad, rows)
        mf = bool(missing) and bool(used_cum)
        print('CHECK must_fail_cumulative observed missing=%d cumulative_used=%d expected both > 0 %s'
              % (len(missing), len(used_cum), 'PASS' if mf else 'FAIL'))
        return 0 if (ok_all and mf) else 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
