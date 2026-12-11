"""Local test runner only: no deployment or real SSH host is reachable from this file."""
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
import sys

TEST=Path(__file__).resolve().parent;TASK=TEST.parents[1];RUN=TASK/'amendment04_work/final';OUT=TASK/'amendment04_checks'
STOPS=['manifest','config','import','shadow import','h5 identity','four','three','boundary four','cross barred','cross unknown','wrapper rc','reconcile','m mismatch']

def run(label,script,args=(),capture=None):
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
             CL286_TEST_TRACE=str(RUN/label/'trace'))
    for key in ('PYTHONPATH','CL286_TRACE'):env.pop(key,None)
    argv=[sys.executable]+(['-S'] if os.name!='nt' else [])+['-B',str(TEST/script)]+list(map(str,args))
    started=datetime.now().astimezone().isoformat()
    result=subprocess.run(argv,env=env,capture_output=True,text=True,encoding='utf-8')
    (OUT/(label+'.stdout.txt')).write_text(result.stdout,encoding='utf-8')
    (OUT/(label+'.stderr.txt')).write_text(result.stderr,encoding='utf-8')
    (OUT/(label+'.execution.json')).write_text(json.dumps(dict(argv=argv,started=started,ended=datetime.now().astimezone().isoformat(),rc=result.returncode),indent=2)+'\n')
    if result.returncode:
        print(result.stdout[-3000:]);print(result.stderr[-3000:]);raise SystemExit(result.returncode)
    if capture:
        data=json.loads(result.stdout);assert data['passed'] and not data['exceptions']
        (OUT/capture).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(label,len(data['checks']),'passed',flush=True)
    else:print(label,result.stdout[-1000:],flush=True)

if __name__=='__main__':
    if os.name!='nt' and os.getpriority(os.PRIO_PROCESS,0)<19:os.nice(19-os.getpriority(os.PRIO_PROCESS,0))
    if sys.argv[1]=='fast':
        run('revision03','revision03.py')
        run('guards','probe_guards.py',capture='GUARD_PROBES.json')
        run('unit','transport04.py',[RUN/'unit'])
        run('new','new_acceptance.py',[RUN/'new','early','marker','permits','transport'])
        run('preflight_inputs_v2','new_acceptance.py',[RUN/'preflight_inputs_v2','preflight_inputs'])
        run('preflight_v2','new_acceptance.py',[RUN/'preflight_v2','preflight'])
        run('controller_v2','new_acceptance.py',[RUN/'controller_v2','controller_stop','controller_preflight','controller_success255'])
    elif sys.argv[1]=='stop':run('stop','verify_stops.py',[RUN/'stop']+STOPS)
    elif sys.argv[1]=='windows':
        run('windows_journal','windows_journal.py',capture='WINDOWS_JOURNAL.json')
        run('windows_m5','m5_windows.py',capture='WINDOWS_M5.json')
    else:raise ValueError('unknown local test group')
