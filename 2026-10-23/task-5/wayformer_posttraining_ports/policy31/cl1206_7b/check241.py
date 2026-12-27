import json,pathlib,hashlib,ast,copy,runpy
q=pathlib.Path(__file__).resolve().parent
p=q/'fit241'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(p/'sign.json')=='9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9'
t=json.loads((p/'sign.json').read_bytes())
check=runpy.run_path(str(p/'launch241.py'))['check']
valid=runpy.run_path(str(p/'code/cl449/realbind.py'))['real_binding_ok']
manifest=runpy.run_path(str(p/'code/cl449/codefiles.py'))['manifest']
assert sha(p/'launch241.py')==t['launcher']
for i,d in t['systems'].items():
 seed=int(i)
 f=p/(i+'.json')
 b=json.loads(f.read_bytes())
 assert sha(f)==d['binding'] and manifest(p/'code')==(d['manifest'],b['code'])
 assert valid(b,b['run_root'])
 for block,key in [('inputs','eval_window_list_sha256'),('inputs','checkpoint_sha256'),('inputs','ledger_index_sha256'),('labels','unlock_sha256'),('labels','groups_sha256'),('labels','h5_sha256'),('runtime','device')]:
  bad=copy.deepcopy(b)
  bad[block][key]=None
  assert not valid(bad,b['run_root'])
  print(seed,block,key,'reject')
 assert not valid(b,b['run_root']+'X')
 assert sha(p/'plan.md')==d['plan'] and b['labels']['unlock_sha256']==d['unlock']
 assert b['runtime']['cuda_visible_devices']=='' and b['runtime']['threads']==4
 assert b['inputs']['features_files']['eval_windows.csv']==b['inputs']['eval_window_list_sha256']
 print(seed,'POSITIVE, manifest, root negative OK')
 # Fictitious authorization fields only.
 x=dict(binding='x',manifest='y',plan='z')
 r=dict(schema='cl449-release-v1',system=seed,binding_sha256='x',code_manifest_sha256='y',phrase='RELEASE-CL449-BLIND-FIT:%d:x'%seed)
 u=dict(seed=seed,purpose='scoring',registration_sha256='z')
 check(b,r,u,x,seed)
 r['system']=0
 try:check(b,r,u,x,seed)
 except ValueError:pass
 else:raise AssertionError('release')
print('OK offline. No study entry invoked.')
