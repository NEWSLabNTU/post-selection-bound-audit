"""Static, restricted historical cache parsing; no NumPy/Torch/models/DB reads."""
import ast, collections, hashlib, io, json, pickle, pickletools, struct, time, zipfile, zlib
from pathlib import Path

TASK=Path('/mnt/c/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4')
WF=Path('/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master')
SF=Path('/home/thsxw/real-Skillformer')
VAE=Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master')

class Dtype:
 def __init__(self,kind,*args):self.kind=str(kind);self.byteorder='<'
 def __setstate__(self,state):self.byteorder=state[1]
class Array:
 def __setstate__(self,state):
  _,self.shape,self.dtype,self.fortran,self.data=state
OPAQUE_GLOBALS=set()
class Opaque:
 def __new__(cls,*args,**kwargs):return object.__new__(cls)
 def __init__(self,*args,**kwargs):self.args=args
 def __setstate__(self,state):self.state=state
def reconstruct(*args):return Array()
def frombuffer(buf,dtype,shape,order):
 x=Array();x.data=bytes(buf);x.dtype=dtype;x.shape=shape;x.fortran=order=='F';return x
def scalar(dtype,data):return dict(dtype=dtype.kind,data_sha256=hashlib.sha256(data).hexdigest())
class StaticUnpickler(pickle.Unpickler):
 def find_class(self,module,name):
  if module in ['numpy','numpy.core.multiarray','numpy._core.multiarray','numpy.core.numeric','numpy._core.numeric']:
   permitted={'ndarray':Array,'dtype':Dtype,'_reconstruct':reconstruct,'_frombuffer':frombuffer,'scalar':scalar}
   if name in permitted:return permitted[name]
  if module=='collections' and name=='OrderedDict':return collections.OrderedDict
  # Non-array map/geometry classes are inert placeholders. No module imported,
  # no original constructor or __setstate__ ever called; only labels are used.
  OPAQUE_GLOBALS.add(module+'.'+name)
  return Opaque
def load_bytes(b):return StaticUnpickler(io.BytesIO(b)).load()
def sha(b):return hashlib.sha256(b).hexdigest()

def npy_rows(path):
 b=path.read_bytes();assert b[:6]==b'\x93NUMPY'
 major=b[6];n=struct.unpack('<H' if major==1 else '<I',b[8:10] if major==1 else b[8:12])[0];offset=10 if major==1 else 12
 header=ast.literal_eval(b[offset:offset+n].decode());assert header['descr']=='<f4' and not header['fortran_order'] and header['shape'][1:]==(30,2)
 data=b[offset+n:];assert len(data)==header['shape'][0]*240
 return b,header,[data[i:i+240] for i in range(0,len(data),240)]

