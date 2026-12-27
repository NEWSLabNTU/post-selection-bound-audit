"""First rate of the 08 ledger and free-space trend on 133, from the saved reading and the observer log. Usage: <python> -B rate_first.py <reading record> <out (new)>"""
import datetime, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H.parents[1] / 'n0_entry/records' / sys.argv[1]).read_text(encoding='utf-8')
r = json.loads(next(x for x in t.splitlines() if x.startswith('{"script"')))
L = r['ledgers']['20261008']
fp = json.loads(re.search(r'FIRST_PROGRESS (\{"seen".*?\}) reading', (H / 'observe08_r2_20261213_01.log').read_text(encoding='utf-8')).group(1))
T = datetime.datetime.fromisoformat
o = ['ledger keys ' + ', '.join(sorted(L)), 'boundary ' + json.dumps(L.get('boundary')), 'first ' + json.dumps(fp)]
b = L.get('boundary') or {}
if b.get('rows'):
    s = (T(b['seen']) - T(fp['seen'])).total_seconds(); rate = (b['rows'] - fp['rows']) / s
    o.append('EARLY rows/s %.1f over %.0f s; windows %s of 5858; rows %s of 3299254' % (rate, s, b['windows'], b['rows']))
    o.append('ESTIMATE end at that rate %s' % (T(b['seen']) + datetime.timedelta(seconds=(3299254 - b['rows']) / rate)).strftime('%Y-%m-%d %H:%M'))
pts = [(T('2026-12-13T00:51:09+08:00'), 275004710912), (T(L['launch']['time']), L['launch']['available_bytes']), (T(r['start']), r['available_bytes'])]
for (a, x), (c, y) in zip(pts, pts[1:]):
    o.append('free %d -> %d B, %s to %s: %.1f GB/h' % (x, y, a.strftime('%H:%M:%S'), c.strftime('%H:%M:%S'), (x - y) / 1e9 / ((c - a).total_seconds() / 3600)))
(H / sys.argv[2]).open('x', newline='\n').write('\n'.join(o) + '\n'); print('\n'.join(o))
