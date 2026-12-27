"""End of the seed-07 noise chain on card 1, from the job's own records (OWN_LOGS_03.txt, READ_02.txt, OWN_LOGS_01.txt)."""
import datetime as D, re
rows = [l for l in open('OWN_LOGS_03.txt', encoding='utf-8') if l.startswith('seed ')]
w = {}
for l in rows:
    p = l.split()
    w[(p[1], p[4], p[5], p[6])] = l.split('wall_seconds ')[1].strip()
left = [k for k, v in w.items() if k[0] == '07' and v == 'None']
cur, rest = left[0], left[1:]
assert cur == ('07', 'positive', 'N1b', '0') and len(rest) == 8
start = D.datetime.fromisoformat('2026-12-13T22:14:04')
s = sum(float(w[('06',) + k[1:]]) for k in rest)
own = float(w[('07', 'positive', 'N1', '0')]) / float(w[('06', 'positive', 'N1', '0')])
# the current segment has run longer than seed 06's: its end is taken from its own rate, N1's last logged row count as the least total
t0 = D.datetime.fromisoformat('2026-12-13T23:07:19'); least = t0 + D.timedelta(seconds=(2988890 - 2900333) / 911.0)
end = least + D.timedelta(seconds=s + 15 * len(rest))
size = {'N1': 4620, 'N1b': 4620, 'N2': 22622}
gb = sum(size[k[2]] for k in rest) / 1024
out = ['segments left after the current one: %d' % len(rest),
       'seconds of the same segments for seed 06: %.1f' % s,
       'current segment ends no earlier than %s' % least.strftime('%Y-%m-%d %H:%M'),
       'chain end at seed 06 durations: %s' % end.strftime('%Y-%m-%d %H:%M'),
       'seed 07 over seed 06 for N1 amplitude 0: %.3f' % own,
       'GiB still to be written by this chain at seed 06 sizes: %.1f' % gb,
       'GiB free on /mnt/evo after it, if nobody else writes: %.1f' % (196 - gb),
       'GiB required by the environment check (70e9 bytes): %.1f' % (70e9 / 2**30)]
open('ESTIMATE.txt', 'x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n'); print('\n'.join(out))
