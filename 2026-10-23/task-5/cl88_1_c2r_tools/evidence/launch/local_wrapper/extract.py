"""Read-only: print the launch attempt's key rows, compactly."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
A = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\evidence\launch\attempt_01')
rows = [json.loads(l) for l in (A / 'stdout.jsonl').read_text(encoding='utf-8').splitlines()]


def cut(x, n=1500):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + ' ...[%d chars]' % len(s)


print('rows', len(rows), [r['kind'] for r in rows])
for r in rows:
    k = r['kind']
    if k in ('identity', 'server_clock', 'server_clock_end', 'free_bytes', 'product_dirs', 'commit_tokens', 'done', 'loginctl_before', 'loginctl_after', 'launch_command', 'driver_started'):
        print('---', k, cut(r, 6000))
    if k == 'memory_snapshot':
        print('---', k, cut(r, 3500))
    if k == 'process_scan':
        print('---', k, {x: (r[x] if not isinstance(r[x], (list, dict)) else cut(r[x], 300)) for x in r if x != 'kind'})
    if k == 'start_problems':
        print('---', k, cut(r, 1200))
    if k == 'ledger_status':
        print('---', k, 'keys', list(r.keys()), cut(r, 1500))
v = next(r for r in rows if r['kind'] == 'preflight_verdict')
print('--- verdict keys', list(v.keys()), 'all_pass', v['all_pass'], 'stop', v['stop_reasons'])
c = v['checks']
print('checks', len(c))
for name, val in c.items():
    print(name, cut(val, 400))
for key in v:
    if key not in ('checks', 'kind', 'all_pass', 'stop_reasons'):
        print('--- verdict.' + key, cut(v[key], 3000))
