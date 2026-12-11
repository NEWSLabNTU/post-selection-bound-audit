import json
from pathlib import Path
root=Path(__file__).absolute().parents[1]
command="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
import json,os,signal,time,subprocess
from pathlib import Path
out=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1');code=Path('/root/autodl-tmp/objective_ablation_code_v1')
commits=len(list((out/'training').rglob('complete.json')));print('COMPLETE_MODELS_BEFORE_RESTART',commits)
for name,needle in [('SF','train.py'),('WF','train.py'),('report','finish_when_ready.py')]:
 p=out/(name+'_pid.json')
 if not p.exists():continue
 pid=json.loads(p.read_text())['pid'];cmd=Path('/proc')/str(pid)/'cmdline'
 if cmd.exists() and needle.encode() in cmd.read_bytes():os.kill(pid,signal.SIGTERM);print('RESTART_OWN_WORKER',pid)
time.sleep(1)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OMP_WAIT_POLICY='PASSIVE',KMP_BLOCKTIME='0')
settings=dict(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS=4,MKL_NUM_THREADS=4,OMP_WAIT_POLICY='PASSIVE',KMP_BLOCKTIME=0,
              optimizer_changed=False,thread_count_changed=False,reason='Avoid active-spin CPU quota consumption; baseline bitwise replay remains mandatory')
(out/'CPU_execution_settings.json').write_text(json.dumps(settings,indent=2))
for name in ('SF','WF'):
 with (out/(name+'.log')).open('a') as log:
  p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','train.py','--model',name],cwd=code,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
 (out/(name+'_pid.json')).write_text(json.dumps(dict(pid=p.pid)));print('PASSIVE_CPU_WORKER',name,p.pid)
with (out/'report.log').open('a') as log:
 p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','finish_when_ready.py'],cwd=code,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
(out/'report_pid.json').write_text(json.dumps(dict(pid=p.pid)));print('REPORT_WORKER',p.pid)
PY"""
(root/'work/objective_passive_jobs.jsonl').write_text(json.dumps(dict(action='exec',command=command))+'\n'+json.dumps(dict(action='close'))+'\n',encoding='utf-8')
