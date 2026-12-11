import json,sys
from pathlib import Path
root=Path('outputs/data_size_learning_curve_v1').resolve();remote='/root/autodl-tmp/data_size_learning_curve_v1';mode=sys.argv[1]
if mode=='launch':
 jobs=[dict(action='exec',command='mkdir -p '+remote)]
 jobs += [dict(action='put',local=str(p),remote=remote+'/'+p.name) for p in root.iterdir() if p.suffix in ['.py','.md','.json']]
 jobs.append(dict(action='exec',command='cd '+remote+' && nohup /root/autodl-tmp/envs/confirmation/bin/python orchestrate.py > orchestrate.log 2>&1 < /dev/null & echo $!'))
elif mode=='status':
 jobs=[dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nfrom pathlib import Path\nimport json\np=Path('"+remote+"')\nfor n in ['STATUS.json','SF_data_progress.json','WF_data_progress.json','inner_progress.json','refit_progress.json','SF_evaluation_progress.json','WF_evaluation_progress.json']:\n q=p/n\n if q.exists():print(n,q.read_text())\nfor n in ['orchestrate.log','tests_preflight.log','data_SF.log','data_WF.log','tests_data.log','train_inner.log','train_refit.log','evaluate_SF.log','evaluate_WF.log','report_.log']:\n q=p/n\n if q.exists():print('LOG',n,'\\n'.join(q.read_text().splitlines()[-6:]))\nPY"),dict(action='exec',command='nvidia-smi --query-gpu=name,memory.used,utilization.gpu --format=csv,noheader')]
else:raise ValueError(mode)
Path('work/learning_curve_'+mode+'.json').write_text(json.dumps(jobs),encoding='utf-8')
