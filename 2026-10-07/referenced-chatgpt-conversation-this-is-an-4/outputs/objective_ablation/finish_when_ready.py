"""Finish the already-running CPU experiment; does not start extra trainers."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

root=Path(__file__).absolute().parent
plan=json.loads((root/'plan.json').read_text());out=Path(plan['run_root'])
while True:
    complete=True
    for name in plan['models']:
        path=out/('progress_'+name+'.json')
        done=path.exists() and json.loads(path.read_text())['status']=='complete'
        complete=complete and done
        if not done:
            pid=json.loads((out/(name+'_pid.json')).read_text())['pid']
            path=Path('/proc')/str(pid)/'cmdline'
            if not path.exists() or b'train.py' not in path.read_bytes():
                raise RuntimeError('Training worker stopped before completion: '+name+'; inspect '+str(out/(name+'.log')))
    if complete:break
    time.sleep(10)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4')
result=subprocess.run([sys.executable,'-u','report.py'],cwd=root,env=env).returncode
if result==0:result=subprocess.run([sys.executable,'-u','make_summary_md.py'],cwd=root,env=env).returncode
raise SystemExit(result)
