"""CL703 review helper: the section-4 table of PACKET_PLANTED_SIGNAL_r2.md against the stored outputs it was generated from.
- C65 (cl693_wayformer_amendment_02_draft/u_bands_cl693_run1.txt): mean3_point and mean3_band per policy, compared as printed (3 dp).
- C64 (cl231_policy_stage_real_run/REPORT_CL231.md): the line C65 names (line=N) must be the policy's "| 1_U 带 |" row; its last band
  (three-system mean) in full precision gives the half-width (hi - lo) / 2, compared after rounding to 3 dp.
- Also prints, per policy, C65's per-system field systems_with_upper_at_or_above_DELTA and the C65 line SYSTEM_BANDS_REACHING_DELTA,
  and the three per-system bands of the same C64 row, so the review can cite them.
usage: python -I -B check_table_cl703.py <new output file>
"""
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PACKET = T5/'cl703_planted_signal_consultation'/'PACKET_PLANTED_SIGNAL_r2.md'
C65 = T5/'cl693_wayformer_amendment_02_draft'/'u_bands_cl693_run1.txt'
C64 = T5/'cl231_policy_stage_real_run'/'REPORT_CL231.md'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
num = r'(-?[0-9]+\.[0-9]+)'
packet = {}
for line in PACKET.read_text(encoding='utf-8').splitlines():
    m = re.match(r'^\| (G_direct|H_cv|P_del|R_swap) \| %s \| %s to %s \| %s \|$' % (num, num, num, num), line)
    if m:
        packet[m.group(1)] = [m.group(i) for i in range(2, 6)]
stored, extra = {}, []
for line in C65.read_text(encoding='utf-8').splitlines():
    m = re.match(r'^(\S+) line=(\d+) mean3_point=(\S+) mean3_band=\[(\S+),(\S+)\] .* systems_with_upper_at_or_above_DELTA=(\[.*\])$', line)
    if m:
        stored[m.group(1)] = dict(line=int(m.group(2)), pt=m.group(3), lo=m.group(4), hi=m.group(5), systems=m.group(6))
    elif line.startswith('SYSTEM_BANDS') or line.startswith('DELTA'):
        extra.append(line)
c64 = C64.read_text(encoding='utf-8').splitlines()
lines, bad = [], []
for name in ('G_direct', 'H_cv', 'P_del', 'R_swap'):
    p, s = packet.get(name), stored.get(name)
    if p is None or s is None:
        bad.append(name)
        lines.append('%s | in packet %s / in C65 %s | FAIL' % (name, p is not None, s is not None))
        continue
    row = c64[s['line'] - 1]
    is_band_row = row.startswith('| 1_U 带 |')
    bands = re.findall(r'\[(-?[0-9.e-]+), (-?[0-9.e-]+)\]', row)
    lo, hi = float(bands[-1][0]), float(bands[-1][1])
    half = '%.3f' % ((hi - lo) / 2)
    same = [p[0] == s['pt'], p[1] == s['lo'], p[2] == s['hi'], p[3] == half,
            '%.3f' % lo == s['lo'], '%.3f' % hi == s['hi']]
    ok = all(same) and is_band_row and len(bands) == 4
    bad += [] if ok else [name]
    lines.append('%s | packet pt %s band %s..%s half %s | C65 pt %s band %s..%s | C64 line %d is 1_U band row %s, mean band [%r, %r] '
                 'half %s | %s' % (name, p[0], p[1], p[2], p[3], s['pt'], s['lo'], s['hi'], s['line'], is_band_row, lo, hi, half,
                                   'PASS' if ok else 'FAIL %s' % same))
    lines.append('   per-system bands on C64 line %d: %s | C65 systems_with_upper_at_or_above_DELTA=%s'
                 % (s['line'], ['[%.3f, %.3f]' % (float(a), float(b)) for a, b in bands[:3]], s['systems']))
lines += ['C65: ' + e for e in extra]
lines.append('rows compared %d; failing %s' % (len(packet), bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
