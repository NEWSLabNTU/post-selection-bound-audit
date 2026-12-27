"""Estimate of the 118 seed-08 training end from the observer log: last.pt mtime (end of the last epoch) + (30 - epoch) x its seconds."""
import datetime, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / 'observe08_r2_20261213_01.log').read_text(encoding='utf-8')
e = re.search(r'^EPOCH \{"seed": 20261008, "epoch": (\d+), "seconds": ([0-9.]+),', t, re.M)
m = re.search(r'^LAST_PT .* (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\.\d+ \+0800 \S*last\.pt', t, re.M)
end = datetime.datetime.fromisoformat(m.group(1)) + datetime.timedelta(seconds=(30 - int(e.group(1))) * float(e.group(2)))
s = 'epoch %s done at %s, %s s; ESTIMATE training end %s +08:00\n' % (e.group(1), m.group(1), e.group(2)[:6], end.strftime('%Y-%m-%d %H:%M'))
(H / sys.argv[1]).open('x', newline='\n').write(s); print(s, end='')
