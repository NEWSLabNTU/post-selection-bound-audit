"""Read-only, local: what the polls already on disk say, and batch timings from the kept progress copy.  No SSH."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
T5 = Path(r'D:\Codex\2026-10-23\task-5')
TOOLS = T5 / 'cl88_1_c2r_tools'
sys.path.insert(0, str(TOOLS))
import poll_c2r as P  # noqa: E402

for f in sorted((TOOLS / 'evidence/polls').glob('poll_*.json')):
    row = json.loads(f.read_bytes())
    res = row['result']
    print('=====', f.name, 'local_utc', row['local_utc'], 'exit', row.get('exit_code'), 'stderr', row.get('stderr'))
    if not res:
        print('NO RESULT', row)
        continue
    print('date', res['date'], 'driver', res['driver'], 'run_tag', res.get('run_tag'))
    print('progress bytes/lines', res['progress_bytes'], res['progress_line_count'], 'prefix', res['prefix'])
    print('judge', P.decide(row, 15)[0], {k: v for k, v in P.judge(res, 15).items() if k != 'new'})
    log = res.get('driver_log') or {}
    print('log lines', log.get('lines'))
    print('log last', (log.get('last') or '')[:900])
    for line in log.get('non_heartbeat_tail') or []:
        print('  TAIL', line[:420])
    print('stderr', {k: v['bytes'] for k, v in res['driver_stderr'].items()})
    print('products', {k: [(a, b) for a, b in v] for k, v in res['products'].items() if k.endswith('-r2')})
    print('product names', list(res['products']))
    led = res['ledger']
    print('ledger ok', led.get('ok'), 'inflight', led.get('inflight_unwritten_bytes'), 'autobot', led.get('autobot_h5'))
    print('non_terminal', [(r['task_id'], r['state'], r['token'], r['reserved_bytes'], r['actual_written_bytes']) for r in led.get('non_terminal') or []])
    m = res['memory']
    print('meminfo', m.get('meminfo'))
    print('user_psi', m.get('user_service_memory_pressure'))
    print('host_psi', m.get('host_memory_pressure'))
    print('oomctl', [l.strip() for l in (m.get('oomctl') or []) if isinstance(l, str)][:18] if isinstance(m.get('oomctl'), list) else m.get('oomctl'))
    print('nvidia tail', res['nvidia_smi'][-650:])

print('===== timings from the kept progress copy (v4 stage C)')
rows = [json.loads(l) for l in (T5 / 'cl75_driver_v4/stage_c/evidence/receipt_reads/progress.jsonl.server').read_text(encoding='utf-8').splitlines() if l.strip()]
prev = None
for r in rows:
    gap = (r['t_ns'] - prev) / 1e9 if prev else None
    prev = r['t_ns']
    print('%-22s %-20s rec=%-6s W=%-8s E=%-8s V=%-8s gap_s=%s bytes=%s' % (r.get('batch_id'), r.get('status'), r.get('records'), r.get('write_shell_seconds'), r.get('expect_shell_seconds'), r.get('verify_shell_seconds'), None if gap is None else round(gap, 1), r.get('committed_bytes')))
