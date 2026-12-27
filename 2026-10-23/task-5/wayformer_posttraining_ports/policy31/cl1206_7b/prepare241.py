"""Local packager. Never imports the study entry, creates a release or accesses input data."""
import hashlib,ast,json,pathlib,re,math
P=pathlib.Path
q=P(__file__).resolve().parent
T=q.parents[2]
src=q.parent/'cl1025_postfit/blindfit_wf_a01'
def h(x):return hashlib.sha256(x).hexdigest()
def enc(o):return (json.dumps(o,sort_keys=True,separators=(',',':'))+'\n').encode()
def put(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
 return h(b)
def file(p):return h(p.read_bytes())
def read(p):return p.read_text(encoding='utf8')
def claim(p):
 print(str(p.relative_to(T)),file(p))
 return read(p)
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
for where,script in [(T/'cl471_wayformer_training/remote/ssh142_log/2867_10.2.15.142','host142.sh'),(L/'8959_10.4.42.241','host241.sh'),(L/'8961_10.4.42.241','meta241.sh')]:
 meta=json.loads(claim(where/'meta.json'))
 assert meta['rc']==0
 for name in ['request','stdout','stderr']:
  p=where/(name+'.txt')
  assert meta[name+'_sha256']==(h(read(p).encode()) if name=='request' else file(p))
  print(name,meta[name+'_sha256'],len(read(p).splitlines()))
 assert file(q/script)==meta['request_sha256']
lines=read(where/'stdout.txt').splitlines()
def rows(tag):return [json.loads(l.split(' ',1)[1]) for l in lines if l.startswith(tag+' ')]
py,=rows('PY')
cache,=rows('CACHE')
bind=rows('BIND')
assert [r[0] for r in bind]==[6,7,8]
report=T/'cl812_wayformer_s06_dev_scoring_prelaunch/DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md'
s=claim(report)
groups='9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c'
gpath='/home/thsxw/cl812_s06_production_01/groups.json'
h5base='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/'
assert all(k in s for k in [cache['h5_sha256'],groups,gpath,h5base,'0[.]h5'])
plan=T/'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md'
ph=file(plan)
assert ph=='405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
logs=[claim(L/(n+'_10.4.42.241/stdout.txt')) for n in ['7357','7360']]
assert [h((L/(n+'_10.4.42.241/stdout.txt')).read_bytes()) for n in ['7357','7360']]==['c127e02da8ac5657d0be9bfa7e47e6af7c243a4492da11fd4073d6bf10a92b02','cf0634c411f36e577176d6f3e30570591e3c0a9f9d7a36a0b5107e070bd69423']
ss=re.findall(r'synthetic_0[12] HANDOFF_SHA256 ([a-f0-9]{64})','\n'.join(logs))
assert len(ss)==2 and ss[0]==ss[1]
print('synthetic',ss)
original=bind[0][-1]['code']
def literal(path,name):
 return next(ast.literal_eval(x.value) for x in ast.parse(read(path)).body if isinstance(x,ast.Assign) and getattr(x.targets[0],'id','')==name)
order=literal(src/'cl449/codefiles.py','CODE_FILES')
ref=literal(src/'check_cl1025_blindfit.py','HASHES')
assert set(order)==set(original) and {k:file(src/k) for k in order}==original
base='/home/thsxw/cl788/wf1206'
out=q/'fit241'
sign=dict(schema='wf1206-review-1',python=py,packages=rows('PKG'),systems={},rehearsal=ss,cache=cache)
material={}
for i,old,bseal,b in bind:
 seed=20261000+i
 assert b.pop('code')==original and b['system']==seed and ('full_s%02d HANDOFF_SHA256 '%i+bseal) in '\n'.join(logs)
 inp=b['inputs']
 assert tuple(inp[k] for k in ('ledger_header_sha256','ledger_index_sha256','checkpoint_sha256'))==ref[i]
 assert inp['eval_window_list_sha256']==inp['features_files']['eval_windows.csv'] and inp['ledger_model']['epoch']==150
 draft=T/('cl812_wayformer_s06_dev_scoring_prelaunch/drafts' if i==6 else 'cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s%02d'%i)/'scoring.unlock.DRAFT.json'
 u=json.loads(claim(draft))
 assert u['draft'] and u['registration_sha256']==ph and u['seed']==seed and u['purpose']=='scoring'
 u.update(draft=False,registration_path=base+'/plan.md',phrase='DEV-UNBLIND:scoring:'+ph)
 auth=base+'/authority/'+str(seed)
 # Hash only. Do not write any unlock or release.
 lab=dict(kind='real',h5_path=h5base+'0.h5',h5_sha256=cache['h5_sha256'],groups_path=gpath,groups_sha256=groups,unlock_path=auth+'.unlock.json',unlock_sha256=h(enc(u)),release_path=auth+'.release.json')
 b.update(run_root=base+'/runs/'+str(seed),labels=lab,mode='real',fixture=None,publish_delay_s=900,publish_period_s=900,max_runtime_s=28800)
 material[seed]=b
 sign['systems'][seed]=dict(plan=ph,draft=file(draft),unlock=lab['unlock_sha256'],rehearsed_binding=old,rehearsed_handoff=bseal)
new={}
for k in order:
 data=(src/k).read_bytes()
 if k=='cl449/realbind.py':
  data=('EXPECTED = '+repr(material)+'\n'+"""def real_binding_ok(b, run_root):
    want = EXPECTED.get(b.get('system'))
    return bool(want and want['run_root']==run_root and {k:v for k,v in b.items() if k!='code'}==want)
""").encode()
 if k=='cl449/supervisor.py':
  s=data.decode()
  a=s.index('def _remove_unread')
  z=s.index('def _receipts',a)
  s=s[:a]+'def _remove_unread(path):\n    # CL1206 retain all residue and stop\n    return not os.path.lexists(path)\n\n\n'+s[z:]
  data=s.encode()
 if k=='cl449/worker.py':
  key=b"        if lf.cache_header.get('h5_sha256')"
  assert data.count(key)==1
  data=data.replace(key,b"""        need(unlock.get('seed') == system and unlock.get('draft') is False)
        with open(os.path.join(run_root,'private','ACCESS_'+launch_id), 'xb') as event:
            event.write((bsha+' DEV_READ_RESERVED '+str(system)+' '+str(time.time_ns())+'\\n').encode('ascii'))
            event.flush()
            os.fsync(event.fileno())
"""+key)
 if k=='launch/blindfit_launch.sh':data=(q/'launch241.sh').read_bytes()
 if k.endswith('.py'):compile(data,k,'exec')
 new[k]=put(out/'code'/k,data)
sign['changed']={k:[original[k],new[k]] for k in order if new[k]!=original[k]}
sign['launcher']=put(out/'launch241.py',(q/'launch241.py').read_bytes())
sign['shell']=new['launch/blindfit_launch.sh']
put(out/'plan.md',plan.read_bytes())
manifest=h(''.join('%s  %s\n'%(new[k],k) for k in order).encode())
for seed,b in material.items():
 b.update(code=new)
 bh=put(out/(str(seed)+'.json'),enc(b))
 r=dict(schema='cl449-release-v1',system=seed,binding_sha256=bh,code_manifest_sha256=manifest,phrase='RELEASE-CL449-BLIND-FIT:%d:%s'%(seed,bh))
 sign['systems'][seed].update(binding=bh,manifest=manifest,release=h(enc(r)))
 print(seed,sign['systems'][seed])
print('sign',put(out/'sign.json',enc(sign)))
n=math.ceil(2563170*4817/2915)
print('proxy, bytes/seed, bytes/three, index allowance 512/action, with 20% reserve',n,n*7226,3*n*7226,3*n*512,math.ceil(3*n*7738*1.2))
