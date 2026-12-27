import sys,os,hashlib,json,socket,re,importlib.metadata as md
from pathlib import Path as P
BASE=P('/home/thsxw/cl788/cl1229_synth_r2')
def need(ok):
 if not ok:raise ValueError('refused')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
 need(re.fullmatch('[0-9a-f]{64}',h) and p.resolve()==p and (BASE in p.parents or p==P('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python').resolve()))
 b=p.read_bytes()
 need(sha(b)==h)
 return b
def check(b,release,unlock,d,seed):
 need(b['mode']=='standin' and b['system']==seed and b['labels']['kind']=='standin' and b['runtime']['device']=='cpu')
 need(unlock['seed']==seed and unlock['purpose']=='synthetic' and unlock['registration_sha256']==d['plan'])
 need(release==dict(schema='mock-permit-v1',system=seed,binding_sha256=d['binding'],code_manifest_sha256=d['manifest'],phrase='SIMULATE:%d:%s'%(seed,d['binding'])))
def admin(approval,control,attempt,seed,d):
 need(approval['owner']=='FICTIONAL' and approval['signed_at']=='SIMULATED' and approval['sign_sha256']==control and approval['scope']=='SYNTHETIC_ONLY' and approval['attempt']==attempt)
 need(approval['seed']==seed and approval['binding']==d['binding'] and approval['release']==d['release'])
def main():
 need(len(sys.argv)==5 and sys.flags.isolated and sys.flags.no_site and not sys.flags.optimize)
 seed=int(sys.argv[1])
 need(seed in [20261229] and socket.gethostname()=='newslab-server-241')
 need(P(__file__).resolve()==BASE/'simulate.py')
 t=json.loads(read(BASE/'control.json',sys.argv[2]))
 read(BASE/'simulate.py',t['launcher'])
 d=t['systems'][str(seed)]
 exe,ver,h=t['python']
 need(exe==sys.executable and sys.version==ver)
 read(P(exe).resolve(),h)
 packages=[]
 lib=P(exe).parent.parent/'lib/python3.10/site-packages'
 for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
  need(dist._path.resolve().is_relative_to(P(exe).parent.parent))
  r=dist._path/'RECORD'
  packages.append([dist.metadata['Name'],dist.version,sha(r.read_bytes()) if r.is_file() else None])
 need(packages==t['packages'])
 code=BASE/'code'
 binding=BASE/('%d.json'%seed)
 b=json.loads(read(binding,d['binding']))
 for name,digest in b['code'].items():read(code/name,digest)
 lab=b['labels']
 release=json.loads(read(P(lab['release_path']),d['release']))
 unlock=json.loads(read(P(lab['unlock_path']),d['unlock']))
 read(P(unlock['registration_path']),d['plan'])
 check(b,release,unlock,d,seed)
 attempt=sys.argv[4]
 need(attempt in ('trial_A','trial_B'))
 approval=json.loads(read(BASE/'mock'/(attempt+'.json'),sys.argv[3]))
 admin(approval,sys.argv[2],attempt,seed,d)
 need(P(b['run_root'])==BASE/'runs' and b['inputs']['split']=='synthetic' and b['fixture'] is None)
 for k in ('features_dir','folds_csv','cache_dir','ledger_dir','eval_window_list'):
  p=P(b['inputs'][k])
  need(p.resolve()==p and BASE/'invented' in p.parents)
 root=BASE/'runs'/attempt
 os.umask(0o077)
 root.mkdir()
 with (root/'SIMULATED.json').open('xb') as f:
  f.write((json.dumps([attempt,seed,*sys.argv[2:]])+'\n').encode())
  f.flush()
  os.fsync(f.fileno())
 fd=os.open(root,os.O_DIRECTORY)
 os.fsync(fd)
 os.close(fd)
 os.chdir('/')
 os.execve(exe,[exe,'-I','-B',str(code/'cl449/supervisor.py'),str(binding),str(root),attempt,str(seed)],
           dict(PATH='/usr/bin:/bin',LANG='C.UTF-8',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OPENBLAS_NUM_THREADS='4'))
if __name__=='__main__':
 try:main()
 except BaseException:os._exit(2)
