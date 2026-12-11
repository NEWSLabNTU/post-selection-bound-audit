from pathlib import Path
import zipfile,json
root=Path(__file__).resolve().parents[1];local=root/'outputs/wf_risk_failure_attribution';remote='/root/autodl-tmp/selector_wf_risk_failure_attribution_v1'
with zipfile.ZipFile(local/'code.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in ['PROTOCOL.md','plan.json','audit.py']:z.write(local/n,n)
jobs=[dict(action='exec',command='mkdir -p '+remote),dict(action='put',local=str(local/'code.zip'),remote=remote+'/code.zip'),dict(action='exec',command="/root/autodl-tmp/selector_listwise_v1/env/bin/python -c \"import zipfile;zipfile.ZipFile('"+remote+"/code.zip').extractall('"+remote+"')\""),dict(action='exec',command='nohup /root/autodl-tmp/selector_listwise_v1/env/bin/python -u '+remote+'/audit.py all > '+remote+'/run.log 2>&1 < /dev/null & echo ATTRIBUTION_PID:$!')]
(root/'work/attribution_upload.jsonl').write_text('\n'.join(json.dumps(x) for x in jobs),encoding='utf-8')
