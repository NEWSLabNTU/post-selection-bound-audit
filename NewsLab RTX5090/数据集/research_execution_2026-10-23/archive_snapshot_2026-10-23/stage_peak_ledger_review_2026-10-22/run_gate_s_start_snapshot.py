import base64, shlex, subprocess, sys
remote=r'''
import json,os,pathlib,subprocess,time
project=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1').resolve()
targets=[project/'code/gate_s_pilot_v0_1',project/'data/cache/gate_s_pilot_v0_1',project/'runtime/gate_s_pilot']
def run(argv):
 cp=subprocess.run(argv,text=True,capture_output=True);return {'argv':argv,'returncode':cp.returncode,'stdout':cp.stdout,'stderr':cp.stderr}
paths=[]
for p in targets:
 paths.append({'path':str(p),'exists':p.exists(),'is_symlink':p.is_symlink(),'entries':None if not p.is_dir() else sorted(x.name for x in p.iterdir())})
gpu=run(['nvidia-smi','--query-gpu=index,utilization.gpu,memory.used,memory.total','--format=csv,noheader,nounits'])
apps=run(['nvidia-smi','--query-compute-apps=pid,process_name,used_memory','--format=csv,noheader,nounits'])
owners=[]
if apps['returncode']==0:
 for line in apps['stdout'].splitlines():
  pid=line.split(',',1)[0].strip()
  if pid.isdigit(): owners.append(run(['ps','-p',pid,'-o','user=,pid=,comm=']))
vm=run(['vmstat','1','2']); df=run(['df','-B1',str(project)]); free=run(['free','-b']); uptime=run(['uptime'])
print(json.dumps({'hostname':os.uname().nodename,'uid':os.getuid(),'paths':paths,'gpu':gpu,'gpu_apps':apps,'gpu_owners':owners,'vmstat':vm,'df':df,'free':free,'uptime':uptime},sort_keys=True))
'''
code=base64.urlsafe_b64encode(remote.encode()).decode(); boot="import base64;exec(base64.urlsafe_b64decode('"+code+"').decode())"; cmd=" ".join(shlex.quote(x) for x in ['/usr/bin/python3','-B','-c',boot]); ssh=['ssh.exe','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd]; cp=subprocess.run(ssh,text=True,capture_output=True,timeout=60);sys.stdout.write(cp.stdout);sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
