"""CL992: occupancy estimate of 142 GPU 1 by MTR nuPlan training, from the stored milestone file only.
usage: python -I -B estimate_mtr_nuplan_142.py <milestones.jsonl>
"""
import json, sys
from datetime import datetime, timedelta, timezone

rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8') if l.strip()]
t = {r['event']: datetime.fromisoformat(r['time']) for r in rows}
first, rec = t['progress'], t['first_receipt']
h1 = (rec - first).total_seconds() / 3600
tz = timezone(timedelta(hours=8))
print('first_progress', first.astimezone(tz).isoformat(), 'first_epoch_receipt', rec.astimezone(tz).isoformat(), 'epoch1_hours', round(h1, 3))
for n, lab in ((40, 'seed06_end'), (80, 'seed07_end_if_serial_no_gap'), (120, 'seed08_end_if_serial_no_gap')):
    print('ESTIMATE', lab, 'at epoch1 pace', (first + timedelta(hours=h1 * n)).astimezone(tz).strftime('%Y-%m-%d %H:%M'))
