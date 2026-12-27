"""Free-space trend on 118 from the stored watch log: least-squares over the readings after a given time.
Usage: python -B space_trend.py <watch log> <start ISO time> <floor bytes>"""
import re, sys
from datetime import datetime, timedelta
t = open(sys.argv[1], encoding='utf-8').read(); t0 = datetime.fromisoformat(sys.argv[2]); floor = int(sys.argv[3])
p = [(datetime.fromisoformat(a), int(b)) for a, b in re.findall(r'NOW (\S+)\n\s+FREE (\d+)', t)]
p = [x for x in p if x[0] >= t0]; x = [(a - p[0][0]).total_seconds() / 3600 for a, _ in p]; y = [b / 1e9 for _, b in p]; n = len(p)
mx, my = sum(x) / n, sum(y) / n; s = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
print('readings', n, 'first', p[0], 'last', p[-1], 'slope GB/h', round(s, 3))
print('floor reached at', p[-1][0] + timedelta(hours=(p[-1][1] - floor) / 1e9 / -s) if s < 0 else 'not falling')
sh = re.findall(r'(\S+) SHARD_START (\d+_s\d+) ', t); en = dict((b, a) for a, b in re.findall(r'(\S+) SHARD_END (\d+_s\d+) ', t))
d = {k: datetime.fromisoformat(en[k]) - datetime.fromisoformat(a) for a, k in sh if k in en}; print('shard durations', {k: str(v) for k, v in d.items()})
m = max(d.values()); first = datetime.fromisoformat(sh[0][0]); print('three seeds on two cards end at', first + 18 * m, 'if every shard takes', m)
