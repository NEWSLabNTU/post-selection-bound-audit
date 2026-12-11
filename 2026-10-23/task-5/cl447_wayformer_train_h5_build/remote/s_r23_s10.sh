# CL447 read-only (supplement 10): 0011 a1/a2 WRITE heartbeats; shells running at the two termination times; VmSwap of our processes
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds
echo "=== logs with batch 0011"; grep -l '"train-s02-batch-0011"' $S/runtime/driver-run-*.stdout.log
cat $S/runtime/driver-run-*.stdout.log | python3 -c "
import sys,json
ev=[]
for l in sys.stdin:
    try: d=json.loads(l)
    except Exception: continue
    ev.append(d)
ev.sort(key=lambda d: d.get('t_ns',0))
print('=== 0011 WRITE events (heartbeats, start/end)')
for d in ev:
    if d.get('batch')=='train-s02-batch-0011' and d.get('role')=='WRITE' and d.get('event') in ('shell_start','supervisor_line','shell_end'):
        r=d.get('row') or {}
        print(d['t'], d['event'], d.get('unit',''), r.get('kind',''), 'mem_max=%s'%r.get('memory_current_max',''), 'swap_max=%s'%r.get('swap_current_max',''), 'rc=%s'%d.get('returncode',''))
import datetime
def at(ts):
    tns=datetime.datetime.fromisoformat(ts).timestamp()*1e9
    run={}
    for d in ev:
        if d.get('t_ns',0)>tns: break
        k=(d.get('batch'),)
        if d.get('event')=='shell_start': run[d['batch']]=(d['role'],d['t'],d.get('unit'))
        if d.get('event')=='shell_end' and d.get('batch') in run and run[d['batch']][0]==d.get('role'): run.pop(d['batch'])
    return run
for ts in ('2026-11-22T09:48:41+08:00','2026-11-22T10:59:39+08:00'):
    print('=== shells running just before', ts)
    for b,(role,t,u) in sorted(at(ts.replace('41+','40+').replace('39+','38+')).items()): print('  ', b, role, 'since', t, u)
"
echo "=== resume tool log (0006) around the termination times"; grep -E '"t": "2026-11-22T(09:4|10:5)' $S/runtime/resume-0006.stdout.log | grep -v heartbeat | cut -c1-200
echo "=== xcheck v3 test window"; cat $S/runtime/tests/xcheck_v3_0001/t_start $S/runtime/tests/xcheck_v3_0001/t_end
echo "=== VmSwap of our processes"
U=$(id -u)
for p in /proc/[0-9]*; do u=$(awk '/^Uid:/{print $2}' $p/status 2>/dev/null); [ "$u" = "$U" ] || continue; s=$(awk '/^VmSwap:/{print $2}' $p/status 2>/dev/null); r=$(awk '/^VmRSS:/{print $2}' $p/status 2>/dev/null); echo "${s:-0} ${r:-0} ${p#/proc/} $(ps -o etime= -p ${p#/proc/}) $(tr '\0' ' ' < $p/cmdline | cut -c1-150)"; done | sort -rn | head -30
echo "=== swap totals"; grep -E "SwapTotal|SwapFree" /proc/meminfo
