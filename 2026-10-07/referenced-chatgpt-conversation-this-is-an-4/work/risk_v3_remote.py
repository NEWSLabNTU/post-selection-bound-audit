"""Deploy/dispatch without writing SSH credentials into job files."""
import os,sys,json,shlex
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'ssh_deps'))
import paramiko
sys.stdout.reconfigure(encoding='utf-8')
task=Path(__file__).absolute().parent.parent/'outputs/wf_risk_cd_gpu_v3';remote='/root/autodl-tmp/wf_risk_cd_gpu_v3';which=sys.argv[1];stage=sys.argv[2];host='connect.bjb1.seetacloud.com' if which=='new' else 'connect.bjb2.seetacloud.com';port=48329 if which=='new' else 52950
c=paramiko.SSHClient();c.load_host_keys(str(Path(__file__).parent/'known_hosts'));c.set_missing_host_key_policy(paramiko.RejectPolicy());c.connect(host,port=port,username='root',password=os.environ['TASK_NEW_PASSWORD'] if which=='new' else os.environ['TASK_OLD_PASSWORD'],allow_agent=False,look_for_keys=False,timeout=30)
def execute(command):
 _,out,err=c.exec_command(command,timeout=120);print(out.read().decode(errors='replace'),end='');print(err.read().decode(errors='replace'),end='');code=out.channel.recv_exit_status();print('EXIT',code);assert code==0
if stage=='deploy':
 execute('mkdir -p '+remote)
 with c.open_sftp() as s:
  for p in task.iterdir():
   if p.is_file() and (p.suffix in ['.py','.json','.md']):s.put(str(p),remote+'/'+p.name)
  s.put(str(Path(__file__).parent/'known_hosts'),remote+'/known_hosts')
 execute('/root/autodl-tmp/envs/confirmation/bin/python -m compileall -q '+remote)
 print('DEPLOYED',which)
elif stage=='sources':execute('nohup /root/autodl-tmp/envs/confirmation/bin/python '+remote+'/sources.py > '+remote+'/sources.log 2>&1 < /dev/null & echo $!')
elif stage=='teacher':execute('/root/autodl-tmp/envs/confirmation/bin/python '+remote+'/teacher.py')
elif stage=='transfer':
 # Secret exists only in the remote process environment, not source or logs.
 execute('TASK_OLD_PASSWORD='+shlex.quote(os.environ['TASK_OLD_PASSWORD'])+' nohup /root/autodl-tmp/envs/confirmation/bin/python '+remote+'/transfer.py > '+remote+'/transfer.log 2>&1 < /dev/null & echo $!')
elif stage=='run':execute('nohup /root/autodl-tmp/envs/confirmation/bin/python '+remote+'/run.py > '+remote+'/run.log 2>&1 < /dev/null & echo $!')
elif stage=='status':
 execute("/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nfrom pathlib import Path\nimport json,subprocess\nr=Path('"+remote+"')\nfor name in ['sources.log','transfer.log','run.log']:\n p=r/name;print(name,p.read_text()[-1600:] if p.exists() else None)\nfor name in ['teacher_manifest.json','STAGING_MANIFEST.json','transfer_progress.json','transfer_complete.json','results/progress.json','results/complete.json']:\n p=r/name\n if p.exists():\n  d=json.loads(p.read_text());print(name,{k:v for k,v in d.items() if k not in ['files','policies','rows','donors','episodes'] and isinstance(v,(int,str,bool,float))})\nprint(subprocess.run(['pgrep','-af','wf_risk_cd_gpu_v3'],capture_output=True,text=True).stdout[:1600])\nPY")
elif stage=='fetch_sources':
 with c.open_sftp() as s:s.get(remote+'/STAGING_MANIFEST.json',str(task/'STAGING_MANIFEST.json'))
elif stage=='fetch_small':
 with c.open_sftp() as s:
  for n in ['teacher_manifest.json','GPU_RUNTIME.json','results/progress.json','results/complete.json','transfer_complete.json']:
   p=task/n;p.parent.mkdir(parents=True,exist_ok=True)
   try:
    s.stat(remote+'/'+n);s.get(remote+'/'+n,str(p)+'.download');Path(str(p)+'.download').replace(p);print('FETCHED',n)
   except FileNotFoundError:pass
c.close()
