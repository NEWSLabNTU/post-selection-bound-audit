from pathlib import Path
import json,zipfile
r=Path(__file__).absolute().parents[1];p=r/'outputs/wf_risk_cd_v2';dest='/root/autodl-tmp/wf_risk_cd_v2'
names=['PROTOCOL.md','plan.json','common.py','c_probe.py','d_prepare.py','d_rules.py','policy_manifest.py','tests.py','REGISTRATION.json']
with zipfile.ZipFile(p/'code.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in names:z.write(p/n,n)
for stage in ['old','new']:
 script='d_prepare.py' if stage=='old' else 'policy_manifest.py';runtime='/root/autodl-tmp/envs/confirmation/bin/python' if stage=='old' else '/root/autodl-tmp/selector_listwise_v1/env/bin/python'
 jobs=[dict(action='exec',command='mkdir -p '+dest),dict(action='put',local=str(p/'code.zip'),remote=dest+'/code.zip'),dict(action='exec',command=runtime+' -c "import zipfile;zipfile.ZipFile(\''+dest+'/code.zip\').extractall(\''+dest+'\')"'),dict(action='exec',command='nohup '+runtime+' -u '+dest+'/'+script+' > '+dest+'/'+stage+'.log 2>&1 < /dev/null & echo CD_'+stage.upper()+'_PID:$!')]
 (r/('work/cd_deploy_'+stage+'.jsonl')).write_text('\n'.join(json.dumps(x) for x in jobs),encoding='utf-8')
