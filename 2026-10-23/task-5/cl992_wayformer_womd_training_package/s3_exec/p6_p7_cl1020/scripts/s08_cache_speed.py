"""Numbers of one READ_S08_CACHE_SPEED_142_<tag>.txt: page-cache share of seed 08's data and batch times per 15 minutes. usage: s08_cache_speed.py TAG [HH:MM start of the quarters]"""
import base64, datetime as dt, json, re, statistics as st, sys, zlib
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
t = (R / ('READ_S08_CACHE_SPEED_142_%s.txt' % sys.argv[1])).read_text(encoding='utf-8')
c = [(int(a), int(b), f) for a, b, f in re.findall(r'^(\d+) (\d+) (cache_lzf/\S+\.h5)$', t, re.M)]
res, size = sum(x[0] for x in c), sum(min(x[1], 10**18) for x in c)
print('READ', re.search(r'^2026\S+$', t, re.M).group(0))
print('DATA files %d size %d bytes = %.1f GB; in memory %d bytes = %.1f GB; share %.4f; lowest file %.3f %s' % (len(c), size, size / 1e9, res, res / 1e9, res / size, *min((a / b, f) for a, b, f in c)))
print('MEM', {k: round(int(v) * 1024 / 1e9, 1) for k, v in re.findall(r'^(Mem\w+|Cached|\w+\(file\)):\s+(\d+) kB', t, re.M)}, 'GB')
rows = [json.loads(x) for x in zlib.decompress(base64.b64decode(re.search(r'BEGIN64\n(\S+)\nEND64', t).group(1))).splitlines()]
last = dt.datetime.fromtimestamp(float(re.search(r'^LAST .* mtime (\S+)$', t, re.M).group(1)))
zero = last - dt.timedelta(seconds=rows[-1]['end_s'])             # the log's clock tied to the file time of its last row
w = [(zero + dt.timedelta(seconds=r['end_s']), r['end_s'] - q['end_s'], r) for q, r in zip(rows, rows[1:])]
print('TAIL from %s to %s, %d batches' % (w[0][0].isoformat(timespec='seconds'), w[-1][0].isoformat(timespec='seconds'), len(w)))
g = max(w, key=lambda x: x[1]); print('LONGEST gap between two batches %.1f s, at %s, epoch %d batch %d' % (g[1], g[0].time().isoformat('seconds'), g[2]['epoch'], g[2]['batch_idx']))
a = dt.datetime.combine(last.date(), dt.time.fromisoformat(sys.argv[2] if len(sys.argv) > 2 else '16:00'))
while a < last:
    b = min(a + dt.timedelta(minutes=15), last + dt.timedelta(seconds=1)); x = [(y, r) for s, y, r in w if a <= s < b]
    if x: print('QUARTER %s to %s: %d batches, mean %.3f s, median %.3f; inside the step %.3f, waiting before it %.3f' % (a.strftime('%H:%M'), b.strftime('%H:%M'), len(x), st.mean(y for y, _ in x), st.median(y for y, _ in x), st.mean(r['batch_s'] for _, r in x), st.mean(r['before_batch_s'] for _, r in x)))
    a += dt.timedelta(minutes=15)
left = 150 * 3801 - ((rows[-1]['epoch'] - 1) * 3801 + rows[-1]['batch_idx'] + 1)
m = [y for s, y, _ in w if s >= last - dt.timedelta(minutes=30)]
print('LEFT %d batches after epoch %d batch %d; last 30 minutes %.3f s per batch, at that pace the end is %s' % (left, rows[-1]['epoch'], rows[-1]['batch_idx'], st.mean(m), (last + dt.timedelta(seconds=left * st.mean(m))).isoformat(timespec='minutes')))