def main():
 wf_audit=json.loads((TASK/'outputs/data_expansion_audit_v1/WF_CACHE_TOKEN_AUDIT.json').read_text())
 usage=json.loads((TASK/'outputs/data_expansion_audit_v1/usage_sources.json').read_text())
 token_groups=collections.defaultdict(set)
 for r in wf_audit['records']:token_groups[r['token']].update(r['recordings'])
 for s in usage['mini_training']['data']['samples']:token_groups[s['scenario_token']].add(s['parent'])
 by_hash=collections.defaultdict(list);cache_meta=[]
 paths=[WF/'config/ex_list_nuplan_train.pkl',WF/'config/ex_list_nuplan_val.pkl',SF/'config/ex_list_nuplan_train.pkl',SF/'config/ex_list_nuplan_val.pkl',VAE/'temp_config/ex_list_nuplan_val.pkl']
 for path in paths:
  data=path.read_bytes();items=load_bytes(data);assert isinstance(items,list)
  records=[]
  for idx,item in enumerate(items):
   mapping=load_bytes(zlib.decompress(item)) if isinstance(item,bytes) else item
   arr=mapping['labels'];assert isinstance(arr,Array) and arr.shape in [(30,3),(30,2)] and not arr.fortran and arr.dtype.kind in ['f4','float32'] and arr.dtype.byteorder in ['<','=']
   stride=arr.shape[1]*4;assert len(arr.data)==30*stride
   xy=b''.join(arr.data[k*stride:k*stride+8] for k in range(30));h=sha(xy)
   tok=mapping.get('token',mapping.get('scenario_token'))
   if isinstance(tok,bytes):tok=tok.hex()
   row=dict(cache=str(path),index=idx,token=tok,recordings=sorted(token_groups.get(tok,set())),XY_SHA256=h)
   records.append(row);by_hash[h].append(row)
  cache_meta.append(dict(path=str(path),sha256=sha(data),samples=len(items),records=records,mtime_ns=path.stat().st_mtime_ns))
 npy=VAE/'traj_data/ego_trajs.npy';raw,header,rows=npy_rows(npy)
 match=[]
 for idx,row in enumerate(rows):
  h=sha(row);hits=by_hash.get(h,[]);groups=sorted(set().union(*(set(x['recordings']) for x in hits))) if hits else []
  match.append(dict(row=idx,XY_SHA256=h,matches=hits,possible_recordings=groups,unambiguous_recording=len(groups)==1))
 ordered=[]
 for prefix in [WF,SF]:
  selected=[c for c in cache_meta if c['path'].startswith(str(prefix)+'/config/')]
  selected.sort(key=lambda c:0 if c['path'].endswith('_train.pkl') else 1)
  hs=[r['XY_SHA256'] for c in selected for r in c['records']]
  ordered.append(dict(project=str(prefix),same_length=len(hs)==len(rows),exact_train_then_val_order=hs==[x['XY_SHA256'] for x in match]))
 stats=VAE/'z_stats.pt';b=stats.read_bytes()
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  entries=z.namelist();pk=[x for x in entries if x.endswith('data.pkl')];assert len(pk)==1
  ops=list(pickletools.genops(z.read(pk[0])))
  strings=[v for op,v,_ in ops if isinstance(v,str)]
  stats_meta=dict(path=str(stats),sha256=sha(b),entries=entries,pickle_string_fields=strings,source_provenance_field_present=any(any(w in s.lower() for w in ['manifest','dataset','recording','source','npy','cache']) for s in strings))
 # Copy only small OLD training artifacts for offline event parsing, not new data.
 dest=TASK/'outputs/source_provenance_followup_v2/received';dest.mkdir(exist_ok=True)
 copies=[]
 for source,name in [(npy,'VAE_ego_trajs.npy'),(stats,'z_stats.pt'),(VAE/'pth/trajectory_vae_8d_loss.csv','VAE_loss.csv')]+[(p,'WF_'+p.name) for p in (WF/'output/wayformer.1/version_0').glob('events.out.tfevents*')]:
  contents=source.read_bytes();assert len(contents)<1500000
  (dest/name).write_bytes(contents);copies.append(dict(source=str(source),local=name,sha256=sha(contents)))
 summary=dict(npy_rows=len(rows),matched_rows=sum(bool(x['matches']) for x in match),unmatched_rows=sum(not x['matches'] for x in match),unambiguous_recording_rows=sum(x['unambiguous_recording'] for x in match),possible_recordings=sorted(set().union(*(set(x['possible_recordings']) for x in match))),ordered_cache_comparison=ordered)
 print(json.dumps(dict(UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),npy=dict(path=str(npy),sha256=sha(raw),header=header,mtime_ns=npy.stat().st_mtime_ns),cache_metadata=cache_meta,npy_cache_matches=match,summary=summary,z_statistics=stats_meta,copied_old_artifacts=copies,opaque_globals=sorted(OPAQUE_GLOBALS),cache_deserialization='restricted symbolic array parser; other objects inert placeholders; no numpy/torch/model imports',new_recording_access=False,sealed_test_access=False,model_forward=False,training=False,historical_weight_to_actual_training_input_binding_not_inferred=True),ensure_ascii=False))

if __name__=='__main__':main()
