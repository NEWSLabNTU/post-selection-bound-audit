"""CL689 r4 review helper: section 5 table of PACKET_DIRECTION_READING_r4.md against the stored output C71
(cl686_design_r8/theta_bands_cl686_run2.txt), column by column as printed; plus the packet's claims that every band equals
point +/- q*se within the rounding of the printed se and q, that bands are point +/- half-width, and that q runs from 2.534 to
8.397 across the sixteen rows.
Rounding bound for |half - q*se|: 0.0005*q + 0.0005*se + 0.0005 (half, se and q each printed to 3 decimals) plus 1e-9.
usage: python -I -B check_table_r4.py <new output file>
"""
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PACKET = T5/'cl689_direction_reading_consultation'/'PACKET_DIRECTION_READING_r4.md'
C71 = T5/'cl686_design_r8'/'theta_bands_cl686_run2.txt'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
packet_rows = {}
for line in PACKET.read_text(encoding='utf-8').splitlines():
    m = re.match(r'^\| (theta\d) \| (sys\d|mean3) \| ([-+0-9.]+) \| ([-+0-9.]+) to ([-+0-9.]+) \| ([0-9.]+) \| ([0-9.]+) \| ([0-9.]+) \| ([0-9.]+) \|$', line)
    if m:
        packet_rows[(m.group(1), m.group(2))] = dict(pt=m.group(3), lo=m.group(4), hi=m.group(5), half=m.group(6), se=m.group(7),
                                                      q=m.group(8), hd=m.group(9))
stored, theta = {}, None
for line in C71.read_text(encoding='utf-8').splitlines():
    t = re.match(r'^(theta\d) ', line)
    if t:
        theta = t.group(1)
    m = re.match(r'^\s+(sys\d|mean3)\s+pt=(\S+) band=\[(\S+),(\S+)\] half=(\S+) se=(\S+) q=(\S+) half_over_DELTA=(\S+)', line)
    if m:
        stored[(theta, m.group(1))] = dict(pt=m.group(2), lo=m.group(3), hi=m.group(4), half=m.group(5), se=m.group(6), q=m.group(7),
                                           hd=m.group(8))
lines, bad = [], []
norm = lambda s: '%+.3f' % float(s)
for key in sorted(set(packet_rows) | set(stored)):
    p, s = packet_rows.get(key), stored.get(key)
    if p is None or s is None:
        bad.append(key)
        lines.append('%s | present in packet %s / stored %s | FAIL' % (key, p is not None, s is not None))
        continue
    cols_ok = all(norm(p[c]) == norm(s[c]) for c in ('pt', 'lo', 'hi', 'half', 'se', 'q', 'hd'))
    half, se, q, pt = float(p['half']), float(p['se']), float(p['q']), float(p['pt'])
    bound = 0.0005 * q + 0.0005 * se + 0.0005 + 1e-9
    qse_ok = abs(half - q * se) <= bound
    sym_ok = abs((pt - half) - float(p['lo'])) <= 0.0011 and abs((pt + half) - float(p['hi'])) <= 0.0011
    ok = cols_ok and qse_ok and sym_ok
    bad += [] if ok else [key]
    lines.append('%s %s | columns equal %s | |half - q*se| %.5f <= %.5f %s | band = pt +/- half %s | %s'
                 % (key[0], key[1], cols_ok, abs(half - q * se), bound, qse_ok, sym_ok, 'PASS' if ok else 'FAIL'))
qs = [float(r['q']) for r in packet_rows.values()]
claim = re.search(r'Across the sixteen rows q runs from ([0-9.]+) to ([0-9.]+)\.', PACKET.read_text(encoding='utf-8'))
range_ok = len(qs) == 16 and claim and (min(qs), max(qs)) == (float(claim.group(1)), float(claim.group(2)))
lines.append('q range in table %s..%s; sentence says %s..%s; rows %d | %s' % (min(qs), max(qs), claim.group(1), claim.group(2), len(qs),
                                                                         'PASS' if range_ok else 'FAIL'))
lines.append('rows compared %d; failing %s' % (len(packet_rows), bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
