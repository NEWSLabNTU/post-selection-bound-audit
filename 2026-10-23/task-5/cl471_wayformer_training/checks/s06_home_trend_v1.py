"""CL471 supplement 06: /home's decline between adjacent recorded readings (gaps of at least 10 minutes), rates rounded outward,
and what each end would mean if it continued (an inference, not a bound)."""
import datetime
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
ts = datetime.datetime.fromisoformat


def text(name):
    return (H / 'records' / name).read_text(encoding='utf-8', errors='replace')


rows = []
for t, v in re.findall(r'^\s+(2026-\S+) (\d+) ', text('s05_thresholds_v1.txt'), re.M):
    if ts(t) >= ts('2026-11-22T18:00:00+08:00'):
        rows.append((ts(t), int(v)))
facts = text('s06_facts_142_v1.txt')
rows.append((ts(re.search(r'^CLOCK142 (\S+)', facts, re.M).group(1)), int(re.search(r'^/home +(\d+)', facts, re.M).group(1))))
collect = text('s06_collect_candidates_v2.txt')
rows.append((ts(re.search(r'^(2026-\S+)', collect, re.M).group(1)), int(re.search(r'^AVAIL /home (\d+)', collect, re.M).group(1))))
final = text('s06_final_state_142_v1.txt')
rows.append((ts(re.search(r'^NOW (\S+)', final, re.M).group(1)), int(re.search(r'^AVAIL /home (\d+)', final, re.M).group(1))))
rows = sorted(set(rows))
rates = []
for (t0, v0), (t1, v1) in zip(rows, rows[1:]):
    h = (t1 - t0).total_seconds() / 3600
    if h >= 10 / 60:
        r = (v0 - v1) / h / 1e9
        rates.append(r)
        print('%s %d -> %s %d  %.3f GB/h over %.3f h' % (t0.isoformat(), v0, t1.isoformat(), v1, r, h))
lo, hi = math.floor(min(rates) * 10) / 10, math.ceil(max(rates) * 10) / 10
h_all = (rows[-1][0] - rows[0][0]).total_seconds() / 3600
mean = (rows[0][1] - rows[-1][1]) / h_all / 1e9
print('ADJACENT_RANGE %.1f %.1f GB/h (outward); MEAN %.3f GB/h from %s to %s' % (lo, hi, mean, rows[0][0].isoformat(), rows[-1][0].isoformat()))
t, v = rows[-1]


def when(target, rate, up):
    m = (t + datetime.timedelta(hours=(v - target) / 1e9 / rate)).timestamp() / 60
    m = math.ceil(m) if up else math.floor(m)
    return datetime.datetime.fromtimestamp(m * 60, t.tzinfo).strftime('%m-%d %H:%M')


for r, up in ((hi, False), (lo, True), (mean, False)):
    if r > 0:
        print('AT %.1f GB/h: below 82 GB at %s, empty at %s' % (r, when(82e9, r, up), when(0, r, up)))
