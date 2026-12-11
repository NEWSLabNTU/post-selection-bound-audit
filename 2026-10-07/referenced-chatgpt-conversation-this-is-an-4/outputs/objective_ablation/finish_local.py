"""Wait for both CPU workers, then independently evaluate and audit."""
import time,json,subprocess,sys
from pathlib import Path
here=Path(__file__).absolute().parent
plan=json.loads((here/'plan.local.json').read_text());root=Path(plan['run_root'])
while True:
    ready=[]
    for name in ('SF','WF'):
        p=root/('progress_'+name+'.json')
        ready.append(p.exists() and json.loads(p.read_text())['status']=='complete')
    if all(ready):break
    time.sleep(5)
for name in ('report_local.py','audit_local.py'):
    result=subprocess.run([sys.executable,'-u',str(here/name)],cwd=here)
    if result.returncode:raise SystemExit(result.returncode)
print('LOCAL_FULL_EXPERIMENT_AND_AUDIT_COMPLETE',flush=True)
