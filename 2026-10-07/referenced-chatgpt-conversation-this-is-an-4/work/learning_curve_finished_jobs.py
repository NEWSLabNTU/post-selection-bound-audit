import json
from pathlib import Path
r=Path('outputs/data_size_learning_curve_v1').resolve();remote='/root/autodl-tmp/data_size_learning_curve_v1'
jobs=[dict(action='put',local=str(Path('work/learning_curve_finished_package.py').resolve()),remote=remote+'/finished_package.py'),dict(action='exec',command='/root/autodl-tmp/envs/confirmation/bin/python '+remote+'/finished_package.py')]
names=['STATUS.json','SF_data_complete.json','WF_data_complete.json','inner_complete.json','refit_complete.json','SF_evaluation_complete.json','WF_evaluation_complete.json','selected_steps.json','RESULTS.json','ACCEPTANCE.json','TESTS.json','DELIVERY_AUDIT.json','DELIVERY.json','实验结果.md','learning_curve.png','learning_curve.svg']
jobs += [dict(action='get',remote=remote+'/'+n,local=str(r/n)) for n in names]
jobs.append(dict(action='get',remote='/root/autodl-tmp/data_size_learning_curve_v1_results.zip',local=str(r.parent/'data_size_learning_curve_v1_results.zip')))
Path('work/learning_curve_finished_jobs.json').write_text(json.dumps(jobs),encoding='utf-8')
