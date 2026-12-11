import base64, shlex, subprocess, sys
remote=r'''
import json,os,pathlib,subprocess,time
root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs')
probe="import importlib.metadata as m,importlib.util as u,json,sys; names=['nuplan','scenarionet','metadrive','hydra','geopandas','shapely','numpy','h5py']; out={n:(u.find_spec(n) is not None) for n in names}; print(json.dumps({'python':sys.version,'packages':out}))"
envs=[]
if root.is_dir():
 for entry in sorted(root.iterdir()):
  py=entry/'bin/python'
  if py.is_file():
   cp=subprocess.run([str(py),'-B','-c',probe],text=True,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','CUDA_VISIBLE_DEVICES':''})
   envs.append({'name':entry.name,'python':str(py),'returncode':cp.returncode,'stdout':cp.stdout.strip(),'stderr':cp.stderr.strip()})
def cpu():
 v=[int(x) for x in pathlib.Path('/proc/stat').read_text().splitlines()[0].split()[1:]];return sum(v),v[4]
a=cpu();time.sleep(1);b=cpu(); iowait=100*(b[1]-a[1])/max(1,b[0]-a[0])
mem={}
for line in pathlib.Path('/proc/meminfo').read_text().splitlines():
 k,v=line.split(':',1)
 if k in {'MemTotal','MemAvailable','SwapTotal','SwapFree'}:mem[k]=int(v.split()[0])*1024
print(json.dumps({'envs':envs,'memory':mem,'iowait_percent_1s':iowait},sort_keys=True))
'''
code=base64.urlsafe_b64encode(remote.encode()).decode()
bootstrap="import base64;exec(base64.urlsafe_b64decode('"+code+"').decode())"
cmd=" ".join(shlex.quote(x) for x in ['/usr/bin/python3','-B','-c',bootstrap])
ssh=['ssh.exe','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd]
cp=subprocess.run(ssh,text=True,capture_output=True,timeout=60)
sys.stdout.write(cp.stdout);sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
