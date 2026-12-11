"""Read-only, local: check one saved poll, line by line, independently of the tool's own verdict.  argv: <n> <baseline>.  No SSH."""
import datetime
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools')
sys.path.insert(0, str(TOOLS))
import poll_c2r as P  # noqa: E402

n, baseline = int(sys.argv[1]), int(sys.argv[2])
row = json.loads((TOOLS / ('evidence/polls/poll_%03d.json' % n)).read_bytes())
res = row['result']
print('poll', n, 'local_utc', row['local_utc'], 'exit', row.get('exit_code'), 'stderr', repr(row.get('stderr')), 'error', row.get('error'))
if not res:
    sys.exit('NO RESULT')
print('server', res['date'], 'driver', res['driver'], 'run_tag', res.get('run_tag'))
print('prefix equal baseline', (res['prefix']['sha256'], res['prefix']['bytes'], res['prefix']['lines']) == (P.BASE_SHA, P.BASE_SIZE, P.BASE_LINES), res['prefix']['sha256'])
print('progress', res['progress_bytes'], res['progress_line_count'], res['progress_ends_with_newline'])
j = P.judge(res, baseline)
print('tool judge problems', j['problems'], 'not_committed', j['not_committed'], 'tool decide stop', P.decide(row, baseline)[0], P.decide(row, baseline)[1].get('stop'))
led = res['ledger']
by_token = {r['token']: r for r in led.get('run_tokens') or []}
for i, text in enumerate(res['new_lines']):
    line = json.loads(text)
    rx = res['receipts'][str(i)]
    print('--- line', 16 + i, {k: line.get(k) for k in ('batch_id', 'status', 'status_label', 'verification_status', 'records', 'A_count', 'S_count', 'class_I_count', 'committed_bytes', 'h5_bytes', 'write_shell_seconds', 'expect_shell_seconds', 'verify_shell_seconds', 'token', 'receipt_sha256', 'manifest_sha256', 'tree_state_sha256', 'failure')})
    print('   checks', {'order': line['batch_id'] == P.PLAN[i], 'run_tag': line['run_tag'] == res['run_tag'] == rx['run_tag'], 'sha': rx['sha256'] == line['receipt_sha256'],
                        'token': rx['token'] == line['token'], 'status': rx['status'] == line['status'], 'ledger': (by_token.get(line['token']) or {}).get('state'),
                        'ledger_bytes_eq': (by_token.get(line['token']) or {}).get('actual_written_bytes') == line.get('committed_bytes')})
    print('   receipt', {k: rx.get(k) for k in ('reserve_task_id', 'mkdir_path', 'ledger_errors', 'failure', 'hold_error', 'ledger_state')})
    for role, m in (rx.get('measured') or {}).items():
        ru = m.get('worker_rusage') or {}
        print('   ', role, 'peak', m.get('memory.peak'), 'exit', m.get('worker_exit'), 'shell_s', m.get('shell_seconds'), 'inblock', ru.get('ru_inblock'), 'oublock', ru.get('ru_oublock'), 'minflt', ru.get('ru_minflt'), 'stime', ru.get('ru_stime_s'), 'utime', ru.get('ru_utime_s'))
print('non_terminal', [(r['task_id'], r['state'], r['token'], r['reserved_bytes'], r['actual_written_bytes']) for r in led.get('non_terminal') or []])
print('inflight', led.get('inflight_unwritten_bytes'), 'autobot', led.get('autobot_h5'))
print('products', {k: (dict((a, b) for a, b in v).get('0.h5'), len(v)) for k, v in res['products'].items()})
print('driver stderr', {k: v['bytes'] for k, v in res['driver_stderr'].items()})


def clock(t):
    base = datetime.datetime(2026, 10, 30, 18, 45, 0)
    return (base + datetime.timedelta(seconds=t / 1e9 - 1793357100)).strftime('%m-%d %H:%M:%S')


log = res.get('driver_log') or {}
print('log lines', log.get('lines'))
for l in log.get('non_heartbeat_tail') or []:
    try:
        x = json.loads(l)
    except ValueError:
        continue
    print(' ', clock(x['t_ns']), x.get('event'), x.get('batch_id'), x.get('role'), x.get('returncode'), x.get('ok'), x.get('status'), x.get('unit'))
print('last', (log.get('last') or '')[:280])
m = res['memory']
print('meminfo', m.get('meminfo'))
print('user_psi', m.get('user_service_memory_pressure'))
print('host_psi', m.get('host_memory_pressure'))
print('oomctl', [l.strip() for l in m.get('oomctl') or []][5:6], [l.strip() for l in m.get('oomctl') or []][11:12], [l.strip() for l in m.get('oomctl') or []][15:17])
print('nvidia', res['nvidia_smi'][-430:])
