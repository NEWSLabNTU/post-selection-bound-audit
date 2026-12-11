"""Which basis gives which DenseTNT 07 ledger rate on 133, from saved records only (no server access).

Usage: python -B rate133_07_bases.py <launch record> <first reading> <latest reading>
Launch time: the 'launch' field of the 20261007 ledger in the latest reading (written by launch07.sh), checked
against the launch record. Points: first reading's snapshot and boundary; latest reading's snapshot and boundary.
Prints rows / seconds for: launch -> each latest point (rows counted from zero, start-up included) and
first point -> latest point (start-up excluded).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

SEED = '20261007'
launch_text = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
a, b = rd.load(sys.argv[2]), rd.load(sys.argv[3])
launch = b['ledgers'][SEED]['launch']
assert str(launch['pid']) in launch_text, 'launch pid not in the launch record'
t_launch = rd.ts(launch['time'])
print('launch', t_launch.isoformat(timespec='seconds'), 'pid', launch['pid'])


def pts(j):
    out = []
    for k in ('snapshot', 'boundary'):
        p = j['ledgers'][SEED].get(k)
        if p and p.get('rows') is not None:
            out.append((k, rd.ts(p.get('seen') or p.get('time')), int(p['rows'])))
    return out


for k, t, r in pts(b):
    s = (t - t_launch).total_seconds()
    print(f'launch -> latest {k} {t:%H:%M:%S}: {r:,} rows / {s:.0f} s = {r / s:.2f} rows/s')
for k0, t0, r0 in pts(a):
    for k1, t1, r1 in pts(b):
        s = (t1 - t0).total_seconds()
        print(f'first {k0} {t0:%H:%M:%S} -> latest {k1} {t1:%H:%M:%S}: {r1 - r0:,} rows / {s:.0f} s = '
              f'{(r1 - r0) / s:.2f} rows/s')
