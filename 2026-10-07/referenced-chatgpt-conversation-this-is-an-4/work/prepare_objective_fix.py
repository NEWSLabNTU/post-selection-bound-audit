import json
from pathlib import Path
root=Path(__file__).absolute().parents[1];remote='/root/autodl-tmp/objective_ablation_code_v1';pkg=root/'outputs/objective_ablation'
jobs=[dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nfrom pathlib import Path\nimport json,os,signal\nr=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1')\nassert not list((r/'training').rglob('complete.json')),'Do not overwrite existing committed experiment'\nfor name,needle in [('SF','train.py'),('WF','train.py'),('report','finish_when_ready.py')]:\n p=r/(name+'_pid.json')\n if p.exists():\n  pid=json.loads(p.read_text())['pid'];q=Path('/proc')/str(pid)/'cmdline'\n  if q.exists() and needle.encode() in q.read_bytes():os.kill(pid,signal.SIGTERM)\nprint('Zero committed models; baseline reduction correction safe to deploy.')\nPY")]
for name in ('losses.py','test_losses.py','finish_when_ready.py','make_summary_md.py'):
 jobs.append(dict(action='put',local=str(pkg/name),remote=remote+'/'+name))
jobs.append(dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nimport subprocess,os\nfrom pathlib import Path\nr=Path('/root/autodl-tmp/objective_ablation_code_v1')\ne=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OMP_WAIT_POLICY='PASSIVE',KMP_BLOCKTIME='0')\nraise SystemExit(subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-m','unittest','discover','-p','test_losses.py','-v'],cwd=r,env=e).returncode)\nPY"))
passive=[json.loads(line) for line in (root/'work/objective_passive_jobs.jsonl').read_text().splitlines()]
jobs += passive
(root/'work/objective_fix_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
