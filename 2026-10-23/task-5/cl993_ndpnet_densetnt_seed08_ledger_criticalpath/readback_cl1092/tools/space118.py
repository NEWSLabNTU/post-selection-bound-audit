"""CL1092 section 5: how much of the fall of free space on / of 118 the CL1077 job explains, and what it still has to write.
Reads the two watch logs and SHARDS.json on the PC. Usage: python -B space118.py <out txt (new)>"""
import datetime, json, re, sys
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; J = CP / 'dense_n1zero118'; out = []
def say(*a): out.append(' '.join(str(x) for x in a)); print(out[-1])
one, two = ((J / 'watch' / n).read_text(encoding='utf-8') for n in ('watch_long_01.log', 'watch_long_02.log'))
two = two.split('DU_RC')[0]  # the first read of the new watcher
free = [(datetime.datetime.fromisoformat(a), int(b)) for a, b in re.findall(r'NOW (\S+)\n(?:  (?!NOW|FREE).*\n)*  FREE (\d+)', one + two)]
for a, b in zip(free, free[1:]):
    if a[1] - b[1] > 2e9: say('FALL', a[0].isoformat(), '->', b[0].isoformat(), a[1], '->', b[1], '=', a[1] - b[1], 'bytes')
du = {p: int(n) for n, p in re.findall(r'DU (\d+)\t(\S+)', two)}; own = du['/home/thsxw/dense_n1zero118_20261213']; total = du['/home/thsxw']
start = [int(x) for x in re.findall(r'SHARD_START pc_a .* free (\d+)', two)][0]
say('ACCOUNT all folders under /home/thsxw', total, 'of', int(re.findall(r'DF \S+ \d+ (\d+)', two)[0]), 'used on /')
say('JOB folder', own, 'bytes; free at job start', start, 'free at', free[-1][0].isoformat(), free[-1][1], 'fall', start - free[-1][1], 'not explained by the job folder at least', start - free[-1][1] - own)
done = [json.loads(x)['N1_0'] for x in re.findall(r'SHARD_RC 2026\d+_s\d+ rc=0 N0_RESULT (\{.*\})', two)]; per = max(d['sqlite_bytes'] / d['rows'] for d in done)
shards = json.loads((J / 'shards/SHARDS.json').read_text(encoding='utf-8'))['shards']; assert len(shards) == 12
allrows = 3 * sum(x['draws'] for x in shards)
say('ROWS of the whole job', allrows, 'bytes per row', round(per, 1), 'ledgers of the whole job', round(allrows * per), 'bytes')
left = allrows * per - own; say('LEFT to write at most about', round(left), '; free at the end if nobody else writes', round(free[-1][1] - left), '; margin over the 30e9 floor', round(free[-1][1] - left - 30e9))
late = [x for x in free if x[0] >= datetime.datetime.fromisoformat('2026-12-13T12:53:00+08:00')]; h = (late[-1][0] - late[0][0]).total_seconds() / 3600
say('SINCE', late[0][0].isoformat(), 'fall', round((late[0][1] - late[-1][1]) / h / 1e9, 2), 'GB/h; the job writes', round(2 * done[0]['sqlite_bytes'] / (56.33 / 60) / 1e9, 2), 'GB/h (two shards in 56.33 min)')
Path(sys.argv[1]).open('xb').write(('\n'.join(out) + '\n').encode())
