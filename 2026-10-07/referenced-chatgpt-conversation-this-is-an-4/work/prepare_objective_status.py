import json
from pathlib import Path
root=Path(__file__).absolute().parents[1]
command="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
import json,subprocess
from pathlib import Path
root=Path('/root/autodl-tmp/cross_backbone_objective_ablation_v1')
for name in ('SF','WF'):
 print(name,'LOG_TAIL',(root/(name+'.log')).read_text()[-1600:])
 pid=json.loads((root/(name+'_pid.json')).read_text())['pid'];cmd=Path('/proc')/str(pid)/'cmdline'
 print('PROCESS',pid,cmd.read_bytes().decode().replace(chr(0),' ') if cmd.exists() else 'finished')
 p=root/('progress_'+name+'.json')
 if p.exists():
  d=json.loads(p.read_text());print('PROGRESS',{k:v for k,v in d.items() if k!='completed'})
 p=root/('lock_'+name+'.json')
 if p.exists():
  d=json.loads(p.read_text());print('RUNTIME',{k:d[k] for k in ('GPU_used','CUDA_VISIBLE_DEVICES','torch','numpy','cpu_threads')})
print(subprocess.run(['ps','-o','pid,etime,time,pcpu,rss,args','-p',','.join(str(json.loads((root/(n+'_pid.json')).read_text())['pid']) for n in ('SF','WF'))],capture_output=True,text=True).stdout)
print('MODEL_COMMITS',len(list((root/'training').rglob('complete.json'))))
PY"""
jobs=[dict(action='exec',command=command),dict(action='close')]
(root/'work/objective_status_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
