"""CL522: the remaining figures of the report, from saved records.  Lower bounds are rounded down, upper bounds up.
 1. when /home became full, and the fall rates that the 22:54 chat quoted;
 2. the earliest moment batch 20 could be repacked if all six remaining batches passed upstream now (inference: the ten timed batches' best
    minutes-per-record, applied to the six remaining batches' record counts; transfers in sequence, the last batch repacked after its transfer);
 3. how late ok=19 can appear relative to batch 20 (inference: combinations of separately timed batches, no queued pair was ever observed).
Not covered: hashing time of the sums, VPN outages, faster transfers than any seen."""
import datetime
import json
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rd = lambda p: (H / p).read_text(encoding='utf-8', errors='replace')
rounds = re.findall(r'^(\S+) \[\w+\] .*?home_avail=(\d+)', rd('raw/watch_launch_v4_1.log'), re.M)
last = [r for r in rounds if int(r[1]) > 0][-1]
zero = re.search(r'^NOW (\S+)', rd('records/s09_look_3.txt'), re.M).group(1)
print('full between %s (%d bytes) and %s (%s bytes)' % (last[0], int(last[1]), zero, re.search(r'^AVAIL /home (\d+)', rd('records/s09_look_3.txt'), re.M).group(1)))
v = [float(x) for x in re.findall(r': ([\d.]+) GB/h', rd('records/s09_home_rate_1.txt'))]
print('22:46-22:54 rates %d to %d GB/h (outward)' % (math.floor(min(v)), math.ceil(max(v))))

fields = json.loads(rd('ref241/configs/formal-s20261007-v1.json'))['fields']
count = {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count'] for r in fields['train_roots']['value']}
t = re.findall(r'batch-(\d{4})\S* transfer_min=([\d.]+) repack_lag_min=([\d.]+)', rd('records/s09_timing_1.txt'))
x = min(float(a) / count[b] for b, a, _ in t)
y = min(float(c) / count[b] for b, _, c in t)
left = sorted(b for b in count if b > '0014')
need = x * sum(count[b] for b in left) + y * min(count[b] for b in left)
at = datetime.datetime.fromisoformat(re.search(r'^NOW (\S+)', rd('records/s09_full_disk_2.txt'), re.M).group(1))
print('records left %s total %d of %d' % (json.dumps({b: count[b] for b in left}, sort_keys=True), sum(count[b] for b in left), sum(count.values())))
print('batch 20 repacked no earlier than %d min after %s, i.e. %s (inference)' % (math.floor(need), at.strftime('%H:%M'), (at + datetime.timedelta(minutes=math.floor(need))).strftime('%H:%M')))
xs, ys = sorted(float(a) for _, a, _ in t), sorted(float(c) for _, _, c in t)
margins = sorted(a + c20 - c19 for a in xs for c20 in ys for c19 in ys)
print('ok20 minus ok19, if 20 was queued behind 19: %d to %d min in %d combinations; a watcher round is 10 min; combinations under 10 min: %d'
      % (math.floor(margins[0]), math.ceil(margins[-1]), len(margins), sum(1 for m in margins if m < 10)))
