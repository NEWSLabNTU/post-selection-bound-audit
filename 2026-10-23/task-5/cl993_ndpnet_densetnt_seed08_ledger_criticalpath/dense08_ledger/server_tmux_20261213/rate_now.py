"""Current 08 rate between the chain's one-hour reading and a saved reading; ESTIMATE of the end at that rate. Usage: <python> -B rate_now.py <reading record> <out (new)>"""
import datetime, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[1] / 'n0_entry/records'; T = datetime.datetime.fromisoformat
a = json.loads(re.search(r' SECOND_READING (\{.*?\})', (R / 'rate1h_133_20261213.txt').read_text(encoding='utf-8')).group(1))
r = json.loads(next(x for x in (R / sys.argv[1]).read_text(encoding='utf-8').splitlines() if x.startswith('{"script"')))
L = r['ledgers']['20261008']; b = L['boundary']
s = (T(b['seen']) - T(a['seen'])).total_seconds(); v = (b['rows'] - a['rows']) / s
end = T(b['seen']) + datetime.timedelta(seconds=(3299254 - b['rows']) / v)
o = ['one-hour reading ' + json.dumps(a), 'now ' + json.dumps(b) + ' exit_code.txt %s supervisor_live %s' % (L['exit_code.txt'], L['supervisor_live']),
     'rate %.1f rows/s over %.0f s; %.2f%% of rows; ESTIMATE end %s' % (v, s, 100 * b['rows'] / 3299254, end.strftime('%m-%d %H:%M')), 'gpu ' + r['gpu']['stdout'].strip() + ' | ' + r['gpu_apps']['stdout'].strip().replace('\n', ' ; ')]
(H / sys.argv[2]).open('x', newline='\n').write('\n'.join(o) + '\n'); print('\n'.join(o))
