"""Two CL1229A simulations in the signed synthetic-only root. No CLI input."""
import sys,os,hashlib,json,subprocess,pathlib,datetime,stat
P=pathlib.Path
Z=P('/home/thsxw/cl788/cl1229_synth_r2')
C=Z/'code'
S=20261229
def need(x):
 if not x:raise ValueError('rehearsal invariant')
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,x):
 b=(json.dumps(x,sort_keys=True,allow_nan=False)+'\n').encode()
 with p.open('xb') as f:
  f.write(b);f.flush();os.fsync(f.fileno())
 need(p.read_bytes()==b)
 return sha(b)
def get(p):return json.loads(p.read_bytes())
def checktable():
 for name,h in get(Z/'files.json').items():
  p=Z/name
  need(p.resolve()==p and Z in p.parents and sha(p.read_bytes())==h)
def same(a,b):
 need(a==b)
def negative(label,func):
 try:func()
 except ValueError:print('REJECT',label,flush=True);return
 raise AssertionError(label)
def cpu(rt):
 need(rt['device']=='cpu' and rt['threads']==4 and rt['device_name']=='cpu')
def accepted(r):
 need(r['status']=='SUCCESS' and r['exit_status']==0 and r['nonfinite_flag']==0 and r['h5_sha256'] is None)
def identity(i):
 need(i['system']==S and i['mode']=='standin' and i['checkpoint']['run_id']=='synthetic-wf-%d'%S)
