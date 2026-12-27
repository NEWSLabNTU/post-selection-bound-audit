"""PC-only synthetic windows; no dispatch or server paths."""
from pathlib import Path
import sys,hashlib,io,json
import numpy as np
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D/'exception30'),str(D)]
from exception30 import project as m,readback30 as entry,aggregate30
from pair139 import downstream as ds,metrics as met,evidence as ev,encode,digest,union_witness_for_future_windows as uni
print('manifest',digest((D/'exception30/FILES.tsv').read_bytes()))
items=[];chosen=[];fr=[];cr=[];blobs=[]
ids=[str(i) for i in range(5858)]
model=dict(seed=20261007,checkpoint_sha256='c'*64)
fh=dict(model=model,frame='fixture',packing='formal',batch_size=128,window_order=ids)
ch=dict(fh,packing='certificate',batch_size=1)
def row(i,n,sha):
 return dict(file='w/'+digest(ids[i].encode())[:24]+'.npz',window_id=ids[i],n_actions=n,sha256=sha)
def make(i):
 meta=dict(window_id=ids[i],noise_window_index=i,target_id='0',slot_ids=list(map(str,range(32))),cand_ids=['a','b','c','d'] if i else [])
 acts=ds.keys(meta);n=len(acts);posts=[]
 for kind,o,l in acts:
  a=meta['slot_ids'].copy()
  if kind:a.pop(o);a.append(meta['cand_ids'][l] if kind==2 else None)
  posts.append(a)
 batches=[min(128,n-j) for j in range(0,n,128)]
 w=dict(window_id=ids[i],n_actions=n,formal_batches=batches,npz_sha256='d'*64,L_mtr=len(meta['cand_ids']),n_valid=32,noise_window_index=i)
 item=dict(meta=meta,sha256=w['npz_sha256'])
 def arm(head):
  p=np.zeros((n,64),'<f4');p[:,0]=1
  y=np.zeros((n,64,30,2),'<f4')
  kept=np.tile(np.arange(6,dtype='<i8'),(n,1))
  if i and head is ch:
   p[-1,:2]=[0,1];kept[-1,:2]=[1,0];y[-1,1,0,1]=.003;y[0,18,5,0]=.002
  data=dict(probs=p,top1=p.argmax(1).astype('<i2'),traj=y,kept_ids=kept,kept_traj=y[np.arange(n)[:,None],kept],
   w_track_index_to_predict=np.array(0,'<i8'),w_center_objects_world=np.zeros(10,'<f4'),w_map_center=np.zeros(3,'<f4'))
  for j,(f,d) in enumerate([('a_type','i1'),('o_slot','<i2'),('i_index','<i4')]):data[f]=np.array([a[j] for a in acts],d)
  side=dict(meta,**model,packing=head['packing'],frame='fixture',n_actions=n,post_ids=posts,post_ids_sha256=list(map(ds.digest_json,posts)),tensor_sha256=['1'*64]*n,
            fixed_window_fields_sha256='b'*64,batches=batches if head is fh else [1]*n,input_sha256=item['sha256'])
  buf=io.BytesIO();np.savez(buf,side_json=np.frombuffer(encode(side),dtype=np.uint8),**data)
  b=buf.getvalue();return data,b,row(i,n,digest(b))
 x,fb,f=arm(fh);y,cb,c=arm(ch)
 union=list(uni(x,y))
 diag=encode(dict(k=i,window=ids[i],formal_sha256=f['sha256'],certificate_sha256=c['sha256'],counts=met.compare(x,y),above1=met.outliers(x,y),union=union,details=ev.witnesses(x,y,union)))
 fr.append(f);cr.append(c);chosen.append(w);items.append(item);blobs.append((fb,cb,diag))
make(0);make(1)
# First two use real NPZ decode, identity, original metrics and original diagnostic bytes.
# Other rows stub only payload operations, leave ordered review and final coverage untouched.
a,r=divmod(3150786-188,5856)
for i in range(2,5858):
 n=a+int(i-2<r);fr.append(row(i,n,'f'*64));cr.append(row(i,n,'c'*64))
 chosen.append(dict(window_id=ids[i],n_actions=n));items.append(None)
full=aggregate30.Census()
class Bridge:
 def push(self,*args):full.push(*args)
 def finish(self):return full.finish(2,188)
census=Bridge()
def seq():
 yield from blobs
 print('PASS first two synthetic NPZ pairs, full decoder, 188 actions, tail and union')
 assert full.out['windows']==2
 census.push=lambda *args:None
 ds.read_shard=lambda b,row,*args: (dict(a_type=np.array([],int),o_slot=0,i_index=0,w_center_objects_world=0,w_map_center=0,w_track_index_to_predict=0,n=row['n_actions']),
  dict(window_id=row['window_id'],n_actions=row['n_actions'],batches=[],tensor_sha256=[],post_ids=[],fixed_window_fields_sha256=''))
 met.schema=lambda *args:None
 stub=np.zeros(1)
 entry.prediction_view=lambda *args:dict(raw_xy_metres=stub,raw_probabilities=stub,minade6_xy_metres=stub)
 def counts(n):return dict(winner=[n,0.,0,0],ordered=[n,0.,0,0],all64=[n,0.,0,0],shared=[n,0.,0,0],flips=[],order=0,sets=0,event=0,Wmax=0.,Asum=0.)
 met.compare=lambda x,y:counts(x['n'])
 met.outliers=lambda *args:[]
 ev.witnesses=lambda *args:[]
 m.union_witness_for_future_windows=lambda *args:[]
 for i in range(2,5858):
  yield None,None,encode(dict(k=i,window=ids[i],formal_sha256=fr[i]['sha256'],certificate_sha256=cr[i]['sha256'],counts=counts(fr[i]['n_actions']),above1=[],union=[],details=[]))
original=entry.prediction_view
entry.prediction_view=lambda x,y: original(x,y) if "probs" in x else dict(raw_xy_metres=np.zeros(1),raw_probabilities=np.zeros(1),minade6_xy_metres=np.zeros(1))
out=m.project(entry,items,chosen,fh,ch,fr,cr,seq(),census)
assert out['summary']['actions']==3150786 and len(out['private_C'])==5858 and out['summary']['winner_changes']==1 and out['masks']==[0,0,0,1,0,0,1]
assert not out['release'] and out['C_exit']==1 and out['C_end']=='UNKNOWN'
print('PASS ordered coverage 5858 (5856 payload stubs), 3150786, masks',out['masks'],'release',out['release'])

