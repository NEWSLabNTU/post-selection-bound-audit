"""08 rate across the PC restart (hourly readings kept on 133) and now; ESTIMATE of the end. Usage: <python> -B rate_after_restart.py <state record> <reading record> <out (new)>"""
import datetime, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[1] / 'n0_entry/records'; T = datetime.datetime.fromisoformat
s = (R / sys.argv[1]).read_text(encoding='utf-8')
p = [json.loads(m) for m in re.findall(r' READING (\{.*\})$', s, re.M)]
r = json.loads(next(x for x in (R / sys.argv[2]).read_text(encoding='utf-8').splitlines() if x.startswith('{"script"')))
L = r['ledgers']['20261008']; b = L['boundary']
p.append(dict(at=b['seen'], rows=b['rows'], windows=b['windows']))
o = []
for x, y in zip(p, p[1:]):
    d = (T(y['at']) - T(x['at'])).total_seconds()
    o.append('%s -> %s windows %d -> %d rate %.1f rows/s' % (x['at'][11:19], y['at'][11:19], x['windows'], y['windows'], (y['rows'] - x['rows']) / d))
v = (p[-1]['rows'] - p[-3]['rows']) / (T(p[-1]['at']) - T(p[-3]['at'])).total_seconds(); rates = [float(re.search(r'rate ([0-9.]+)', l).group(1)) for l in o[:-1]]
end = lambda q: (T(b['seen']) + datetime.timedelta(seconds=(3299254 - b['rows']) / q)).strftime('%m-%d %H:%M')
o.append('now windows %d of 5858 (%.1f%%), rows %d of 3299254 (%.1f%%), exit_code.txt %s, supervisor_live %s' % (b['windows'], 100 * b['windows'] / 5858, b['rows'], 100 * b['rows'] / 3299254, L['exit_code.txt'], L['supervisor_live']))
o.append('rate since %s: %.1f rows/s; ESTIMATE end %s (hourly extremes %.1f..%.1f rows/s: %s to %s)' % (p[-3]['at'][11:19], v, end(v), min(rates), max(rates), end(max(rates)), end(min(rates))))
(H / sys.argv[3]).open('x', newline='\n').write('\n'.join(o) + '\n'); print('\n'.join(o))
