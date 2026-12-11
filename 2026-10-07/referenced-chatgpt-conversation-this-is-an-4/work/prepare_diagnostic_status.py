import json
from pathlib import Path
root=Path(__file__).absolute().parents[1]
command="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
from pathlib import Path
import json,subprocess
root=Path('/root/autodl-tmp/wf_selector_diagnostics_v1')
for name in ('learnability','modes'):
 p=root/(name+'_pid.json')
 if p.exists():
  pid=json.loads(p.read_text())['pid'];cmd=Path('/proc')/str(pid)/'cmdline'
  print(name,'pid',pid,'cmd',cmd.read_bytes().decode().replace(chr(0),' ') if cmd.exists() else 'finished')
 p=root/(name+'.log')
 if p.exists():print(name,'tail',p.read_text()[-1300:])
p=root/'mode_progress.json'
if p.exists():print('MODE_PROGRESS',p.read_text())
p=root/'learnability_summary.json'
if p.exists():
 r=json.loads(p.read_text());print('LEARNABILITY_SUMMARY',{n:{s:{k:v for k,v in m.items() if k in ('AUC','pairwise_accuracy','NDCG10pct','accuracy','spearman','selected_U')} for s,m in parts.items()} for n,parts in r['models'].items()})
print(subprocess.run(['nvidia-smi','--query-gpu=name,memory.used,utilization.gpu','--format=csv,noheader'],capture_output=True,text=True).stdout)
PY"""
(root/'work/diagnostic_status_jobs.jsonl').write_text(json.dumps(dict(action='exec',command=command))+'\n'+json.dumps(dict(action='close'))+'\n',encoding='utf-8')
