"""Read-only collection after the stop rule fired; no test or converter invocation."""
import json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import subprocess
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
import json,hashlib,sqlite3,pickle,io,collections,time
from pathlib import Path
import numpy as np
r=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d46_final_a1')
native=json.loads((r/'regular/run/isolated-full151-plus1/dispatch.result.json').read_text())['native_receipt']
out={'server_time':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'actions':'READ_ONLY_EXISTING_RECEIPTS_ONE_SCENE_PAIR_AND_TEST_LEDGER','production_mutations':False,'new_tests':False,'processes':{}}
pids=[595508,595516,595545]+[x['worker']['pid'] for x in native['recordings']]
for pid in pids:
 try:out['processes'][str(pid)]={'stat':Path('/proc',str(pid),'stat').read_text()}
 except FileNotFoundError:out['processes'][str(pid)]={'state':'ABSENT'}
out['test_openers']=dict(zip(('args','returncode','stdout','stderr'),[None,None,None,None]))
q=subprocess.run(['fuser',str(r/'regular/test.sqlite3'),str(r/'regular/test.sqlite3-wal'),str(r/'regular/test.sqlite3-shm'),str(r/'regular/s')],capture_output=True,text=True)
out['test_openers']={'args':q.args,'returncode':q.returncode,'stdout':q.stdout,'stderr':q.stderr}
conn=sqlite3.connect((r/'regular/test.sqlite3').as_uri()+'?mode=ro');conn.row_factory=sqlite3.Row
out['test_events']=[dict(x) for x in conn.execute('SELECT * FROM events ORDER BY sequence')];conn.close()
rows=json.loads((r/'package/inputs/FULL_RECORDING_EXPECTED_SCENES.json').read_text())['scenes']
x=rows[0];old=Path(x['path']);new=Path(native['recordings'][0]['output_root'])/'scenarios'/old.name
class LimitedUnpickler(pickle.Unpickler):
 def find_class(self,module,name):
  if module in ('numpy','numpy.core.multiarray','numpy._core.multiarray','numpy.core.numeric','numpy._core.numeric') and name in ('ndarray','dtype','_reconstruct','scalar','_frombuffer'):
   return super().find_class(module,name)
  if module=='collections' and name in ('OrderedDict','defaultdict'):return getattr(collections,name)
  if module=='builtins' and name in ('set','frozenset','slice','dict','list','tuple','int','float','str','bool'):return super().find_class(module,name)
  raise RuntimeError('UNSUPPORTED_PICKLE_GLOBAL:'+module+'.'+name)
def stat(p):
 s=p.stat();return {'size':s.st_size,'allocated':s.st_blocks*512,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns,'inode':s.st_ino}
def desc(v):
 if isinstance(v,np.ndarray):return {'type':'ndarray','shape':list(v.shape),'dtype':str(v.dtype)}
 if isinstance(v,(str,int,float,bool,type(None))):return v if not isinstance(v,str) or len(v)<400 else v[:400]+'...[TRUNCATED]'
 return {'type':type(v).__module__+'.'+type(v).__name__,'length':len(v) if hasattr(v,'__len__') else None}
diff=[];counts=collections.Counter()
def add(path,kind,a,b):
 counts[kind]+=1
 if len(diff)<100:diff.append({'path':path,'kind':kind,'old':desc(a),'new':desc(b)})
def compare(a,b,path='$'):
 if type(a)!=type(b):add(path,'type',a,b);return
 if isinstance(a,dict):
  ak,bk=list(a),list(b)
  if set(ak)!=set(bk):add(path,'keys',ak,bk)
  elif ak!=bk:add(path,'key_order',ak,bk)
  for k in ak:
   if k in b:compare(a[k],b[k],path+'/'+str(k))
 elif isinstance(a,(list,tuple)):
  if len(a)!=len(b):add(path,'length',a,b)
  for i,(u,v) in enumerate(zip(a,b)):compare(u,v,path+'/'+str(i))
 elif isinstance(a,np.ndarray):
  if a.shape!=b.shape or a.dtype!=b.dtype:add(path,'array_schema',a,b)
  else:
   try:eq=np.array_equal(a,b,equal_nan=True)
   except TypeError:eq=np.array_equal(a,b)
   if not eq:add(path,'array_values',a,b)
 elif isinstance(a,float) and np.isnan(a) and np.isnan(b):pass
 else:
  try:eq=bool(a==b)
  except Exception:eq=False
  if not eq:add(path,'value',a,b)
pre=[stat(old),stat(new)];ob,nb=old.read_bytes(),new.read_bytes();post=[stat(old),stat(new)]
pair={'scope':'FIRST_LOCKED_SCENE_PAIR_ONLY_NOT_ALL151_SEMANTIC_PROOF','identity':[x['recording_id'],x['actual_anchor_timestamp_us']],'old_path':str(old),'new_path':str(new),'old_sha256':hashlib.sha256(ob).hexdigest(),'new_sha256':hashlib.sha256(nb).hexdigest(),'expected_old_sha256':x['expected_sha256'],'before':pre,'after':post,'stable_during_read':pre==post}
try:
 compare(LimitedUnpickler(io.BytesIO(ob)).load(),LimitedUnpickler(io.BytesIO(nb)).load())
 pair.update(status='COMPARED',difference_counts=dict(counts),differences=diff,difference_display_truncated=sum(counts.values())>100,semantic_equivalence_authorized=False)
except Exception as exc:pair.update(status='DIAGNOSTIC_BLOCKED',error=type(exc).__name__+': '+str(exc))
out['first_pair_field_diagnosis']=pair
print(json.dumps(out,ensure_ascii=False))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=90)
assert q.returncode==0,q.stderr.decode()
doc=json.loads(q.stdout)
with (R/'FAILURE_DETAILS_READONLY_V2.json').open('xb') as f:f.write(q.stdout)
print(json.dumps({'server_time':doc['server_time'],'processes':doc['processes'],'test_openers':doc['test_openers'],'event_count':len(doc['test_events']),'first_pair':doc['first_pair_field_diagnosis']},indent=2,ensure_ascii=False))
