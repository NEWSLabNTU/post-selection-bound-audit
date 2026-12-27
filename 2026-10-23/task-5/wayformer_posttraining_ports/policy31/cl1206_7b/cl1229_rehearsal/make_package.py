import json,pathlib,difflib,hashlib,base64,zlib,re
P=pathlib.Path
z=P(__file__).resolve().parent
a=z.parent/'fit241'
fixture=z.parents[1]/'cl1025_postfit/blindfit_wf_a01/tests/standin_data.py'
R='/home/thsxw/cl788/cl1229_synth_r2'
def H(b):return hashlib.sha256(b).hexdigest()
def J(p):return json.loads(p.read_bytes())
def put(name,b):
 p=z/name
 if name in ('package/simulate.py','package/exercise.py') and p.exists():
  assert p.read_bytes()==b
  return H(b)
 p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('xb') as f:f.write(b)
 return H(b)
def js(o):return (json.dumps(o,sort_keys=True)+'\n').encode()
def sub(s,x,y):
 assert s.count(x)==1,x
 return s.replace(x,y)
inv=J(z/'inventory.json'); expected=J(z/'expected.json')
assert inv['ordered_packages_equal'] and inv['counts']==dict(MATCH=167,MISSING=49,UNPINNED=166,DEFERRED=33)
files={};log=[];delta=[]
def include(name,src,b=None):
 old=src.read_bytes() if src else None
 if b is None:b=old
 if old!=b and old is not None:
  delta.extend(difflib.unified_diff(old.decode().splitlines(True),b.decode().splitlines(True),str(src),R+'/'+name))
 files[name]=put('package/'+name,b)
 log.append(dict(source=str(src or 'generated from verified platform fields'),source_sha256=H(old) if old is not None else None,local=str(z/'package'/name),target=R+'/'+name,expected=H(b)))
mapping=J(a/'20261006.json')
l=(a/'launch241.py').read_text()
l=l[l.index('import sys,'):]
l=l.replace('/home/thsxw/cl788/wf1206',R).replace('launch241.py','simulate.py').replace('sign.json','control.json').replace("'real'","'standin'").replace("'scoring'","'synthetic'").replace('cl449-release-v1','mock-permit-v1').replace('RELEASE-CL449-BLIND-FIT:','SIMULATE:').replace('len(sys.argv)==4','len(sys.argv)==5').replace('[20261006,20261007,20261008]','[20261229]').replace('RESERVATION.json','SIMULATED.json')
l=sub(l,'and p.resolve()==p)',"and p.resolve()==p and (BASE in p.parents or p==P('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python').resolve()))")
u=l.index(" attempt='wf");v=l.index(' os.umask',u)
l=l[:u]+""" attempt=sys.argv[4]
 need(attempt in ('trial_A','trial_B'))
 approval=json.loads(read(BASE/'mock'/(attempt+'.json'),sys.argv[3]))
 admin(approval,sys.argv[2],attempt,seed,d)
 need(P(b['run_root'])==BASE/'runs' and b['inputs']['split']=='synthetic' and b['fixture'] is None)
 for k in ('features_dir','folds_csv','cache_dir','ledger_dir','eval_window_list'):
  p=P(b['inputs'][k])
  need(p.resolve()==p and BASE/'invented' in p.parents)
 root=BASE/'runs'/attempt
"""+l[v:]
l=sub(l,'def main():',"""def admin(approval,control,attempt,seed,d):
 need(approval['owner']=='FICTIONAL' and approval['signed_at']=='SIMULATED' and approval['sign_sha256']==control and approval['scope']=='SYNTHETIC_ONLY' and approval['attempt']==attempt)
 need(approval['seed']==seed and approval['binding']==d['binding'] and approval['release']==d['release'])
def main():""")
include('simulate.py',a/'launch241.py',l.encode())
include('exercise.py',z/'exercise.py')
f=fixture.read_text(encoding='utf8').split('def make_h5(')[0].replace('(20261006, 20261007, 20261008)','(20261229,)')
include('code/tests/standin_data.py',fixture,f.encode())
for name in expected['order']:
 p=a/'code'/name
 assert H(p.read_bytes())==mapping['code'][name]
 b=p.read_bytes()
 if name=='cl449/realbind.py':b=b'def real_binding_ok(b, run_root):\n    return False\n'
 if name=='launch/blindfit_launch.sh':b=b.replace(b'/home/thsxw/cl788/wf1206/launch241.py',(R+'/simulate.py').encode())
 if name=='cl449/worker.py':
  w=b.decode()
  w=re.sub("FULL_RECORDINGS_SHA256 = '[0-9a-f]{64}'","FULL_RECORDINGS_SHA256 = None",w)
  w=sub(w,"need(b['mode'] in ('standin', 'real'))","need(b['mode']=='standin' and system==20261229 and b['fixture'] is None)")
  w=sub(w,'    import torch\n',"""    need(rt['device']=='cpu' and rt['threads']==4 and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need(all(os.environ[k]=='4' for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')))
    need(os.nice(0)==19 and sys.flags.isolated and sys.dont_write_bytecode)
    import torch
""")
  b=w.encode()
 if name=='cl449/supervisor.py':
  w=b.decode()
  w=sub(w,"if b['mode'] not in ('standin', 'real'):","if b['mode']!='standin' or system!=20261229 or b.get('fixture') is not None:")
  w=sub(w,'    pub = os.path.join(run_root, \'public\', launch_id)',"""    if run_root not in ('ROOT29/runs/trial_A','ROOT29/runs/trial_B') or binding_path!='ROOT29/20261229.json':
        return 2
    pub = os.path.join(run_root, 'public', launch_id)""".replace('ROOT29',R))
  b=w.encode()
 include('code/'+name,p,b)
manifest=H(''.join('%s  %s\n'%(files['code/'+n],n) for n in expected['order']).encode())
platform=dict(python=expected['python'],packages=expected['packages'],runtime=mapping['runtime'],manifest=manifest)
include('platform.json',None,js(platform))
ft=put('package/files.json',js(files))
log.append(dict(source=str(z/'make_package.py'),source_sha256=H((z/'make_package.py').read_bytes()),local=str(z/'package/files.json'),target=R+'/files.json',expected=ft))
print('manifest',manifest,'inventory',put('landing.json',js(log)),'count',len(log))
print('diff',put('changes.diff',''.join(delta).encode()))
bundle={k:base64.b64encode((z/'package'/k).read_bytes()).decode() for k in [*files,'files.json']}
payload=base64.b64encode(zlib.compress(js(bundle),9)).decode()
for cmd in ('place','run','collect'):
 py=(z/'remote.py.in').read_text().replace('@@MODE@@',cmd).replace('@@SHA@@',ft).replace('@@PLATFORM@@',json.dumps(platform) if cmd!='collect' else 'None')
 assert "'" not in py
 compile(py,cmd,'exec')
 text=(z/'remote.template').read_text().replace('@@CODE@@',py).replace('@@EXE@@',expected['python'][2]).replace('@@PAYLOAD@@',payload if cmd=='place' else '')
 print(cmd,put(cmd+'.sh',text.encode()))
