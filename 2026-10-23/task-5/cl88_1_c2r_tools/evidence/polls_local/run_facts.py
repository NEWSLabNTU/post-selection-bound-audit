"""Read-only, local: every fact the run report states about the polls.  No SSH."""
import datetime
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
polls = sorted((TOOLS / 'evidence/polls').glob('poll_*.json'))
prev = None
print('--- every poll')
for f in polls:
    row = json.loads(f.read_bytes())
    res = row['result'] or {}
    t = datetime.datetime.fromisoformat(row['local_utc'])
    gap = (t - prev).total_seconds() if prev else None
    prev = t
    m = res.get('memory') or {}
    oom = [l.strip() for l in m.get('oomctl') or []]
    cur = next((l for l in oom if l.startswith('Current Memory Usage')), None)
    used = next((l for l in oom if l.startswith('Memory: Used')), None)
    pres = next((l for l in oom if l.startswith('Pressure')), None)
    print(f.name, (t + datetime.timedelta(hours=8)).strftime('%H:%M:%S'), 'gap', gap, 'exit', row.get('exit_code'), 'server', res.get('date'), 'alive', (res.get('driver') or {}).get('alive'), 'state', (res.get('driver') or {}).get('state'), 'lines', res.get('progress_line_count'), 'stderr', {k[-11:]: v['bytes'] for k, v in (res.get('driver_stderr') or {}).items()})
    print('    ', used, '|', cur, '|', pres, '|', (m.get('meminfo') or {}).get('MemAvailable'), 'swapfree', (m.get('meminfo') or {}).get('SwapFree'))
    print('     old0003', res['products'].get('train-s02-batch-0003-autobot-full'), 'dev', sum(b for _, b in res['products'].get('dev-v1-autobot-full')), len(res['products'].get('dev-v1-autobot-full')))
last = json.loads(polls[-1].read_bytes())['result']
print('--- last poll ledger run_tokens')
for r in last['ledger']['run_tokens']:
    print(r)
print('autobot', last['ledger']['autobot_h5'], 'inflight', last['ledger']['inflight_unwritten_bytes'], 'non_terminal', [(r['task_id'], r['state']) for r in last['ledger']['non_terminal']])
print('--- 0001 listing', last['products'].get('train-s02-batch-0001-autobot-full'))
print('--- control listing', last['control_listing'])
print('--- raw log tail')
for l in last['driver_log']['non_heartbeat_tail'][-9:]:
    print(l[:900])
print('--- driver_log meta', last['driver_log']['name'], last['driver_log']['lines'])
print('--- raw new lines 18,19')
for l in last['new_lines'][2:]:
    print(l)
print('--- nvidia head')
print(last['nvidia_smi'][:900])
print('--- launch evidence unchanged?')
import hashlib
for n, want in {'stdout.jsonl': '42fdccb4ec47b4efc02136b5d4f728c2a0f3f0cd4c9b748dae35c4de8baeabe0', 'attempt.json': '5b1ab5283c108f662d5cee72d03f0969c16d5f2c01b91f4052bc7c397b57773a', 'SSH_EXIT.json': '92ec951f56cc36644a0bea3f1aaba2e61bac6455d883e11e10006390c75069bc'}.items():
    print(n, hashlib.sha256((TOOLS / 'evidence/launch/attempt_01' / n).read_bytes()).hexdigest() == want)
print('--- poll file sha')
for f in polls:
    print(f.stat().st_size, hashlib.sha256(f.read_bytes()).hexdigest(), f.name)
