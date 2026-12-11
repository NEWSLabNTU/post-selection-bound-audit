"""CL555 ruling 1 item 2: measured intervals between v3.1's waiting lines on 142 (same loop code as v3.2: formal_daemon_v3_2.py:321, :388).
Reads only records/s18_measure_142_1.txt (the whole v3.1 log as printed read-only by checks/s18_measure_142_v1.sh).
Prints every interval between two successive waiting lines, split into: (a) the two lines are neighbours in the log; (b) other lines lie
between them.  The bound of release_hold_r3.sh is 720 s; the ruling's stop rule: any measured interval above 720 s -> stop and report."""
import datetime
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
text = (H / 'records/s18_measure_142_1.txt').read_text(encoding='utf-8')
part = text.split('### v3.1 log, every line (cut at 160 characters)\n', 1)[1].split('### repack job logs', 1)[0]
lines = [re.match(r'^(\d+):(.*)$', x).groups() for x in part.splitlines()]
WAIT = re.compile(r'^(\S+) conditions A\(lzf sums\)=False B\(gate1\)=True$')
waits = [(int(n), datetime.datetime.strptime(WAIT.match(s).group(1), '%Y-%m-%dT%H:%M:%S%z')) for n, s in lines if WAIT.match(s)]
print('LOG lines=%d waiting_lines=%d other_lines=%d' % (len(lines), len(waits), len(lines) - len(waits)))
neigh, between = [], []
for (n1, t1), (n2, t2) in zip(waits, waits[1:]):
    gap = (t2 - t1).total_seconds()
    (neigh if n2 == n1 + 1 else between).append((gap, n1, n2))
for name, rows in (('a_neighbours', neigh), ('b_other_lines_between', between)):
    gaps = sorted(g for g, _, _ in rows)
    print('INTERVALS %s n=%d min=%s max=%s over_720=%d' % (name, len(gaps), gaps[0] if gaps else None, gaps[-1] if gaps else None,
                                                         sum(1 for g in gaps if g > 720)))
    print('  values_s %s' % [int(g) for g, _, _ in rows])
over = [r for r in neigh + between if r[0] > 720]
for g, n1, n2 in over:
    print('OVER_720 %d s between log lines %d and %d' % (g, n1, n2))
print('CONDITION_INTERVALS max=%d over_720=%d' % (max(g for g, _, _ in neigh + between), len(over)))
