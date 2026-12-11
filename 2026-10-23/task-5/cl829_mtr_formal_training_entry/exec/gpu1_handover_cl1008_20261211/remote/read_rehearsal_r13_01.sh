nvidia-smi
set -u
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008
PY="/usr/bin/python3 -I -S -B"
RH=$W/rehearsal_01
date +%Y-%m-%dT%H:%M:%S%:z
summ() {  # $1 case
  $PY - "$RH/$1" <<'PY'
import json, os, sys
c = sys.argv[1]
rd = lambda n: open(os.path.join(c, n)).read() if os.path.exists(os.path.join(c, n)) else None
rows = [json.loads(l) for l in (rd('state/waiter.log') or '').splitlines() if l.strip()]
calls = [float(x) for x in (rd('calls.txt') or '').split()]
fin = [r for r in rows if r['event'] == 'FINAL']
start = [r for r in rows if r['event'] == 'START']
callrow = [r for r in rows if r['event'] == 'CALL']
res = {'case': os.path.basename(c), 'waiter_rc': int(rd('waiter.rc')) if rd('waiter.rc') else None,
       'b_rc': int(rd('b.rc')) if rd('b.rc') else None, 'calls': len(calls), 'call_unix': calls,
       'created_unix': float(rd('created_unix')) if rd('created_unix') else None,
       'events': [r['event'] for r in rows], 'outcomes': [r.get('outcome') for r in fin],
       'launch_rc': [r.get('launch_rc') for r in fin if 'launch_rc' in r],
       'stdout_tail': [r.get('stdout_tail', '')[-200:] for r in fin if 'stdout_tail' in r],
       'start_params': [{'poll_s': r['params']['poll_s'], 'deadline': r['params']['deadline'],
                         'overrides': sorted(r['overrides'])} for r in start],
       'call_logged_unix': [r['unix'] for r in callrow],
       'log_bytes': os.path.getsize(os.path.join(c, 'state/waiter.log')) if os.path.exists(os.path.join(c, 'state/waiter.log')) else 0,
       'stdout_first': (rd('waiter.stdout') or '')[:200]}
print('CASE_RESULT ' + json.dumps(res, sort_keys=True))
PY
}
summ R13_detached
cut -c1-400 "$RH/R13_detached/state/waiter.log"
cat "$RH/R13_detached/state/stdout.txt" | cut -c1-200 | tail -3
echo READ_R13_DONE
