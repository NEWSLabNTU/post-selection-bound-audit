import json
from pathlib import Path
root=Path(__file__).absolute().parents[1];pkg=root/'outputs/objective_ablation';remote='/root/autodl-tmp/objective_ablation_code_v1'
jobs=[dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nfrom pathlib import Path\nimport os\nPath('/root/autodl-tmp/objective_ablation_code_v1').mkdir(exist_ok=True)\nPath('/root/autodl-tmp/cross_backbone_objective_ablation_v1').mkdir(exist_ok=True)\nprint('CPU',os.cpu_count(),'AFFINITY',len(os.sched_getaffinity(0)))\np=Path('/sys/fs/cgroup/cpu.max');print('CPU_QUOTA',p.read_text() if p.exists() else 'unknown')\nPY")]
for name in ('plan.json','losses.py','test_losses.py','train.py'):
 jobs.append(dict(action='put',local=str(pkg/name),remote=remote+'/'+name))
command="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
import os,json,subprocess
from pathlib import Path
root=Path('/root/autodl-tmp/objective_ablation_code_v1');out=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1')
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4')
r=subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-m','unittest','discover','-p','test_losses.py','-v'],cwd=root,env=env)
assert r.returncode==0
for name in ('SF','WF'):
 with (out/(name+'.log')).open('a') as log:
  p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','train.py','--model',name],cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
 (out/(name+'_pid.json')).write_text(json.dumps(dict(pid=p.pid)))
 print('CPU_ONLY',name,'PID',p.pid)
PY"""
jobs += [dict(action='exec',command=command),dict(action='close')]
(root/'work/objective_start_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
