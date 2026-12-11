"""End-time estimates for DenseTNT 20261007 training from a progress118_07 record (no server access).

Usage: python -B eta118_07.py <record name in records/>
Basis: the training log gains one JSON line per finished epoch and last.pt is rewritten at the same moment, so the
log mtime is the end of the last finished epoch. Remaining epochs x (mean of all / mean of last 3 / fastest and
slowest of the last 4 epochs). Estimates only: they assume the measured epoch times hold and add nothing for any
work after epoch 30 (receipt writing).
"""
import datetime
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE.parent / 'records' / sys.argv[1]).read_text(encoding='utf-8')
line = next(x for x in text.splitlines() if x.startswith('PROGRESS '))
p = json.loads(line[len('PROGRESS '):])
ep = p['log']['epochs']
secs = [float(e['seconds']) for e in ep]
end_last = datetime.datetime.fromisoformat(p['log']['mtime'])
now = datetime.datetime.fromisoformat(p['server_time'])
left = 30 - len(ep)
print(f'epochs done {len(ep)}/30; epoch {len(ep)} ended {end_last.isoformat(timespec="seconds")} (log mtime, '
      f'last.pt mtime {p["last_pt"]["mtime"][:19]}); server now {now.isoformat(timespec="seconds")}; '
      f'epoch {len(ep) + 1} running for {(now - end_last).total_seconds() / 60:.0f} min')
print('last 4 epochs (s): ' + ', '.join(f'{s:.0f}' for s in secs[-4:]))
for lab, m in (('mean_all', sum(secs) / len(secs)), ('mean_last3', sum(secs[-3:]) / 3),
               ('fastest_last4', min(secs[-4:])), ('slowest_last4', max(secs[-4:]))):
    end = end_last + datetime.timedelta(seconds=left * m)
    print(f'{lab}: {m:.0f} s/epoch x {left} = {left * m / 3600:.2f} h -> end ~{end.isoformat(timespec="minutes")}')
print(f'total so far {sum(secs) / 3600:.2f} h over {len(ep)} epochs')
