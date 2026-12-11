"""Read-only: launch vs preflight attempt_01, timings, scan and memory facts for the start report."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
E = Path(r'D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\evidence')


def load(mode):
    return [json.loads(l) for l in (E / mode / 'attempt_01/stdout.jsonl').read_text(encoding='utf-8').splitlines()]


def one(rows, kind):
    return next(r for r in rows if r['kind'] == kind)


L, P = load('launch'), load('preflight')
vl, vp = one(L, 'preflight_verdict'), one(P, 'preflight_verdict')
print('names equal', sorted(vl['checks']) == sorted(vp['checks']), 'ok count', sum(1 for v in vl['checks'].values() if v.get('ok')), 'of', len(vl['checks']))


def strip(x):
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items() if k not in ('t_ns',)}
    if isinstance(x, list):
        return [strip(i) for i in x]
    return x


diff = [k for k in vl['checks'] if strip(vl['checks'][k]) != strip(vp['checks'][k])]
print('checks that differ from preflight', diff)
for k in diff:
    print(' ', k, 'launch', json.dumps(vl['checks'][k], ensure_ascii=False)[:500])
    print(' ', k, 'prefl.', json.dumps(vp['checks'][k], ensure_ascii=False)[:500])
print('--- event times (s since first row)')
t0 = L[0].get('t_ns') or L[1]['t_ns']
prev = t0
for r in L:
    t = r.get('t_ns')
    if t:
        print('%-22s +%8.1f  (step %8.1f)' % (r['kind'], (t - t0) / 1e9, (t - prev) / 1e9))
        prev = t
print('--- scans')
for r in [x for x in L if x['kind'] == 'process_scan']:
    print(r['label'], 'ok', r['ok'], 'stop', r['stop_reasons'], 'refs', r['references'], 'proj', r['project_processes'], 'unreadable_same', r['unreadable_same_account'],
          'blind', len(r['blind_spots_other_users']), 'unrelated_same', len(r['unrelated_same_account']), 'other_users_count', r['unrelated_other_users_count'], 'exited', len(r['exited_during_scan']),
          'daemons', [(d.get('pid'), d.get('start_ticks')) for d in r['ledger_daemons']], 'conf', r['own_session_confirmation'])
print('--- ledger')
st = one(L, 'ledger_status')['status']
print({k: (v if not isinstance(v, (list, dict)) else '...') for k, v in st.items()})
print('stages autobot_h5', st.get('stages', {}).get('autobot_h5'))
print('non-terminal', [(r['task_id'], r['state'], r['token']) for r in st['reservations'] if r['state'] in ('ACTIVE', 'HELD')])
print('count', len(st['reservations']))
print('new identity in ledger', [r for r in st['reservations'] if r['task_id'].startswith('cl88')])
print('--- isolation')
iso = one(L, 'isolation_ledgers')
print({k: (v if not isinstance(v, (list, dict)) else '...') for k, v in iso.items()})
print('--- nvidia_smi')
print(one(L, 'nvidia_smi').get('stdout', '')[-1800:])
print('--- gates')
g = vl['four_gate_dry_run']
print(json.dumps({k: g[k] for k in ('external', 'future_after_next', 'next_batch') if k in g}, ensure_ascii=False))
print('A', g['A_driver']['passed'], g['A_driver']['readings'])
print('B', g['B_including_next']['passed'], g['B_including_next']['readings'])
print('remaining keys', [k for k in g if k not in ('A_driver', 'B_including_next')])
print('--- start_problems')
sp = one(L, 'start_problems')
print({k: (v if not isinstance(v, (list, dict)) else '...') for k, v in sp.items()}, 'problems', sp.get('problems'))
print('--- ruling / driver_read')
print(json.dumps(vl['checks']['driver_read_record_and_three_sources'], ensure_ascii=False))
print('--- attempt')
print((E / 'launch/attempt_01/attempt.json').read_text(encoding='utf-8'))
print((E / 'launch/attempt_01/stdin.sha256').read_text(encoding='utf-8'))
