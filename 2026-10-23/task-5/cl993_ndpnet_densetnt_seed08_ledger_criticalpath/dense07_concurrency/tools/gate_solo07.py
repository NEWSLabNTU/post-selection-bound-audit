"""Preconditions for launching the 07 ledger ALONE on 133 (serial branch; 06 already ended), from saved records only.

Written 2026-12-07 19:1x after the coordinator's instruction of 12-07 (06 exit 0 -> serial branch, solo launch; a new
check file, gate_pre.py unchanged). Differs from gate_pre.py only in the 06 rows and the disk/GPU requirements:
- 06 has ENDED: exit_code.txt "0", finished_at.txt set, supervisor not live, every window committed, no 06 writer;
- card free MiB >= 2 x the 06 writer's MiB measured while 06 ran (--ref-solo record; the 07 writer runs the same entry);
- available bytes >= a full 07 ledger (rows per seed x largest bytes/row of 06) + M (largest other-user change);
- the solo reading is at most 30 minutes old when the gate runs (PC clock).
Entry digests, windows.jsonl, 07 weight and receipt on 133, 07 paths absent, venv, numpy: as gate_pre.py.

Usage: python -B gate_solo07.py --preflight <record> --solo <solo reading> --transfer <source_transfer07.json>
       --ref-solo <a solo reading taken while 06 ran> [--points <other readings> ...] [--now <ISO time, tests only>]
Exit 0 only if every check passes.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--preflight', required=True)
ap.add_argument('--solo', required=True)
ap.add_argument('--transfer', required=True)
ap.add_argument('--ref-solo', required=True)
ap.add_argument('--points', nargs='*', default=[])
ap.add_argument('--now')
a = ap.parse_args()
pre, solo, ref = rd.load(a.preflight), rd.load(a.solo), rd.load(a.ref_solo)
transfer = json.loads(Path(a.transfer).read_text(encoding='utf-8'))
manifest = json.loads((rd.PREP / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']
launch06 = json.loads((rd.R2 / 'full_launch.txt').read_text().splitlines()[-1])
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

total = rd.total_rows()
l06 = solo['ledgers']['20261006']
check('solo reading mode', solo['mode'], 'solo')
check('06 launch identity (pid, start ticks, boot)', [l06['launch']['pid'], l06['launch']['start_ticks'], l06['launch']['boot']],
      [launch06['pid'], launch06['start_ticks'], launch06['boot']])
check('06 ended with exit 0', [l06['exit_code.txt'], l06['finished_at.txt'] is not None], ['0', True])
check('06 supervisor not live', l06.get('supervisor_live'), False)
check('06 writer absent', l06.get('writer_pid'), None)
check('06 every row committed', l06['snapshot']['rows'], total)
check('07 absent in the solo reading', [solo['ledgers']['20261007']['runtime_exists'], solo['ledgers']['20261007']['output_exists']], [False, False])
now = datetime.datetime.fromisoformat(a.now) if a.now else datetime.datetime.now().astimezone()
age = (now - rd.ts(solo['start'])).total_seconds()
check('solo reading age <= 1800 s', round(age), '<= 1800', ok=0 <= age <= 1800)

g, gref = rd.gpu_state(solo), rd.gpu_state(ref)
l06ref = ref['ledgers']['20261006']
w06 = gref['apps'].get(l06ref.get('writer_pid'))
print(f'INFO card {rd.GPU} now: total {g["total"]} MiB, free {g["free"]} MiB, used {g["used"]} MiB, util {g["util"]} %, apps {g["apps"]}')
check(f'06 writer MiB in the reference reading {Path(a.ref_solo).name}', w06 is not None, True)
need_gpu = 2 * (w06 or 0)
check(f'card free MiB >= 2 x 06 writer ({w06} MiB)', g['free'], f'>= {need_gpu}', ok=w06 is not None and g['free'] >= need_gpu)

(bpr, bpr_src), cands = rd.bytes_per_row([(l06['sqlite_bytes'], l06['snapshot']['rows'], Path(a.solo).name)])
points = rd.old_capacity_points() + [rd.reading_point(rd.load(p), Path(p).name) for p in a.points] \
    + [rd.reading_point(solo, Path(a.solo).name)]
m, changes = rd.disk_margin(points)
for c in changes:
    print(f'INFO other users net use {c["others_used"]:,} B over {c["hours"]:.2f} h ({c["from_"]} -> {c["to"]})')
grow = total * bpr
print(f'INFO rows per seed {total:,}; bytes per row {bpr:.1f} ({bpr_src}); full 07 ledger {grow:,.0f} B; margin M {m:,} B')
check('available bytes >= full 07 ledger + M', solo['available_bytes'], f'>= {grow + m:,.0f}',
      ok=solo['available_bytes'] >= grow + m)
print('RESULT', 'PASS' if all(checks) else f'FAIL ({checks.count(False)} of {len(checks)})')
raise SystemExit(0 if all(checks) else 1)
