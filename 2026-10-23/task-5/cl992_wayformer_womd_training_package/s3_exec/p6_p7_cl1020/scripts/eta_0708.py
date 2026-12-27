"""End estimates of seeds 07 and 08 from the checkpoint times in records/STATUS_0708_142_console.txt: last 12 epochs, 150 epochs in all."""
import datetime, re
from pathlib import Path
t = (Path(__file__).resolve().parents[1] / 'records/STATUS_0708_142_console.txt').read_text(encoding='utf-8')
for s in ('07', '08'):
    r = {int(e): int(u) for u, e in re.findall(r'^(\d{10}) \S*womd-s202610%s-v1/checkpoints/epoch=(\d+)-' % s, t, re.M)}
    last = max(r); pace = (r[last] - r[last - 12]) / 12
    f = lambda u: datetime.datetime.fromtimestamp(u, datetime.timezone(datetime.timedelta(hours=8))).strftime('%m-%d %H:%M')
    print('seed %s: %d of 150 checkpoints, last %s, %.0f s per epoch over the last 12, end about %s' % (s, last, f(r[last]), pace, f(r[last] + (150 - last) * pace)))
