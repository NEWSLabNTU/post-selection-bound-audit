"""CL1160. Reviewed child with CPU preflight and split release gates."""
import csv,sys,json,os,hashlib,importlib.metadata as md
from pathlib import Path
from types import SimpleNamespace
R=Path('/mnt/disk1/thsxw/cl1134_wf_xhost')
BASE=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
EXE=BASE/'env/miniforge3/envs/unitraj_cu128/bin/python'
SITE=EXE.parent.parent/'lib/python3.10/site-packages'
LAUNCH={'20261006':'6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe','20261007':'0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c','20261008':'c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b'}
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def need(ok,msg):
 if not ok:raise ValueError(msg)
def read(p,h):
 need(p.resolve()==p and p.is_file(),'path '+p.name)
 b=p.read_bytes()
 need(sha(b)==h,'digest '+p.name)
 return b
def checkfiles(base,items):
 return {n:sha(read(base/n,h)) for n,h in items.items()}
def rows():
 b=read(R/'identity.tsv','84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579')
 return list(csv.DictReader(b.decode().splitlines(),delimiter='\t'))
def model(r,cpu):
 need(Path(sys.executable)==EXE and sys.flags.isolated and sys.flags.no_site and not sys.flags.optimize,'interpreter')
 need(os.getcwd()==str(R) and R.resolve()==R,'root')
 seed=r['seed']
 launch=read(R/'bindings'/(seed+'.json'),LAUNCH[seed])
 v={k:x['value'] for k,x in json.loads(launch)['fields'].items()}
 need(str(v['seed'])==seed,'seed')
 checkfiles(R/'entry',v['entry_code_sha256'])
 sources=checkfiles(R/'source',v['bound_source_sha256'])
 imports=checkfiles(SITE,v['bound_import_sha256'])
 checkfiles(SITE,v['site_pth_bindings']['files'])
 code=sha(canon([(p.name,sha(p.read_bytes())) for p in sorted((R/'wfledger').glob('*.py')) if p.resolve()==p]))
 need(code==r['code_sha256'] and not any(p.is_symlink() for p in (R/'wfledger').iterdir()),'ledger code')
 packages=json.loads(read(R/'bindings/packages.json','5ed87862b3f750a852edac4d055c394f79f64556938146830abe5a25ab44c946'))
 actual={}
 for d in md.distributions(path=[str(SITE)]):
  k=d.metadata['Name'].lower().replace('_','-')
  if k in packages:
   need(k not in actual,'duplicate package')
   actual[k]=dict(version=d.version,record_sha256=sha((d.read_text('RECORD') or '').encode()))
 delta=sorted(k for k in packages if actual.get(k)!=packages[k])
 need(len(actual)==15 and all(actual[k]['version']==v['version'] for k,v in packages.items()),'versions')
 sys.path[:0]=[str(R/'entry'),str(R),str(SITE),str(BASE/'repos/MetaDrive'),str(BASE/'repos/ScenarioNet')]
 import train_entry
 from omegaconf import OmegaConf
 import torch
 torch.set_num_threads(1)
 torch.set_num_interop_threads(1)
 from wfledger.adapter import load_wayformer_checkpoint
 v['unitraj_root']=str(R/'source')
 for k in ('method_yaml','upstream_config_yaml'):
  v[k]['path']=str(R/'source'/'unitraj'/v[k]['path'].split('/unitraj/')[1])
 cfg=train_entry.resolve_model_config(SimpleNamespace(OmegaConf=OmegaConf),v)
 conf=sha(canon((sha(launch),OmegaConf.to_container(cfg,resolve=True))))
 need(conf==r['configuration_sha256'],'configuration')
 route,_,factory=train_entry.load_wayformer_route(v)
 fields=dict(route=route['loaded'],sources=sources,imports=imports,packages=actual)
 src=sha(canon(fields))
 if cpu:
  print('ROUTE',sorted(route['loaded']))
  print('CPU',seed,sys.version.split()[0],torch.__version__,os.nice(0),sorted(os.sched_getaffinity(0)),os.environ.get('CUDA_VISIBLE_DEVICES')=='')
  print('DIGESTS',conf,code,src,'source expected',r['source_sha256'],'different RECORD',delta)
 need(src==OBSERVED,'243 source drift')
 ck=R/'weights'/(seed+'.ckpt')
 need(ck.resolve()==ck,'checkpoint path')
 a=load_wayformer_checkpoint(lambda:factory(cfg),ck,r['checkpoint_sha256'],config_sha256=conf,source_sha256=src,device='cpu' if cpu else 'cuda:0')
 need(str(torch.__version__)=='2.11.0+cu128','torch')
 if cpu:
  need(not torch.cuda.is_initialized() and all(p.device.type=='cpu' for p in a.model.parameters()),'CPU only')
  print('STRICT_CPU_LOADED',seed,sum(p.numel() for p in a.model.parameters()),'source_match',src==r['source_sha256'],'identity_gate_separate',True)
 return a

