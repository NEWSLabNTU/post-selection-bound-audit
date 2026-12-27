"""ESTIMATE of the 08 ledger end: early shared-card rate until the running MTR segment ends, then the solo rate of seed 07. Usage: <python> -B eta08_mixed.py <out (new)>"""
import datetime, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / 'RATE_FIRST_20261213.txt').read_text()
b = json.loads(re.search(r'^boundary (.*)$', t, re.M).group(1)); shared = float(re.search(r'EARLY rows/s ([0-9.]+)', t).group(1))
solo = json.loads((H.parent / 'server_waiter/gen/chain133_real.json').read_text())['solo_rows_per_s']
T = datetime.datetime.fromisoformat; seen = T(b['seen']); o = []
for seg_end in ('2026-12-13T02:15:00+08:00', '2026-12-13T02:45:00+08:00'):
    rows = b['rows'] + shared * (T(seg_end) - seen).total_seconds()
    end = T(seg_end) + datetime.timedelta(seconds=(3299254 - rows) / solo)
    o.append('MTR segment ends %s (assumed) -> ledger end %s; shared %.1f rows/s, solo %.1f rows/s' % (seg_end[11:16], end.strftime('%m-%d %H:%M'), shared, solo))
(H / sys.argv[1]).open('x', newline='\n').write('\n'.join(o) + '\n'); print('\n'.join(o))
