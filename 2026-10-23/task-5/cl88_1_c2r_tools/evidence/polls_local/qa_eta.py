"""Read-only, local: the latest polls on disk, for an ETA.  No SSH."""
import datetime
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
sys.path.insert(0, str(TOOLS))
import poll_c2r as P  # noqa: E402

print('local now', datetime.datetime.now().isoformat(timespec='seconds'))
for f in sorted((TOOLS / 'evidence/polls').glob('poll_*.json')):
    row = json.loads(f.read_bytes())
    res = row['result']
    if not res:
        print(f.name, 'local_utc', row['local_utc'], 'NO RESULT exit', row.get('exit_code'), row.get('error'), row.get('stderr'))
        continue
    j = P.judge(res, 15)
    log = res.get('driver_log') or {}
    roles = []
    for line in log.get('non_heartbeat_tail') or []:
        try:
            x = json.loads(line)
        except ValueError:
            continue
        if x.get('event') in ('shell_start', 'shell_end', 'exit_proof', 'batch_start', 'batch_end', 'driver_stop', 'driver_end'):
            roles.append((x.get('event'), x.get('batch_id'), x.get('role'), x.get('returncode'), x.get('t_ns'), x.get('status')))
    print('=====', f.name, 'local_utc', row['local_utc'], 'exit', row.get('exit_code'), 'server', res['date'])
    print('driver', res['driver'], 'lines', res['progress_line_count'], 'problems', j['problems'], 'not_committed', j['not_committed'])
    for n in j['new']:
        print('  NEW', {k: n.get(k) for k in ('batch_id', 'status', 'status_label', 'records', 'committed_bytes', 'write_shell_seconds', 'expect_shell_seconds', 'verify_shell_seconds', 't_ns', 'token', 'receipt_sha256')})
    print('events', roles)
    print('products', {k: dict((a, b) for a, b in v).get('0.h5') for k, v in res['products'].items()}, 'n_files', {k: len(v) for k, v in res['products'].items()})
    print('non_terminal', [(r['task_id'], r['state'], r['actual_written_bytes']) for r in (res['ledger'].get('non_terminal') or [])], 'committed', (res['ledger'].get('autobot_h5') or {}).get('committed_bytes'))
    m = res['memory']
    print('meminfo', m.get('meminfo'), 'user_psi', (m.get('user_service_memory_pressure') or '').splitlines()[:1], 'host_psi', (m.get('host_memory_pressure') or '').splitlines()[:1])
    print('log last', (log.get('last') or '')[:260])
