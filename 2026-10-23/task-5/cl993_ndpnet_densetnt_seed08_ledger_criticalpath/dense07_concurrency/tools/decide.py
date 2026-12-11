"""Properties 4, 6 and 7: single speed S, concurrent rates R06 and R07, the 60 % rule, the disk margin, the branch.

Usage: python -B decide.py --solo A B --launch <launch07 record> --both C D [--points <other trial readings> ...]
Rates use the window-commit boundaries the reader observed (rows = prefix of whole committed windows, time = when
the reader first saw that commit). Pairing rules fixed before the run (acceptance plan):
  S:   B is a solo reading whose 06 boundary lies within 600 s before the 07 launch time; A is a solo reading whose
       06 boundary lies at least 3,600 s before B's. 07 absent in both.
  R:   C and D are 'both' readings taken after the launch; C's 07 boundary is the first or a later 07 commit;
       D's boundaries lie at least 3,600 s after C's, for each ledger separately. Both writers live at D.
  Concurrent if R06 >= 0.6 S and R07 >= 0.6 S and available bytes at D >= remaining growth of both + M; else serial.
Prints every input and constraint with observed and required values; exit 0 when the inputs satisfy the pairing
rules (whatever the branch), 1 otherwise.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--solo', nargs=2, required=True)
ap.add_argument('--launch', required=True)
ap.add_argument('--both', nargs=2, required=True)
ap.add_argument('--points', nargs='*', default=[])
a = ap.parse_args()
A, B = (rd.load(p) for p in a.solo)
C, D = (rd.load(p) for p in a.both)
launch = rd.load(a.launch)
t_launch = rd.ts(launch['time'])
ok_all = []


def need(name, observed, required, ok):
    ok_all.append(ok)
    print(f'{"PASS" if ok else "FAIL"} {name}: observed {observed} required {required}')


def bnd(j, seed):
    b = j['ledgers'][str(seed)].get('boundary')
    return (rd.ts(b['seen']), b['rows'], b['windows']) if b else None


need('A, B solo; C, D both', [A['mode'], B['mode'], C['mode'], D['mode']], ['solo', 'solo', 'both', 'both'],
     [A['mode'], B['mode'], C['mode'], D['mode']] == ['solo', 'solo', 'both', 'both'])
need('07 absent in A and B', [A['ledgers']['20261007']['runtime_exists'], B['ledgers']['20261007']['runtime_exists']],
     [False, False], not A['ledgers']['20261007']['runtime_exists'] and not B['ledgers']['20261007']['runtime_exists'])
a6, b6, c6, d6, c7, d7 = bnd(A, 20261006), bnd(B, 20261006), bnd(C, 20261006), bnd(D, 20261006), bnd(C, 20261007), bnd(D, 20261007)
need('boundaries observed (A06 B06 C06 D06 C07 D07)', [x is not None for x in (a6, b6, c6, d6, c7, d7)], 'all True',
     all(x is not None for x in (a6, b6, c6, d6, c7, d7)))
if not all(x is not None for x in (a6, b6, c6, d6, c7, d7)):
    print('RESULT INPUTS INCOMPLETE')
    raise SystemExit(1)
gap_launch = (t_launch - b6[0]).total_seconds()
need('B06 boundary before launch, within 600 s', f'{gap_launch:.1f} s', '0..600 s', 0 <= gap_launch <= 600)
gap_s = (b6[0] - a6[0]).total_seconds()
need('A06 -> B06 span', f'{gap_s:.1f} s', '>= 3600 s', gap_s >= 3600)
need('C07 boundary after launch', f'{(c7[0] - t_launch).total_seconds():.1f} s', '> 0', c7[0] > t_launch)
need('C06 boundary after launch', f'{(c6[0] - t_launch).total_seconds():.1f} s', '> 0', c6[0] > t_launch)
span6, span7 = (d6[0] - c6[0]).total_seconds(), (d7[0] - c7[0]).total_seconds()
need('C06 -> D06 span', f'{span6:.1f} s', '>= 3600 s', span6 >= 3600)
need('C07 -> D07 span', f'{span7:.1f} s', '>= 3600 s', span7 >= 3600)
l6, l7 = D['ledgers']['20261006'], D['ledgers']['20261007']
need('both supervisors live at D', [l6.get('supervisor_live'), l7.get('supervisor_live')], [True, True],
     bool(l6.get('supervisor_live')) and bool(l7.get('supervisor_live')))

S = (b6[1] - a6[1]) / gap_s
R06 = (d6[1] - c6[1]) / span6
R07 = (d7[1] - c7[1]) / span7
print(f'S   = ({b6[1]:,} - {a6[1]:,}) rows / {gap_s:.1f} s = {S:.4f} rows/s  [06 alone; windows {a6[2]}..{b6[2]}]')
print(f'R06 = ({d6[1]:,} - {c6[1]:,}) rows / {span6:.1f} s = {R06:.4f} rows/s  [windows {c6[2]}..{d6[2]}]')
print(f'R07 = ({d7[1]:,} - {c7[1]:,}) rows / {span7:.1f} s = {R07:.4f} rows/s  [windows {c7[2]}..{d7[2]}]')
r6, r7 = R06 / S, R07 / S
print(f'R06/S = {r6:.4f}; R07/S = {r7:.4f}; threshold 0.6')
early = json.loads((rd.R2 / 'diagnose_count.txt').read_text().splitlines()[-1])
print(f'context: early 06 rate {early["committed_rows"]:,} rows / {early["elapsed_seconds"]:.1f} s incl. load = '
      f'{early["committed_rows"] / early["elapsed_seconds"]:.4f} rows/s ({early["time"]})')

total = rd.total_rows()
(bpr, bpr_src), _ = rd.bytes_per_row([(l6['sqlite_bytes'], d6[1], Path(a.both[1]).name)])
points = rd.old_capacity_points() + [rd.reading_point(rd.load(p), Path(p).name) for p in list(a.solo) + list(a.points) + list(a.both)]
m, changes = rd.disk_margin(points)
grow = (total - d6[1]) * bpr + (total - d7[1]) * bpr
disk_ok = D['available_bytes'] >= grow + m
print(f'disk at D: available {D["available_bytes"]:,} B; remaining growth {grow:,.0f} B (bytes/row {bpr:.1f}, {bpr_src}); '
      f'M {m:,} B; holds {disk_ok}')
for x in (A, B, C, D):
    g = rd.gpu_state(x)
    cpu = {s: round(v['cpu']['cores'], 3) for s, v in x['ledgers'].items() if v.get('cpu')}
    print(f'reading {x["start"]}: card free {g["free"]} MiB used {g["used"]} MiB util {g["util"]} %; apps {g["apps"]}; '
          f'writer cores {cpu}; load {x["loadavg"]}; available {x["available_bytes"]:,} B')

branch = 'concurrent' if (r6 >= 0.6 and r7 >= 0.6 and disk_ok) else 'serial'
print(f'BRANCH {branch}')
t_d = max(d6[0], d7[0])
left6, left7 = total - d6[1], total - d7[1]
if branch == 'concurrent':
    end6 = d6[0] + datetime.timedelta(seconds=left6 / R06)
    rows7_at_end6 = d7[1] + R07 * (end6 - d7[0]).total_seconds()
    end7 = end6 + datetime.timedelta(seconds=max(0, total - rows7_at_end6) / S)
    print(f'estimate (concurrent): 06 ends {end6.isoformat(timespec="minutes")} at R06; 07 ends {end7.isoformat(timespec="minutes")} '
          f'(R07 until 06 ends, then S); assumes rates stay as measured')
else:
    end6 = d6[0] + datetime.timedelta(seconds=left6 / S)
    end7 = end6 + datetime.timedelta(seconds=total / S)
    print(f'estimate (serial): 06 ends {end6.isoformat(timespec="minutes")} at S once 07 is stopped; 07 restarts from zero and ends '
          f'{end7.isoformat(timespec="minutes")} at S (plus waiter poll <= 60 s and model load)')
print('RESULT', 'INPUTS OK' if all(ok_all) else f'INPUT RULES FAILED ({ok_all.count(False)})')
raise SystemExit(0 if all(ok_all) else 1)
