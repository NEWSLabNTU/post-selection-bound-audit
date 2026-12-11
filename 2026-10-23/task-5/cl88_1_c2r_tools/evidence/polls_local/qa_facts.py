"""Read-only, local: facts for the read-only question.  No SSH, no writes outside stdout."""
import glob
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
T5 = Path(r'D:\Codex\2026-10-23\task-5')
TOOLS = T5 / 'cl88_1_c2r_tools'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


print('--- local copies against the config-bound SHAs')
cfg = json.loads((TOOLS / 'config/SERIAL_CONFIG_C2R_v4_1_B.json').read_bytes())
print('shared_budget', sha(T5 / 'cl61_h5_contract/stage0/code/shared_budget.py') == cfg['code_sha256']['shared_budget.py'])
print('d_parent', sha(T5 / 'cl61_h5_contract/stage0/code/d_parent.py') == cfg['code_sha256']['d_parent.py'])
print('serial_driver', sha(T5 / 'cl83_driver_v4_1/serial_driver.py') == cfg['code_sha256']['serial_driver.py'])
led = T5 / 'task_D_v0_22_server_isolated_integration/upstream/task_C_v1_2/code/cross_stage_ledger.py'
print('cross_stage_ledger', sha(led) == cfg['cross_stage_ledger_sha256'])

print('--- plan entries')
for e in cfg['sequence']:
    if e['batch_id'] in cfg['execution_list']:
        print(e['batch_id'], {k: e.get(k) for k in ('task_id', 'output_root', 'scenario_root', 'scene_manifest', 'dataset_mapping', 'kind', 'reservation_targets')})
        for k, v in e.items():
            if isinstance(v, str) and v.startswith('/') and not v.startswith('/mnt/disk1'):
                print('   NOT under /mnt/disk1:', k, v)
paths = set()


def walk(x):
    if isinstance(x, dict):
        for v in x.values():
            walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)
    elif isinstance(x, str) and x.startswith('/'):
        paths.add(x)


walk(cfg)
print('config absolute paths', len(paths), 'not under /mnt/disk1:', sorted(p for p in paths if not p.startswith('/mnt/disk1')))

print('--- timings: every batch_end row found in the kept polls')
seen = {}
for f in sorted(glob.glob(str(T5 / 'cl75_driver_v4/stage_c/evidence/polls/poll_*.json'))) + sorted(glob.glob(str(T5 / 'cl83_4_c2_tools/evidence/polls/poll_*.json'))):
    try:
        row = json.loads(Path(f).read_bytes())
    except ValueError:
        continue
    res = row.get('result') or {}
    for key in ('new_lines', 'progress_tail', 'progress_lines', 'lines'):
        for line in (res.get(key) or []):
            try:
                r = json.loads(line) if isinstance(line, str) else line
            except ValueError:
                continue
            if isinstance(r, dict) and r.get('kind') == 'batch_end':
                seen[r['batch_id']] = r
prev = None
for b, r in sorted(seen.items(), key=lambda kv: kv[1]['t_ns']):
    print('%-22s %-20s rec=%-6s W=%-8s E=%-8s V=%-8s h5=%-12s t_ns=%d' % (b, r.get('status'), r.get('records'), r.get('write_shell_seconds'), r.get('expect_shell_seconds'), r.get('verify_shell_seconds'), r.get('h5_bytes'), r['t_ns']))

print('--- local progress copies')
for f in glob.glob(str(T5 / '**/progress.jsonl*'), recursive=True)[:10]:
    print(f, Path(f).stat().st_size)

print('--- launch payload targets')
p = json.loads((TOOLS / 'evidence/launch/attempt_01/PAYLOAD.json').read_bytes())
print('target_roots', p.get('target_roots'))
print('watch_names', p.get('watch_names'))
print('isolation_root', p.get('isolation_root'))

print('--- polls so far')
for f in sorted((TOOLS / 'evidence/polls').glob('poll_*.json')):
    print(f.name, f.stat().st_size)
