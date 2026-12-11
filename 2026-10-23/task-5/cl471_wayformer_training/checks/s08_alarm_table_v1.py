"""CL471 /home alarm of 2026-11-22: every figure the alarm report quotes, computed from the saved records. Reads only; prints to stdout.
Sources: raw/watch_launch_v4_1.log (rounds up to this run), records/s08_look_1..4, s08_home_evidence_1, records/s07_step0b_final_state.txt.
Not compared: inode use (the df -i line of the evidence script failed) and any other account's write counters (not readable).
Rates are rounded up and minutes down, so neither looks better than measured."""
import collections
import datetime
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
LINE = int(re.search(r'^HOME_LINE=(\d+)', (H / 'remote/watch_launch_v4_1.sh').read_text(encoding='utf-8'), re.M).group(1))
start = (H / 'REPORT_CL471_START_20261122.md').read_text(encoding='utf-8')
PROMISE = int(re.search(r'快于 (\d+) GB/h', start).group(1))


def rd(rel):
    return (H / rel).read_text(encoding='utf-8', errors='replace')


def ts(s):
    return datetime.datetime.fromisoformat(s)


def span(a, b):
    sec = (b[0] - a[0]).total_seconds()
    rate = (a[1] - b[1]) / sec * 3600 / 1e9
    out = '%s %.1f -> %s %.1f GB, %d s, %d GB/h' % (a[0].strftime('%H:%M:%S'), a[1] / 1e9, b[0].strftime('%H:%M:%S'), b[1] / 1e9, sec, math.ceil(rate))
    return sec, rate, out


rounds = [(ts(m.group(1)), int(m.group(2))) for m in re.finditer(r'^(\S+) \[\w+\] .*?home_avail=(\d+)', rd('raw/watch_launch_v4_1.log'), re.M)]
print('LINE %d PROMISE %d rounds %d' % (LINE, PROMISE, len(rounds)))
print('== watcher rounds')
for a, b in zip(rounds, rounds[1:]):
    sec, rate, out = span(a, b)
    print(out + ('  >=10min_faster_than_promise' if sec >= 600 and rate > PROMISE else '') + ('  crosses_line' if a[1] >= LINE > b[1] else ''))

print('== readings after the alarm')
alarm = next(r for r in rounds if r[1] < LINE)
pts = [alarm]
for name in ('s08_look_1', 's08_home_evidence_1', 's08_look_2', 's08_look_3', 's08_look_4'):
    t = rd('records/%s.txt' % name)
    pts.append((ts(re.search(r'^NOW (\S+)', t, re.M).group(1)), int(re.search(r'^AVAIL /home (\d+)', t, re.M).group(1))))
e = rd('records/s08_home_evidence_1.txt')
end = (ts(re.search(r'^NOW_END (\S+)', e, re.M).group(1)), int(re.search(r'^AVAIL_END /home (\d+)', e, re.M).group(1)))
pts.append(end)
pts.sort()
for a, b in zip(pts, pts[1:]):
    print(span(a, b)[2])
sec, rate, out = span(alarm, pts[-1])
print('since alarm: %s; empty in %d min if that average continued (inference)' % (out, math.floor(pts[-1][1] / 1e9 / rate * 60)))

print('== ours')
o0 = int(re.search(r'^OUR_HOME_ALL (\d+)', rd('records/s07_step0b_final_state.txt'), re.M).group(1))
o1 = int(re.search(r'^OUR_HOME_ALL (\d+)', e, re.M).group(1))
print('OUR_HOME_ALL %d -> %d: change %d bytes' % (o0, o1, o1 - o0))
part = e.split('our descriptors open for writing in /home:')[1].split('END_OPEN_FOR_WRITING')[0].split()
print('our descriptors open for writing in /home: %d' % len(part))
root = re.search(r'^\S+\s+/\s+(\d+)\s+(\d+)', e, re.M)
print('root file system: avail %.1f of %.1f GB' % (int(root.group(2)) / 1e9, int(root.group(1)) / 1e9))

print('== processes in D state over the 12 samples (root left out by the evidence script)')
rows = re.findall(r'^  (\S+)\s+(\d+)\s+D\S*\s+\S+\s+\S+\s+(\S+)', e, re.M)
print('by account: %s' % dict(collections.Counter(u for u, _, _ in rows)))
print('by name: %s' % dict(collections.Counter(c for _, _, c in rows).most_common()))
