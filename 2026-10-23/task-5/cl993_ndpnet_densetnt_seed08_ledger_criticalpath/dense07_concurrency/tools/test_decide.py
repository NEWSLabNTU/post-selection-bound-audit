"""Must-pass and must-fail cases of decide.py on synthetic readings (each failing case changes one field).

Base case: S = 20.0 rows/s, R06 = 13.0 (0.65 S), R07 = 14.0 (0.70 S), ample disk -> concurrent, inputs OK.
  R07 = 11.9 rows/s (0.595 S)                 -> serial, inputs OK
  available bytes at D = 100e9 (below need)   -> serial, inputs OK
  B boundary 601 s before the launch          -> input rules fail (exit 1)
  C06 -> D06 span 3,599 s                     -> input rules fail (exit 1)
Usage: python -B test_decide.py <scratch folder (created, must not exist)>
"""
import copy
import datetime
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
work = Path(sys.argv[1])
work.mkdir(exist_ok=False)
T0 = datetime.datetime(2026, 12, 7, 19, 0, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=8)))
GPU = 'GPU-d009f623-6933-aef3-659f-46d609b322b8'


def iso(sec):
    return (T0 + datetime.timedelta(seconds=sec)).isoformat()


def reading(mode, start, b06, b07=None, avail=160_000_000_000):
    led = {'20261006': dict(supervisor_live=True, sqlite_bytes=b06[1] * 8800, runtime_exists=True, output_exists=True,
                            boundary=dict(seen=iso(b06[0]), rows=b06[1], windows=b06[2]), cpu=dict(cores=1.0)),
           '20261007': dict(runtime_exists=b07 is not None, output_exists=b07 is not None)}
    if b07:
        led['20261007'].update(supervisor_live=True, sqlite_bytes=b07[1] * 8800,
                               boundary=dict(seen=iso(b07[0]), rows=b07[1], windows=b07[2]), cpu=dict(cores=1.0))
    return dict(mode=mode, start=iso(start), available_bytes=avail, loadavg='2.0 2.0 2.0 3/900 1',
                gpu=dict(stdout=f'{GPU}, 32607, 4227, 28380, 90\n'),
                gpu_apps=dict(stdout=f'{GPU}, 631116, 828\n{GPU}, 3314439, 26206\n'), ledgers=led)


base = dict(
    A=reading('solo', 0, (10, 2_000_000, 3000)),
    B=reading('solo', 3600, (3610, 2_000_000 + 20 * 3600, 3100)),
    launch=dict(time=iso(3610 + 300)),
    C=reading('both', 3950, (3960, 2_100_000, 3150), (3970, 962, 1)),
    D=reading('both', 7600, (3960 + 3601, 2_100_000 + 13 * 3601, 3200), (3970 + 3601, 962 + 14 * 3601, 60)),
)


def write(case, recs):
    d = work / case
    d.mkdir()
    paths = {}
    for k, v in recs.items():
        p = d / f'{k}.txt'
        p.write_text(f'PC_START synthetic\n--- remote output ---\n{json.dumps(v)}\n--- end ---\n', encoding='utf-8')
        paths[k] = str(p)
    return paths


def run(case, recs, want_exit, want_branch):
    p = write(case, recs)
    r = subprocess.run([sys.executable, '-B', str(HERE / 'decide.py'), '--solo', p['A'], p['B'], '--launch', p['launch'],
                        '--both', p['C'], p['D']], capture_output=True, text=True)
    (work / case / 'decide_output.txt').write_text(r.stdout + r.stderr, encoding='utf-8')
    branch = [x.split()[1] for x in r.stdout.splitlines() if x.startswith('BRANCH ')]
    branch = branch[0] if branch else None
    good = r.returncode == want_exit and branch == want_branch
    print(f'{"AS EXPECTED" if good else "UNEXPECTED"}: {case}: exit {r.returncode} (expected {want_exit}), '
          f'branch {branch} (expected {want_branch})')
    return good


res = [run('base_concurrent', base, 0, 'concurrent')]
c = copy.deepcopy(base)
c['D']['ledgers']['20261007']['boundary']['rows'] = 962 + int(11.9 * 3601)
res.append(run('r07_below_0.6', c, 0, 'serial'))
c = copy.deepcopy(base)
c['D']['available_bytes'] = 100_000_000_000
res.append(run('disk_short_at_D', c, 0, 'serial'))
c = copy.deepcopy(base)
c['B']['ledgers']['20261006']['boundary']['seen'] = iso(3910 - 601)
c['A']['ledgers']['20261006']['boundary']['seen'] = iso(3910 - 601 - 3600)
res.append(run('B_601s_before_launch', c, 1, 'concurrent'))
c = copy.deepcopy(base)
c['D']['ledgers']['20261006']['boundary']['seen'] = iso(3960 + 3599)
res.append(run('C06_D06_span_3599s', c, 1, 'concurrent'))
print('RESULT', 'PASS' if all(res) else 'FAIL')
raise SystemExit(0 if all(res) else 1)
