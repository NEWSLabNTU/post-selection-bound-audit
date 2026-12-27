"""Seed 08's batch times per quarter of an hour from its own timing log (records/READ_S08_TIMING_142.txt); clock of the log tied to the time of the read."""
import base64, datetime as dt, json, re, statistics as st, zlib
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
t = (R / 'READ_S08_TIMING_142.txt').read_text(encoding='utf-8')
rows = [json.loads(x) for x in zlib.decompress(base64.b64decode(re.search(r'BEGIN64\n(\S+)\nEND64', t).group(1))).splitlines()]
read = dt.datetime.fromisoformat(re.search(r'^(2026\S+)$', t, re.M).group(1)).replace(tzinfo=None)
zero = read - dt.timedelta(seconds=rows[-1]['end_s'])           # the last row was written at most a few seconds before the read
c = re.findall(r'^CKPT (\d+) epoch=(\d+)', (R / 'READ_S08_BATCH_TIMES_142.txt').read_text(encoding='utf-8'), re.M)
at = {int(e): dt.datetime.fromtimestamp(int(s)) for s, e in c}
last = [r for r in rows if r['epoch'] == 83][-1]
print('CLOCK last batch of epoch 83 at %s, its checkpoint written at %s' % ((zero + dt.timedelta(seconds=last['end_s'])).time().isoformat('seconds'), at[83].time()))
wall = lambda r: zero + dt.timedelta(seconds=r['end_s'])


def line(name, a, b):
    w = [(q, r) for q, r in zip(rows, rows[1:]) if a <= wall(r) < b]
    gap = [r['end_s'] - q['end_s'] for q, r in w]
    print('%s %s to %s: %d batches, mean %.3f s per batch, median %.3f, 95th percentile %.3f; mean inside the step %.3f, waiting before it %.3f' % (
        name, a.strftime('%H:%M'), b.strftime('%H:%M'), len(w), sum(gap) / len(gap), st.median(gap), sorted(gap)[int(.95 * len(gap))], st.mean(r['batch_s'] for _, r in w), st.mean(r['before_batch_s'] for _, r in w)))
    return sum(gap) / len(gap)


h = lambda x: dt.datetime(2026, 12, 13, *map(int, x.split(':')))
before = line('ASKED before', h('14:30'), h('15:00'))
after = line('ASKED after', h('16:00'), h('16:25'))
a = h('14:15')
while a < h('16:25'):
    line('QUARTER', a, min(a + dt.timedelta(minutes=15), h('16:25')))
    a += dt.timedelta(minutes=15)
for e in range(80, 84):
    print('EPOCH %d took %.0f s, checkpoint at %s' % (e, (at[e] - at[e - 1]).total_seconds(), at[e].time()))
left = 150 * 3801 - ((rows[-1]['epoch'] - 1) * 3801 + rows[-1]['batch_idx'] + 1)
whole = (at[82] - at[72]).total_seconds() / 10                  # whole epochs before the slowdown, with what lies between them
print('LEFT %d batches after epoch %d batch %d' % (left, rows[-1]['epoch'], rows[-1]['batch_idx']))
print('END at the pace of 16:00 to 16:25: %s' % (read + dt.timedelta(seconds=left * after)).isoformat(timespec='minutes'))
print('END at the pace of epochs 73 to 82 (%.0f s each) from now on: %s' % (whole, (read + dt.timedelta(seconds=left * whole / 3801)).isoformat(timespec='minutes')))
