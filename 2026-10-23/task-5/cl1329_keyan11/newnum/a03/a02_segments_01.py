"""PC, read-only. Rebuilds the time line of a02's real first group from CPU seconds that research 10 read from /proc
while it ran (saved SSH records), the cache mark and the outer exit record. Output: average cores between readings
and, for each seed, the single-thread span before the 8-thread span.
Model: at any time the process is either single-threaded (1 core) or in the torch training loop (c cores).
Usage: python -I -B a02_segments_01.py <ssh_log folder>"""
import json, re, sys
from pathlib import Path
L = Path(sys.argv[1])
CACHE = 1797565301675978375
G = 51848.730612328
END_AT = 1797617150413526152
pts = {}
for n in range(9727, 9811):
    o = L / ('%d_10.4.42.241' % n) / 'stdout.txt'
    if not o.is_file():
        continue
    t = o.read_text('utf-8', 'replace')
    if '"pid": 531296' not in t:
        continue
    a = re.search(r'"at_ns": (\d+).*?"original_cpu_ticks": (\d+)', t, re.S)
    b = re.findall(r'"stime_ticks": (\d+), "tick_ns": (\d+), "total_cpu_s": ([\d.]+)', t)
    if a and 'original_cpu_ticks' in t:
        first = int(re.search(r'"at_ns": (\d+)', t[t.index('"absent"'):]).group(1))
        pts[(first - CACHE) / 1e9] = (int(a.group(2)) / 100, n)
    if b:
        at = [int(x) for x in re.findall(r'"at_ns": (\d+), "effective_available_B"', t)]
        assert len(at) == len(b) == 2, (n, at, b)
        for x, y in zip(at, b):
            pts[(x - CACHE) / 1e9] = (float(y[2]), n)
end_cpu = 305888.052355 + 29038.809172
T = sorted(pts)
print('cache at t=0, group end at t=%.1f, outer CPU total %.1f s' % ((END_AT - CACHE) / 1e9, end_cpu))
prev = None
for t in T + [(END_AT - CACHE) / 1e9]:
    c = pts[t][0] if t in pts else end_cpu
    if prev and t - prev[0] > 60:
        print('t %8.1f -> %8.1f  cpu %9.1f -> %9.1f  cores %.3f' % (prev[0], t, prev[1], c, (c - prev[1]) / (t - prev[0])))
    elif prev:
        print('t %8.1f -> %8.1f  short interval, cores %.3f' % (prev[0], t, (c - prev[1]) / (t - prev[0])))
    prev = (t, c)


def single(t0, c0, t1, c1, c):
    """seconds at one core inside an interval that is otherwise at c cores"""
    return (c * (t1 - t0) - (c1 - c0)) / (c - 1)


near = lambda x: min(T, key=lambda t: abs(t - x))
a, b1, b2, c1, c2, d = near(7090), near(12905), near(22344), near(31501), near(36401), near(50282)
for c in (7.4, 7.5, 7.6, 7.7, 7.8):
    rows = [single(0, i, a, pts[a][0], c) for i in (615.4,)]
    rows += [single(b1, pts[b1][0], b2, pts[b2][0], c), single(c1, pts[c1][0], c2, pts[c2][0], c),
             single(d, pts[d][0], (END_AT - CACHE) / 1e9, end_cpu, c)]
    s = sum(rows)
    print('c %.1f  single-thread: seed1 %.0f  seed1->2 %.0f  seed2->3 %.0f  after seed 3 %.0f  sum %.0f  training %.0f (%.1f %% of G)'
          % (c, *rows, s, G - s, 100 * (G - s) / G))
