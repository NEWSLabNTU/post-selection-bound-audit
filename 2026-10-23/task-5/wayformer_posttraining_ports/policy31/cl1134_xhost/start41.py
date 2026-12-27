"""243 only. Called via audit wrapper from reviewed PC waiter, never installed as a service."""
import os,sys,subprocess,shutil,time,json,hashlib
from pathlib import Path
R=Path('/mnt/disk1/thsxw/cl1134_wf_xhost')
PY=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
GPU='GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb'
PEAK=26620
MARGIN=2048
DISK=80*1024**3
GAP=15
EXPECTED='ef591273b1ee5fa2f33973e3d426501221c786bd002169ad90f725340c562e8f'
def busy(lines,pid=1015678):
 for line in lines:
  fields=line.strip().split(None,1)
  if not fields:continue
  if fields[0]==str(pid):return True
  if len(fields)>1 and 'ndpnet' in fields[1].lower() and ('s08_20261211' in fields[1] or '20261008' in fields[1]):return True
 return False
def enough(s):
 return not s['busy'] and s['free']>=PEAK+MARGIN and s['space']>=DISK
def gate(sample,pause,action):
 first=sample()
 pause(GAP)
 second=sample()
 if not (enough(first) and enough(second)):return 'WAIT'
 return action()
def cmd(args):return subprocess.check_output(args,text=True,timeout=30).strip()
def snapshot():
 raw=cmd(['nvidia-smi','--query-gpu=uuid,memory.free','--format=csv,noheader,nounits'])
 uuid,free=raw.split(', ')
 if uuid!=GPU:raise ValueError('wrong target')
 table=cmd(['ps','-ww','-u',str(os.getuid()),'-o','pid=,args='])
 if not table or not all(l.strip().split()[0].isdigit() for l in table.splitlines()):raise ValueError('process table')
 apps=cmd(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,process_name,used_memory','--format=csv,noheader'])
 s=dict(time=time.time(),busy=busy(table.splitlines()),free=int(free),space=shutil.disk_usage(R).free,compute=apps)
 print(json.dumps(s),flush=True)
 return s
def jobs(seeds):
 return [(s,phase) for phase in ('A','B','full') for s in seeds]
def main():
 if len(sys.argv)!=2 or sys.argv[1]!='reviewed-start' or Path.cwd()!=R or R.resolve()!=R or Path(sys.executable)!=PY:raise ValueError('reviewed 243 start only')
 p=R/'compare41.py'
 if p.resolve()!=p or hashlib.sha256(p.read_bytes()).hexdigest()!=EXPECTED:raise ValueError('comparison digest')
 sys.path.insert(0,str(R))
 import compare41 as c
 if not enough(snapshot()):
  print('CL1134 WAIT',flush=True)
  return
 index,ix,refs=c.inputs()
 for seed in c.LAUNCH:
  for off in range(0,len(ix),8):
   path=c.safe(R/'sample'/('sample_'+seed+'_'+str(off)+'.zip'))
   with c.zipfile.ZipFile(path) as z:
    for i in ix[off:off+8]:
     row=refs[seed][i]
     c.need(c.sha(z.read(row[0]+'.npz'))==row[3],'sample reference')
 if (R/'comparison').exists():raise ValueError('attempt already exists')

 # Resolve real installed package metadata and construct only on CPU before allocating a card.
 # Each training entry requires a fresh process. One diagnostic per seed, no exceptions for RECORD.
 for s in c.LAUNCH:
  check="import sys,os;os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4]); sys.path.insert(0,os.getcwd());import compare41 as c;r=next(x for x in c.rows() if x['seed']==sys.argv[1]);a=c.model(r,True);c.need(a.identity['source_sha256']==r['source_sha256'],'source blocked')"
  if subprocess.call([str(PY),'-IBS','-c',check,s],env=dict(os.environ,CUDA_VISIBLE_DEVICES='')):raise ValueError('CPU identity blocked')
 def launch():
  d=R/'comparison'
  d.mkdir(mode=0o700)
  for s,phase in jobs(c.LAUNCH):
   # Recheck before each fresh process. A numeric difference does not break this loop.
   until=time.monotonic()+12*3600
   while not enough(snapshot()):
    if time.monotonic()>=until:raise TimeoutError('inter-phase deadline')
    time.sleep(120)
   if p.resolve()!=p or hashlib.sha256(p.read_bytes()).hexdigest()!=EXPECTED:raise ValueError('comparison changed')
   env=dict(os.environ,CUDA_VISIBLE_DEVICES=GPU,CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTHONHASHSEED=s,WF_CL1134_PARENT=str(os.getpid()))
   subprocess.run([str(PY),'-IBS',str(p),'reviewed-child',s,phase],check=True,env=env)
  return 'COMPLETE'
 print('CL1134',gate(snapshot,time.sleep,launch),flush=True)
if __name__=='__main__':main()
