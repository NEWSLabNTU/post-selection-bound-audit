"""Property 3 (preconditions) for the 07 launch, from saved records only. Prints observed and expected per check.

Usage: python -B gate_pre.py --preflight <record> --solo <record of the last solo reading> --transfer <source_transfer07.json>
       [--points <earlier trial reading records> ...]
Exit 0 only if every check passes. The launch must follow within 10 minutes of the solo reading (decide.py checks).
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--preflight', required=True)
ap.add_argument('--solo', required=True)
ap.add_argument('--transfer', required=True)
ap.add_argument('--points', nargs='*', default=[])
a = ap.parse_args()
pre, solo = rd.load(a.preflight), rd.load(a.solo)
transfer = json.loads(Path(a.transfer).read_text(encoding='utf-8'))
manifest = json.loads((rd.PREP / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']
launch06 = json.loads((rd.R2 / 'full_launch.txt').read_text().splitlines()[-1])
w06_cmd = json.loads((rd.R2 / 'progress_20261207.txt').read_text().splitlines()[-1])['writer_cmdline'].split()
checks = []


def check(name, observed, expected, ok=None):
    ok = (observed == expected) if ok is None else ok
    checks.append(ok)
    print(f'{"PASS" if ok else "FAIL"} {name}: observed {observed!r} expected {expected!r}')


for k, v in manifest.items():
    if k.startswith('entry/'):
        name = k.split('/', 1)[1]
        check(f'entry digest {name}', (pre['entry'].get(name) or {}).get('sha256'), v)
check('windows.jsonl digest', pre['windows_jsonl']['sha256'], rd.WINDOWS_SHA)
weight = [r for r in transfer if r['name'] == 'last.pt'][0]
receipt = [r for r in transfer if r['name'] == 'formal_20261007.complete.json'][0]
check('07 weight on 133 (bytes, sha256)', pre['checkpoint_07'] and [pre['checkpoint_07']['bytes'], pre['checkpoint_07']['sha256']],
      [weight['bytes'], weight['sha256']])
check('07 receipt on 133 sha256', pre['receipt_07'] and pre['receipt_07']['sha256'], receipt['sha256'])
check('07 receipt names the weight', pre['receipt_07_json'] and pre['receipt_07_json']['checkpoint_sha256'], weight['sha256'])
for key in ('output_07_exists', 'runtime_07_exists', 'trial_07_exists', 'waiter_07_exists'):
    check(key, pre[key], False)
check('venv python exists', pre['venv_python_exists'], True)
check('numpy target version', pre['numpy_target_version_line'] and any('1.26.4' in x for x in pre['numpy_target_version_line']), True)

l06 = solo['ledgers']['20261006']
check('solo reading mode', solo['mode'], 'solo')
check('06 supervisor live (pid, start ticks, boot)', [l06.get('supervisor_live'), l06['launch']['pid'], l06['launch']['start_ticks'], solo['boot']],
      [True, launch06['pid'], launch06['start_ticks'], launch06['boot']])
check('06 writer command line', l06.get('writer_cmdline'), w06_cmd)
check('06 not finished', [l06['exit_code.txt'], l06['finished_at.txt']], [None, None])
check('07 absent in the solo reading', [solo['ledgers']['20261007']['runtime_exists'], solo['ledgers']['20261007']['output_exists']], [False, False])

g = rd.gpu_state(solo)
w06 = g['apps'].get(l06.get('writer_pid'))
print(f'INFO card {rd.GPU}: total {g["total"]} MiB, free {g["free"]} MiB, used {g["used"]} MiB, util {g["util"]} %, apps {g["apps"]}')
check('06 writer on the card (MiB)', w06 is not None, True)
need_gpu = 2 * (w06 or 0)
check(f'card free MiB >= 2 x 06 writer ({w06} MiB)', g['free'], f'>= {need_gpu}', ok=w06 is not None and g['free'] >= need_gpu)

total = rd.total_rows()
s06 = l06['snapshot']
(bpr, bpr_src), cands = rd.bytes_per_row([(l06['sqlite_bytes'], s06['rows'], Path(a.solo).name)])
points = rd.old_capacity_points() + [rd.reading_point(rd.load(p), Path(p).name) for p in a.points] \
    + [rd.reading_point(solo, Path(a.solo).name)]
m, changes = rd.disk_margin(points)
for c in changes:
    print(f'INFO other users net use {c["others_used"]:,} B over {c["hours"]:.2f} h ({c["from_"]} -> {c["to"]})')
grow = (total - s06['rows']) * bpr + total * bpr
print(f'INFO rows per seed {total:,}; 06 committed {s06["rows"]:,}; bytes per row {bpr:.1f} ({bpr_src}); '
      f'remaining growth of both {grow:,.0f} B; margin M {m:,} B')
check('available bytes >= remaining growth of both + M', solo['available_bytes'], f'>= {grow + m:,.0f}',
      ok=solo['available_bytes'] >= grow + m)
print('RESULT', 'PASS' if all(checks) else f'FAIL ({checks.count(False)} of {len(checks)})')
raise SystemExit(0 if all(checks) else 1)
