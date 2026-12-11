"""nuPlan training finish estimates for NDPNet and DenseTNT under two host assumptions (estimates only).
Usage: python -B nuplan_schedule.py
Per-seed hours: NDPNet 96.7 x 1.4509, DenseTNT 51.0-65.0 x 1.4509 (outputs/SCHEDULE.txt).
Case 1 (118 only): both cards free at 12-13 17:06 (latest option-B finish); one model per card, seeds serial.
Case 2 (another host with two free cards): adapters ready 12-11 00:00 (assumed: 3-5 days of adapter work
from 12-07); one model per card, seeds serial; four cards would run two seeds of each model in parallel.
"""
import datetime as dt

scale = 705832 / 486484
ndp = 96.7 * scale
dense = (51.0 * scale, 65.0 * scale)
f = lambda t: t.strftime('%m-%d %H:%M')
for name, start in (('118 only, from 12-13 17:06', dt.datetime(2026, 12, 13, 17, 6)),
                    ('extra host, from 12-11 00:00', dt.datetime(2026, 12, 11, 0, 0))):
    print(name)
    for k in (1, 2, 3):
        n_end = start + dt.timedelta(hours=k * ndp)
        d_end = (start + dt.timedelta(hours=k * dense[0]), start + dt.timedelta(hours=k * dense[1]))
        print(f'  {k} seed(s) serial: NDPNet ~{f(n_end)}; DenseTNT ~{f(d_end[0])} to {f(d_end[1])}')
