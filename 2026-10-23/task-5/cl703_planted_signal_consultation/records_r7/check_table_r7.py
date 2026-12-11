"""CL703 r7 review helper: the section-4 table of PACKET_PLANTED_SIGNAL_r7.md (16 rows: four policies x three systems + three-system
mean) against the stored report C133 in r7 numbering (cl231_policy_stage_real_run/REPORT_CL231.md). Derived from records_r3/check_table_r3.py (ea3d4122); only the packet name changed.
- For each policy, the anchor is the exact heading line "#### <policy>"; the first "| 1_U |" row after it gives U (system 1, 2, 3,
  mean) and the first "| 1_U 带 |" row after it gives the four bands in full precision.
- Compared as printed: U, band ends and half-width (hi - lo) / 2, each rounded to 3 dp; the "upper end at or above Delta" mark is
  recomputed as hi >= Delta with Delta read from the report's positive-control block ("delta_mm").
- Also checks the packet's sentence "Per-system bands ... 3 of 12. Three-system-mean bands ... 0 of 4." and "Delta read from the
  report: 3.185 mm" against the recomputed values.
usage: python -I -B check_table_r7.py <new output file>
"""
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PACKET = T5/'cl703_planted_signal_consultation'/'PACKET_PLANTED_SIGNAL_r7.md'
C65 = T5/'cl231_policy_stage_real_run'/'REPORT_CL231.md'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
SYS = ['system 1', 'system 2', 'system 3', 'three-system mean']
num = r'(-?[0-9]+\.[0-9]+)'
ptext = PACKET.read_text(encoding='utf-8')
packet = {}
for line in ptext.splitlines():
    m = re.match(r'^\| (G_direct|H_cv|P_del|R_swap) \| (system [123]|three-system mean) \| %s \| %s to %s \| %s \| (yes|no) \|$'
                 % (num, num, num, num), line)
    if m:
        packet[(m.group(1), m.group(2))] = m.groups()[2:]
report = C65.read_text(encoding='utf-8').splitlines()
deltas = [re.search(r'"delta_mm": ([0-9.]+)', s).group(1) for s in report if '"delta_mm":' in s]
assert len(deltas) == 1, deltas
DELTA = float(deltas[0])
lines, bad = ['Delta from the report positive_control block: %r' % DELTA], []
per_sys_yes, mean_yes = 0, 0
for policy in ('G_direct', 'H_cv', 'P_del', 'R_swap'):
    anchors = [i for i, s in enumerate(report) if s.strip() == '#### ' + policy]
    assert len(anchors) == 1, (policy, anchors)
    a = anchors[0]
    u_row = next(i for i in range(a, len(report)) if report[i].startswith('| 1_U |'))
    b_row = next(i for i in range(a, len(report)) if report[i].startswith('| 1_U 带 |'))
    us = [c.strip() for c in report[u_row].strip().strip('|').split('|')][1:]
    bands = re.findall(r'\[(-?[0-9.e-]+), (-?[0-9.e-]+)\]', report[b_row])
    assert len(us) == 4 and len(bands) == 4, (policy, us, bands)
    lines.append('%s: anchor line %d, U row line %d, band row line %d' % (policy, a + 1, u_row + 1, b_row + 1))
    for k, name in enumerate(SYS):
        lo, hi = float(bands[k][0]), float(bands[k][1])
        want = ('%.3f' % float(us[k]), '%.3f' % lo, '%.3f' % hi, '%.3f' % ((hi - lo) / 2), 'yes' if hi >= DELTA else 'no')
        if want[4] == 'yes':
            if k < 3:
                per_sys_yes += 1
            else:
                mean_yes += 1
        got = packet.get((policy, name))
        ok = got == want
        bad += [] if ok else [(policy, name)]
        lines.append('  %s %s | packet %s | recomputed %s | %s' % (policy, name, got, want, 'PASS' if ok else 'FAIL'))
m = re.search(r'Delta read from the report: ([0-9.]+) mm\. Per-system bands with upper end at or above Delta: (\d+) of (\d+)\. '
              r'Three-system-mean bands with upper end at or above Delta: (\d+) of (\d+)\.', ptext)
summary_ok = bool(m) and m.groups() == ('%.3f' % DELTA, str(per_sys_yes), '12', str(mean_yes), '4')
bad += [] if summary_ok else ['summary sentence']
lines.append('summary sentence %s | recomputed Delta %.3f, per-system %d of 12, means %d of 4 | %s'
             % (m.groups() if m else None, DELTA, per_sys_yes, mean_yes, 'PASS' if summary_ok else 'FAIL'))
lines.append('rows in packet table %d; compared %d; failing %s' % (len(packet), 16, bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