"""CL1134. Independent 243 comparison; the reviewed launcher is the only entry."""
import io,time,zipfile

SUB='d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026'
REF='5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296'
CACHE='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
NAMES=('trajectory','probability','top1')
METRICS=('different_rows','max_abs_xy_m','top1_changed','max_abs_probability')
def safe(p):
 need(p.is_relative_to(R) and p!=R and all(x.lower() not in ('labels','label','scores','truth','sealed','heldout','holdout') for x in p.relative_to(R).parts) and p.resolve()==p and '..' not in p.parts and p.relative_to(R).parts[0] in ('cache','sample','extra','comparison60','subset41.json','refs41.json'),'outside development inputs')
 return p
def frozen(index):
 occ=[sum(x is not None for x in r['slot_ids']) for r in index]
 counts=[1+(n-1)*(1+len(r['candidate_ids'])) for n,r in zip(occ,index)]
 batches=[(n+127)//128 for n in counts]
 ix={occ.index(max(occ)),next(i for i,n in enumerate(counts) if n>128 and n%128)}
 for i in range(len(index)):
  if 50*sum(batches[j] for j in ix)>=sum(batches):break
  ix.add(i)
 return sorted(ix)
def packing(batch,ids,ref):
 return batch==128 and all([r[0] for r in t]==ids for t in ref.values())
def inputs():
 rows0=json.loads(read(safe(R/'cache/INDEX.json'),CACHE))['windows']
 sub=json.loads(read(safe(R/'subset41.json'),SUB))
 ref=json.loads(read(safe(R/'refs41.json'),REF))
 ids=[w['window_id'] for w in rows0]
 need(len(ids)==len(set(ids))==2915 and all(len(w)==64 and all(c in '0123456789abcdef' for c in w) for w in ids),'window keys')
 ix=frozen(rows0)
 need(sub==dict(seeds=[20261006,20261007,20261008],batch=128,cache=CACHE,indices=ix,windows=[ids[i] for i in ix]),'subset')
 need(list(ref)==list(LAUNCH) and packing(sub['batch'],ids,ref),'reference order')
 return rows0,ix,ref
def diffs(a,b):
 import numpy as np
 n=len(a[0])
 different=np.zeros(n,dtype=bool)
 for x,y in zip(a,b):
  need(x.shape==y.shape and x.dtype==y.dtype and len(x)==n,'array format')
  different|=(np.ascontiguousarray(x).view('u1').reshape(n,-1)!=np.ascontiguousarray(y).view('u1').reshape(n,-1)).any(axis=1)
 def mx(x,y):return float(np.max(np.abs(x.astype('f8')-y.astype('f8'))))
 return [int(different.sum()),mx(a[0][...,:2],b[0][...,:2]),int((a[2]!=b[2]).sum()),mx(a[1],b[1])]
def summary(d,idx):
 import numpy as np
 need(list(sorted(d))==idx and len(idx)==len(set(idx)),'coverage')
 vals=np.array([d[i] for i in idx],dtype='f8')
 need(vals.shape==(len(idx),4) and np.isfinite(vals).all(),'metric schema')
 agg=[int(vals[:,0].sum()),float(vals[:,1].max()),int(vals[:,2].sum()),float(vals[:,3].max())]
 return dict(windows=len(idx),bit_equal=agg[0]==0,metrics=dict(zip(METRICS,agg)),
             window_quantiles={str(k):dict(zip(METRICS,np.percentile(vals,k,axis=0,method='linear').tolist())) for k in (0,25,50,75,90,95,99,100)})
def schema(v):
 import math
 def vector(x):
  return set(x)==set(METRICS) and all(type(k) in (int,float) and math.isfinite(k) and k>=0 for k in x.values())
 return (set(v)=={'windows','bit_equal','metrics','window_quantiles'} and type(v['windows'])==int and type(v['bit_equal'])==bool
         and vector(v['metrics']) and set(v['window_quantiles'])==set('0 25 50 75 90 95 99 100'.split())
         and all(vector(z) for z in v['window_quantiles'].values()))
def stored(z,w,row):
 import numpy as np
 from wfledger.adapter import validate_prediction
 b=z.read(w+'.npz')
 need(sha(b)==row[3],'reference shard')
 with np.load(io.BytesIO(b),allow_pickle=False) as f:
  need(set(f.files)==set(NAMES),'all arrays')
  arr=tuple(f[k] for k in NAMES)
 validate_prediction(*arr,row[1])
 need(hashes(arr)==row[4:],'reference payload')
 return arr
def hashes(arr):return [sha(x.tobytes(order='C')) for x in arr]
def predict(w,a,ref):
 from wfledger.history import AGENT_FIELDS,build_action,input_sha,action_key
 from wfledger.ledger import batch_slices,PACKINGS
 from wfledger.storage import array_sha
 import numpy as np
 actions=w.actions
 slices=batch_slices(len(actions),'formal')
 need(PACKINGS['formal']==128 and slices==[(j,min(j+128,len(actions))) for j in range(0,len(actions),128)],'packing')
 mh=array_sha(w.maps)
 parts=[];dig=[]
 for l,h in slices:
  g=[build_action(w,v) for v in actions[l:h]]
  f={k:np.stack([x[k] for x,_ in g]) for k in AGENT_FIELDS}
  f.update({k:np.broadcast_to(v,(len(g),)+v.shape).copy() for k,v in w.maps.items()})
  parts.append(a.forward(f))
  dig.extend(input_sha(w,x,ids,mh) for x,ids in g)
 meta=dict(window_id=w.identity,key=w.key,vehicle_day=w.vehicle_day,slot_ids=w.slot_ids,candidate_ids=w.candidate_ids,actions=[action_key(w,c) for c in actions],input_sha256=dig,batches=slices)
 need([w.identity,len(actions),sha(canon(meta))]==ref[:3],'input or order')
 return tuple(np.concatenate(col) for col in zip(*parts))
def save(p,b):
 with safe(p).open('xb') as f:f.write(b)
"""CL1160. Immutable baseline and result. Subset carries no share permission."""
OBSERVED='02ce0360e9825c9c3ece81277e48f5bc46bacfd46f1c560530490da5fc62df89'
SNAP='47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd'
def state(v):
 if v is None:return 'pending'
 need(v['schema']=='CL1160' and v['snapshot']==SNAP and v['files']==2686,'decision scope')
 if v['absent'] or v['packages']!=15:return 'incomplete'
 if v['drift'] or v['late']:
  return 'unestablished' if v['state']=='unestablished' and not v['unknown'] else 'incomplete'
 if v['changed']:return 'private_required'
 if v['unknown'] or v['state']!='identical':return 'incomplete'
 return 'identical'
def permit(s,phase):
 return phase in ('A','B') or (phase=='full' and s in ('identical','unestablished'))
def decision(root,pin):
 if pin=='pending':return 'pending'
 return state(json.loads(read(root/'decision60.json',pin)))
def recheck(root):
 # Verify every file enumerated for the 15 packages in the approved CPU snapshot.
 lines=read(root/'loaded51.tsv',SNAP).decode().splitlines()
 seen=set()
 for x in csv.DictReader(lines,delimiter='\t'):
  if x['package']=='outside15':continue
  p=Path(x['path'])
  need(p.is_relative_to(BASE) and p.resolve()==p and p not in seen,'snapshot path')
  seen.add(p)
  h=hashlib.sha256()
  with p.open('rb') as f:
   for b in iter(lambda:f.read(4194304),b''):h.update(b)
  need(h.hexdigest()==x['sha243'],'243 snapshot drift '+p.name)
 need(len(seen)==2992,'snapshot coverage')
def subset_ok(reports):
 need(set(reports)=={(p,s) for p in ('A','B') for s in LAUNCH},'subset coverage')
 for (phase,seed),v in reports.items():
  need(set(v)==({'reference'} if phase=='A' else {'reference','same_host'}),'subset keys')
  for part in v.values():
   need(schema(part) and part['windows']==31 and part['bit_equal']==(part['metrics']['different_rows']==0),'subset schema')
 return all(u['bit_equal'] for v in reports.values() for u in v.values())
def selected(seed,mismatch,ix,clean):
 need(seed in LAUNCH and mismatch==sorted(set(mismatch)) and all(type(i)==int and 0<=i<2915 for i in mismatch),'window index')
 rest=sorted(set(mismatch)-set(ix))
 if clean:return rest
 return sorted(sorted(rest,key=lambda i:sha(('CL1160/'+seed+'/'+str(i)).encode()))[:32])
def share(s,clean,full):
 return (s in ('identical','unestablished') and clean and set(full)==set(LAUNCH) and
         all(x['windows']==2915 and x['differing_windows']==0 and x['missing_requested']==0
             and x['bit_equal'] is True and not x['capped'] for x in full.values()))
def reports(d):
 return {(p,s):json.loads(safe(d/(p+'_'+s+'.json')).read_bytes()) for p in ('A','B') for s in LAUNCH}
def sample(seed,i,ix,ref):
 with zipfile.ZipFile(safe(R/'sample'/('sample_'+seed+'_'+str(ix.index(i)//8*8)+'.zip'))) as z:
  return stored(z,ref[i][0],ref[i])
def run(seed,phase,pin):
 need(seed in LAUNCH and phase in ('A','B','full'),'phase')
 status=decision(R,pin)
 need(permit(status,phase),'identity branch')
 ind,ix,table=inputs()
 ref=table[seed]
 a=model(next(r for r in rows() if r['seed']==seed),False)
 import numpy as np
 from wfledger.history import load_window
 d=safe(R/'comparison60')
 todo=ix if phase!='full' else list(range(len(ind)))
 delta={};same={};mismatch=[];manifest=[]
 for i in todo:
  safe(R/'cache'/(ind[i]['window_id']+'.npz'))
  arr=predict(load_window(R/'cache',ind[i]),a,ref[i])
  dig=hashes(arr)
  if dig!=ref[i][4:]:mismatch.append(i)
  if phase=='full':
   path=safe(d/('full_'+seed+'_'+str(i)+'.npz'))
   with path.open('xb') as f:np.savez(f,**dict(zip(NAMES,arr)))
   manifest.append([i,dig,sha(path.read_bytes())])
  if i in ix:
   delta[i]=diffs(arr,sample(seed,i,ix,ref))
   need(bool(delta[i][0])==(dig!=ref[i][4:]),'subset hash and byte check')
   p=safe(d/('A_'+seed+'_'+str(i)+'.npz'))
   if phase=='A':
    with p.open('xb') as f:np.savez(f,**dict(zip(NAMES,arr)))
    save(d/(p.name+'.sha'),sha(p.read_bytes()).encode())
   if phase=='B':
    with np.load(io.BytesIO(read(p,safe(d/(p.name+'.sha')).read_text())),allow_pickle=False) as f:
     same[i]=diffs(arr,tuple(f[k] for k in NAMES))
 if phase=='full':
  need(len(manifest)==2915,'full coverage')
  data=canon(manifest)
  save(d/('manifest_'+seed+'.json'),data)
  out=dict(windows=len(manifest),manifest=sha(data),mismatch=mismatch)
 else:
  out={'reference':summary(delta,ix)}
  if phase=='B':out['same_host']=summary(same,ix)
  need(all(schema(v) for v in out.values()),'statistics only')
 save(d/(phase+'_'+seed+'.json'),canon(out))
 print(seed,phase,json.dumps(out),flush=True)
def finish(seed,ix,ref,clean,capped,delivered):
 import numpy as np
 d=safe(R/'comparison60')
 info=json.loads(safe(d/('full_'+seed+'.json')).read_bytes())
 manifest=json.loads(read(safe(d/('manifest_'+seed+'.json')),info['manifest']))
 need([x[0] for x in manifest]==list(range(2915)) and info['windows']==2915,'full keys')
 bad=[i for i,dig,h in manifest if dig!=ref[i][4:]]
 need(bad==info['mismatch'],'full mismatch list')
 wanted=selected(seed,bad,ix,clean)
 need(delivered==wanted[:len(delivered)] and (delivered==wanted or capped),'relay coverage')
 def result(i):
  path=safe(d/('full_'+seed+'_'+str(i)+'.npz'))
  with np.load(io.BytesIO(read(path,manifest[i][2])),allow_pickle=False) as f:
   a=tuple(f[k] for k in NAMES)
  need(hashes(a)==manifest[i][1],'saved payload')
  return a
 metrics={i:[0,0,0,0] for i in range(2915) if i not in bad}
 for i in set(bad)&set(ix):metrics[i]=diffs(result(i),sample(seed,i,ix,ref))
 for off in range(0,len(delivered),8):
  group=delivered[off:off+8]
  tag='extra60_'+seed+'_'+str(group[0])
  with zipfile.ZipFile(safe(R/'extra'/(tag+'.zip'))) as z:
   need(z.namelist()==[ref[i][0]+'.npz' for i in group],'relay members')
   for i in group:metrics[i]=diffs(result(i),stored(z,ref[i][0],ref[i]))
 need(all((metrics[i][0]>0)==(i in bad) for i in metrics),'numeric crosscheck')
 # Do not combine unsampled differences with exact zeros into a biased distribution.
 covered=sorted(metrics) if len(metrics)==2915 else sorted(set(metrics)&set(bad))
 stats=summary(metrics,covered) if len(metrics)==2915 else (summary({i:metrics[i] for i in covered},covered) if covered else None)
 return dict(windows=2915,differing_windows=len(bad),bit_equal=not bad and not capped,capped=capped,
             missing_requested=len(wanted)-len(delivered),unmeasured_differences=2915-len(metrics),
             measured_differences=sorted(set(metrics)&set(bad)),statistics=stats,
             population='all' if len(metrics)==2915 else 'measured_differences_only')
if __name__=='__main__':
 need(len(sys.argv)==5 and sys.argv[1]=='reviewed-child' and os.environ.get('WF_CL1134_PARENT')==str(os.getppid()),'launcher required')
 run(*sys.argv[2:])
