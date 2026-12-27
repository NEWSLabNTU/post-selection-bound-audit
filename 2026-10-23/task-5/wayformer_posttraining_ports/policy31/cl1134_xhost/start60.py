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
EXPECTED='ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d'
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
def jobs(seeds,scope='both'):
 phases={'subset':('A','B'),'full':('full',),'both':('A','B','full')}[scope]
 return [(s,p) for p in phases for s in seeds]
def main():
 if len(sys.argv)!=4 or sys.argv[1]!='reviewed-start' or Path.cwd()!=R or R.resolve()!=R or Path(sys.executable)!=PY or not sys.flags.isolated or not sys.flags.no_site or sys.flags.optimize:raise ValueError('reviewed 243 start only')
 scope,pin=sys.argv[2:]
 if scope not in ('subset','full','finish'):raise ValueError('scope')
 p=R/'compare60.py'
 def check():
  if p.resolve()!=p or hashlib.sha256(p.read_bytes()).hexdigest()!=EXPECTED:raise ValueError('comparison digest')
 check()
 sys.path.insert(0,str(R))
 import compare60 as c
 d=c.safe(R/'comparison60')
 state=c.decision(R,pin)
 print('IDENTITY',state,'SCOPE',scope,'SHARE',False,flush=True)
 c.need(c.permit(state,'A' if scope=='subset' else 'full'),'identity branch')
 if scope!='finish' and not enough(snapshot()):
  print('CL1160 WAIT',flush=True)
  return
 index,ix,refs=c.inputs()
 if scope!='subset':
  clean=c.subset_ok(c.reports(d))
  if scope=='finish':
   receipt=json.loads(c.safe(d/'relay60.json').read_bytes())
   c.need(type(receipt['capped']) is bool and set(receipt['sent'])==set(refs),'relay schema')
   sys.path.insert(1,str(c.SITE))
   full={s:c.finish(s,ix,refs[s],clean,receipt['capped'],receipt['sent'][s]) for s in refs}
   out=dict(identity=state,subset_equal=clean,full=full,share=c.share(state,clean,full))
   c.save(d/'result60.json',c.canon(out))
   print('RESULT60',json.dumps(out),flush=True)
   return
  c.need(not (d/'full.reserved').exists(),'full already reserved')
 else:c.need(not d.exists(),'attempt already exists')
 for seed in c.LAUNCH:
  for off in range(0,len(ix),8):
   path=c.safe(R/'sample'/('sample_'+seed+'_'+str(off)+'.zip'))
   with c.zipfile.ZipFile(path) as z:
    for i in ix[off:off+8]:
     row=refs[seed][i]
     c.need(c.sha(z.read(row[0]+'.npz'))==row[3],'sample reference')
 c.recheck(R)
 for s in c.LAUNCH:
  check()
  code="import sys,os;os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4]);sys.path.insert(0,os.getcwd());import compare60 as c;r=next(x for x in c.rows() if x['seed']==sys.argv[1]);c.model(r,True)"
  subprocess.run([str(PY),'-IBS','-c',code,s],check=True,env=dict(os.environ,CUDA_VISIBLE_DEVICES=''))
 def launch():
  if scope=='subset':d.mkdir(mode=0o700)
  else:c.save(d/'full.reserved',pin.encode())
  for seed,phase in jobs(c.LAUNCH,scope):
   # Disk requirement falls only by bytes already persisted by this attempt.
   def observe():
    v=snapshot()
    if scope=='full':
     v['space']+=sum(x.stat().st_size for x in d.glob('full_*.npz') if x.resolve()==x)
    return v
   def child():
    check()
    c.need(c.decision(R,pin)==state,'identity drift')
    env=dict(os.environ,CUDA_VISIBLE_DEVICES=GPU,CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTHONHASHSEED=seed,WF_CL1134_PARENT=str(os.getpid()))
    subprocess.run([str(PY),'-IBS',str(p),'reviewed-child',seed,phase,pin],check=True,env=env)
    return 'DONE'
   until=time.monotonic()+12*3600
   while gate(observe,time.sleep,child)=='WAIT':
    if time.monotonic()>=until:raise TimeoutError('inter-phase deadline')
    time.sleep(120)
  clean=c.subset_ok(c.reports(d))
  print('SUBSET60',int(clean),flush=True)
  if scope=='full':
   for seed in c.LAUNCH:
    v=json.loads(c.safe(d/('full_'+seed+'.json')).read_bytes())
    print('REQUEST60',seed,json.dumps(v['mismatch'],separators=(',',':')),flush=True)
  return 'COMPLETE'
 print('CL1160',gate(snapshot,time.sleep,launch),flush=True)
if __name__=='__main__':main()
