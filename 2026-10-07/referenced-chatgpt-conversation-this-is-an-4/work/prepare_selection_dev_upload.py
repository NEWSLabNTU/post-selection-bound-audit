from pathlib import Path
import json
r=Path(__file__).absolute().parents[1];dest='/root/autodl-tmp/selector_selection_development_v1'
jobs=[dict(action='exec',command='mkdir -p '+dest)]
for n in ['dev_acquisition.py','dev_prepare.py']:jobs.append(dict(action='put',local=str(r/'outputs/selection_conditioned'/n),remote=dest+'/'+n))
jobs.append(dict(action='exec',command='nohup /root/autodl-tmp/envs/confirmation/bin/python -u '+dest+'/dev_prepare.py > '+dest+'/prepare.log 2>&1 < /dev/null & echo DEVELOPMENT_PID:$!'))
(r/'work/selection_dev_upload_start.jsonl').write_text('\n'.join(json.dumps(v) for v in jobs),encoding='utf-8')
