"""Own tool (research 11, 2026-12-25): turn the ADMIN *_ns lines of a saved read of the deepen run into Taipei times
and durations.  Prints one line per stamp.  usage: python -I -B admin_times_01.py <saved read>"""
import datetime
import re
import sys

TZ = datetime.timezone(datetime.timedelta(hours=8))
text = open(sys.argv[1], encoding='utf-8').read().replace('\r', '')
st = {k: int(v) for k, v in re.findall(r'^ADMIN (\S+_ns) (\d+)$', text, re.M)}
t0 = st.get('start_ns')
for k in sorted(st, key=st.get):
    t = datetime.datetime.fromtimestamp(st[k] / 1e9, TZ)
    print('%-28s %s  +%.1f min' % (k, t.strftime('%Y-%m-%d %H:%M:%S'), (st[k] - t0) / 6e10 if t0 else float('nan')))
