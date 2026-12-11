"""Read-only, local: check line 16 of poll_006 item by item, independently of the tool's own verdict.  No SSH."""
import datetime
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
sys.path.insert(0, str(TOOLS))
import poll_c2r as P  # noqa: E402

row = json.loads((TOOLS / 'evidence/polls/poll_006.json').read_bytes())
res = row['result']
print('poll local_utc', row['local_utc'], 'exit', row['exit_code'], 'stderr', repr(row['stderr']), 'server', res['date'])
print('prefix', res['prefix'], 'equal baseline', (res['prefix']['sha256'], res['prefix']['bytes'], res['prefix']['lines']) == (P.BASE_SHA, P.BASE_SIZE, P.BASE_LINES))
print('progress', res['progress_bytes'], res['progress_line_count'], res['progress_ends_with_newline'])
print('tool judge', P.judge(res, 15)['problems'], P.judge(res, 15)['not_committed'])
line = json.loads(res['new_lines'][0])
rx = res['receipts']['0']
print('count new lines', len(res['new_lines']))
started = json.loads([l for l in (TOOLS / 'evidence/launch/attempt_01/stdout.jsonl').read_text(encoding='utf-8').splitlines() if '"driver_started"' in l][0])
log_head = started['log_heads'][[k for k in started['log_heads'] if k.endswith('.stdout.log')][0]]
launch_tag = json.loads(log_head.splitlines()[0])['run_tag']
checks = {
    'order: first of plan': line['batch_id'] == P.PLAN[0],
    'run_tag == driver_start at launch': line['run_tag'] == launch_tag == res['run_tag'],
    'receipt run_tag': rx['run_tag'] == line['run_tag'],
    'receipt sha == line': rx['sha256'] == line['receipt_sha256'],
    'token line == receipt': rx['token'] == line['token'],
    'token not old': line['token'] != P.OLD_TOKEN,
    'status COMMITTED both': rx['status'] == line['status'] == 'COMMITTED',
    'verification PASS': rx['verification_status'] == line['verification_status'] == 'PASS',
    'new task_id': rx['reserve_task_id'] == P.NEW_0003['task_id'],
    'new root': rx['mkdir_path'] == P.NEW_0003['output_root'],
    'errors null': rx['ledger_errors'] is None and rx['failure'] is None and rx['hold_error'] is None,
}
for k, v in checks.items():
    print(' ', k, v)
led = res['ledger']
print('ledger run_tokens', [(r['token'], r['task_id'], r['state'], r['actual_written_bytes'], r['reserved_bytes'], r['output_root']) for r in led['run_tokens']])
print('non_terminal', [(r['task_id'], r['state'], r['token'], r['reserved_bytes'], r['actual_written_bytes']) for r in led['non_terminal']])
print('inflight', led['inflight_unwritten_bytes'], 'autobot', led['autobot_h5'])
print('committed delta', led['autobot_h5']['committed_bytes'] - 490551922688)
print('products r2', res['products'].get('train-s02-batch-0003-autobot-full-r2'))
print('products names', {k: dict((a, b) for a, b in v).get('0.h5') for k, v in res['products'].items()})
print('old residual', res['products'].get('train-s02-batch-0003-autobot-full'))
print('driver', res['driver'], 'stderr', {k: v['bytes'] for k, v in res['driver_stderr'].items()})


def clock(t):
    base = datetime.datetime(2026, 10, 30, 18, 45, 0)
    return (base + datetime.timedelta(seconds=t / 1e9 - 1793357100)).strftime('%H:%M:%S')


log = res['driver_log']
print('log lines', log['lines'])
for l in log['non_heartbeat_tail']:
    try:
        x = json.loads(l)
    except ValueError:
        print('  (cut)', l[:120])
        continue
    print(' ', clock(x['t_ns']), x.get('event'), x.get('batch_id'), x.get('role'), x.get('returncode'), x.get('ok'), x.get('status'), x.get('future_autobot_h5_bytes'), x.get('unit'))
print('last', log['last'][:300])
print('batch_end clock', clock(line['t_ns']))
print('nvidia', res['nvidia_smi'][-560:])
