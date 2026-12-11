import json
from pathlib import Path
root=Path(__file__).absolute().parents[1]
stop="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
import json,os,signal,time
from pathlib import Path
r=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1')
for name,needle in [('SF','train.py'),('WF','train.py'),('report','finish_when_ready.py')]:
 p=r/(name+'_pid.json')
 if p.exists():
  pid=json.loads(p.read_text())['pid'];q=Path('/proc')/str(pid)/'cmdline'
  if q.exists() and needle.encode() in q.read_bytes():os.kill(pid,signal.SIGTERM);print('Temporarily stop own worker for baseline memoization',pid)
time.sleep(1)
PY"""
jobs=[dict(action='exec',command=stop),dict(action='put',local=str(root/'outputs/objective_ablation/cache_baseline.py'),remote='/root/autodl-tmp/objective_ablation_code_v1/cache_baseline.py')]
start="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
import subprocess,os,json
from pathlib import Path
r=Path('/root/autodl-tmp/objective_ablation_code_v1');out=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1')
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OMP_WAIT_POLICY='PASSIVE',KMP_BLOCKTIME='0')
script=""" + '"""' + """
import subprocess,os,json
from pathlib import Path
r=Path('/root/autodl-tmp/objective_ablation_code_v1');out=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1')
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OMP_WAIT_POLICY='PASSIVE',KMP_BLOCKTIME='0')
code=subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-u','cache_baseline.py'],cwd=r,env=env).returncode
assert code==0,'Baseline reference audit failed'
for name in ('SF','WF'):
 with (out/(name+'.log')).open('a') as log:
  p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','train.py','--model',name],cwd=r,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
 (out/(name+'_pid.json')).write_text(json.dumps(dict(pid=p.pid)));print('RESUMED',name,p.pid,flush=True)
with (out/'report.log').open('a') as log:
 p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','finish_when_ready.py'],cwd=r,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
(out/'report_pid.json').write_text(json.dumps(dict(pid=p.pid)))
""" + '"""' + """
with (out/'baseline_cache.log').open('w') as log:
 p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','-c',script],cwd=r,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
(out/'cache_pid.json').write_text(json.dumps(dict(pid=p.pid)));print('BASELINE_CACHE_AND_RESUME_PID',p.pid)
PY"""
jobs += [dict(action='exec',command=start),dict(action='close')]
(root/'work/baseline_cache_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
