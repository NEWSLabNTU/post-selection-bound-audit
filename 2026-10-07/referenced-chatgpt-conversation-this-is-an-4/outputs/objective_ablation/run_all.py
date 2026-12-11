"""Run independent CPU workers, then evaluate immutable OOF decisions."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

root=Path(__file__).absolute().parent
plan=json.loads((root/'plan.json').read_text());out=Path(plan['run_root']);out.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4')
handles=[];workers=[]
for model in plan['models']:
    log=(out/(model+'.log')).open('a');handles.append(log)
    workers.append(subprocess.Popen([sys.executable,'-u','train.py','--model',model],cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT))
    print('CPU_WORKER',model,workers[-1].pid,flush=True)
while any(p.poll() is None for p in workers):time.sleep(2)
for log in handles:log.close()
assert all(p.returncode==0 for p in workers),'Worker failed; inspect individual CPU logs'
raise SystemExit(subprocess.run([sys.executable,'-u','report.py'],cwd=root,env=env).returncode)