def main():
 need(P.cwd()==Z==Z.resolve() and Z.stat().st_uid==os.getuid() and stat.S_IMODE(Z.stat().st_mode)==0o700)
 need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
 need(os.environ['CUDA_VISIBLE_DEVICES']=='')
 put(Z/'ONCE.json',{'scope':'simulation'})
 checktable()
 sys.path[:0]=[str(Z),str(C),str(C/'tests')]
 import standin_data as F
 from cl449 import codefiles,receipt,seal
 import simulate as L
 base=get(Z/'platform.json')
 env=base['runtime']
 manifest,table=codefiles.manifest(str(C))
 need(len(table)==43 and manifest==base['manifest'])
 need(not (Z/'invented').exists())
 info=F.make(str(Z/'invented'),seed=42,n_days=(10,5),recs=(2,2),wins=(2,3),systems=(S,))
 need(info['n']==77)
 b=F.binding(info,S,table,env,family='A',label_seed=1,delay=2,maxrt=1800,period=1)
 T=Z/'mock'
 T.mkdir()
 (Z/'runs').mkdir()
 plan=put(T/'policy.json',{'scope':'INVENTED_ONLY','system':S})
 ud=put(T/'scope.json',dict(seed=S,purpose='synthetic',registration_path=str(T/'policy.json'),registration_sha256=plan))
 b['labels'].update(unlock_path=str(T/'scope.json'),release_path=str(T/'permit.json'))
 b['run_root']=str(Z/'runs')
 bh=put(Z/(str(S)+'.json'),b)
 rel=dict(schema='mock-permit-v1',system=S,binding_sha256=bh,code_manifest_sha256=manifest,phrase='SIMULATE:%d:%s'%(S,bh))
 rd=put(T/'permit.json',rel)
 d=dict(binding=bh,release=rd,unlock=ud,plan=plan,manifest=manifest)
 sign=dict(launcher=sha((Z/'simulate.py').read_bytes()),python=base['python'],packages=base['packages'],systems={str(S):d})
 sh=put(Z/'control.json',sign)
 scope=get(T/'scope.json')
 L.check(b,rel,scope,d,S)
 negative('binding',lambda:L.check(b,dict(rel,binding_sha256='0'*64),scope,d,S))
 negative('cpu',lambda:cpu(dict(env,device='cuda')))
 negative('publication',lambda:accepted(dict(status='FAILED',exit_status=0,nonfinite_flag=0,h5_sha256=None)))
 negative('identity',lambda:identity(dict(system=S+1,mode='standin',checkpoint={'run_id':'synthetic-wf-%d'%S})))
 negative('byte',lambda:same(b'0',b'1'))
 negative('digest',lambda:same(sha(b'0'),sha(b'1')))
 fixture={str(p.relative_to(Z)):sha(p.read_bytes()) for p in sorted((Z/'invented').rglob('*')) if p.is_file()}
 need(fixture and not any(k.endswith('.h5') for k in fixture))
 fh=put(Z/'fixture_hashes.json',fixture)
 records=[];blobs=[]
 for tag in ('trial_A','trial_B'):
  checktable()
  for n,h in fixture.items():same(sha((Z/n).read_bytes()),h)
  root=Z/'runs'/tag
  need(not root.exists())
  adm=dict(owner='FICTIONAL',signed_at='SIMULATED',sign_sha256=sh,scope='SYNTHETIC_ONLY',attempt=tag,seed=S,binding=bh,release=rd)
  ah=put(T/(tag+'.json'),adm)
  L.admin(adm,sh,tag,S,d)
  negative('mock_scope_'+tag,lambda:L.admin(dict(adm,scope='OTHER'),sh,tag,S,d))
  put(T/(tag+'.intent.json'),dict(attempt=tag,control=sh,mock=ah))
  ret=subprocess.run(['/bin/bash',str(C/'launch/blindfit_launch.sh'),str(S),sh,ah,tag],cwd=Z,stdin=subprocess.DEVNULL,capture_output=True)
  print(tag,'exit',ret.returncode,'stdout',len(ret.stdout),'stderr',len(ret.stderr),flush=True)
  need(ret.returncode==0 and not ret.stdout and not ret.stderr)
  same(get(root/'SIMULATED.json'),[tag,S,sh,ah,tag])
  pub=root/'public'/tag/'RECEIPT.json'
  same(list((root/'public').rglob('*')),[pub.parent,pub])
  raw=pub.read_bytes();r=json.loads(raw);accepted(r)
  same(r['system'],S);same(r['launch_id'],tag);same(r['binding_sha256'],bh);same(r['code_manifest_sha256'],manifest)
  counts=r['fold_counts_days_recordings_windows_replaceable']
  same(counts,b['expected_fold_counts'])
  inputs=tuple(b['inputs'][k+'_sha256'] for k in receipt.INPUT_KEYS)
  slot=int(datetime.datetime.fromisoformat(r['receipt_utc'][:-1]+'+00:00').timestamp())
  need(slot>=int((root/'SIMULATED.json').stat().st_mtime)+2 and pub.stat().st_ctime>=slot)
  same(raw,receipt.build(tag,S,'SUCCESS',manifest,bh,inputs,None,tuple(map(tuple,counts)),r['p10_to_p3_fallbacks'],0,r['n6_1se_m'],r['handoff_sha256'],slot))
  sealed=root/'sealed'/('s%d'%S)
  def readzero(p):
   need(p.resolve()==p and p.is_file() and stat.S_IMODE(p.stat().st_mode)==0)
   p.chmod(0o400)
   try:return p.read_bytes()
   finally:p.chmod(0)
  need(sealed.resolve()==sealed and stat.S_IMODE(sealed.stat().st_mode)==0)
  sealed.chmod(0o500)
  try:
   same(sorted(p.name for p in sealed.iterdir()),['HANDOFF.bin','SEAL.json'])
   blob=readzero(sealed/'HANDOFF.bin');envelope=readzero(sealed/'SEAL.json')
  finally:sealed.chmod(0)
  same(sha(blob),r['handoff_sha256'])
  same(json.loads(envelope),dict(schema='cl449-seal-v1',handoff_sha256=sha(blob),entry_version=receipt.ENTRY_VERSION,launch_id=tag,system=S,sealed_utc=r['receipt_utc']))
  meta,arrays=seal.parse(blob);i=meta['identity'];identity(i);cpu(i['runtime'])
  same(i['entry_version'],receipt.ENTRY_VERSION);same(i['code_files'],table)
  same(i['code_manifest_sha256'],manifest);same(i['binding_sha256'],bh)
  same(i['checkpoint']['sha256'],b['inputs']['checkpoint_sha256'])
  same(i['inputs']['h5_sha256'],None)
  same(i['standin'],dict(family='A',label_seed=1))
  for key,h in zip(receipt.INPUT_KEYS,inputs):same(i['inputs'][key],h)
  same(seal.serialize(arrays,i),blob)
  clean={k:v for k,v in r.items() if k not in ('launch_id','receipt_utc')}
  if records:
   same(records[0]['normalized'],clean);same(blobs[0],blob);same(sha(blobs[0]),sha(blob))
  blobs.append(blob)
  records.append(dict(tag=tag,approval=ah,normalized=clean,receipt=r,receipt_sha256=sha(raw),envelope_sha256=sha(envelope),bytes=len(blob),arrays=len(arrays),sealed_permissions_restored=True))
  put(T/(tag+'.end.json'),records[-1])
  print('ACCEPT',tag,sha(blob),flush=True)
 checktable()
 return dict(status='SYNTHETIC_PASS',system=S,exact_bytes_equal=True,sha_equal=True,manifest=manifest,fixture_manifest=fh,control=sh,binding=bh,runs=records)
try:
 result=main()
except BaseException as ex:
 import traceback
 traceback.print_exc()
 result={'status':'STOP','type':type(ex).__name__}
put(Z/'result.json',result)
