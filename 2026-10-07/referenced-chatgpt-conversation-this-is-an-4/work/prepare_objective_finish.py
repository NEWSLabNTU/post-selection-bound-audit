import json
from pathlib import Path
root=Path(__file__).absolute().parents[1];pkg=root/'outputs/objective_ablation';remote='/root/autodl-tmp/objective_ablation_code_v1'
jobs=[]
for name in ('report.py','finish_when_ready.py','README.md','STATUS.md'):
 jobs.append(dict(action='put',local=str(pkg/name),remote=remote+'/'+name))
command="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
from pathlib import Path
import subprocess,os,json
root=Path('/root/autodl-tmp/objective_ablation_code_v1');out=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1')
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4')
with (out/'report.log').open('a') as log:
 p=subprocess.Popen(['/root/autodl-tmp/envs/confirmation/bin/python','-u','finish_when_ready.py'],cwd=root,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
(out/'report_pid.json').write_text(json.dumps(dict(pid=p.pid)))
print('AUTOMATIC_REPORT_PROCESS',p.pid)
PY"""
jobs += [dict(action='exec',command=command),dict(action='close')]
(root/'work/objective_finish_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
