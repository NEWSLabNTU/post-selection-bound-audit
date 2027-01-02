"""Read only the original MTR per-action scores, saved arm totals and menu keys. No score file is generated on the server."""
from pathlib import Path
import runpy, inspect
def stored(HERE):
    a=runpy.run_path(str(HERE/'AutoBot_private'/'table_a_from_saved_scores.py'))
    r5=(HERE/'out_in_split_r5.py').read_text(encoding='utf-8')
    draw=a['BANDS'].read_text(encoding='utf-8')
    pre="""import sys,json,math,os,numpy as np,hashlib,ast,types
from pathlib import Path
T=Path('/REDACTED/local_v2_43a871ef5570d4f24f1a4f49')
C=Path('/REDACTED/local_v2_f446e6785bf4ca0dc72de49c')
I=Path('/REDACTED/local_v2_ef14db45fbaf7954f80999d5')
def checked(data,sha):
 if hashlib.sha256(data).hexdigest()!=sha:raise SystemExit("digest mismatch")
 return data
S=types.ModuleType('out_in_split_r5')
exec("""+repr(r5)+""",vars(S))
m=S
def defs(path,sha,names):
 a=ast.parse(checked(path.read_bytes(),sha))
 a.body=[f for f in a.body if isinstance(f,ast.FunctionDef) and f.name in names]
 g=dict(np=np)
 exec(compile(a,str(path),'exec'),g)
 return types.SimpleNamespace(**g)
native=defs(C/'fit29/native.py','93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d',('need','menu'))
joint=defs(C/'fit29/joint.py','88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14',('need','band'))
common=defs(C/'common41.py','afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38',('registered',))
seeds=(20261006,20261007,20261008)
meta=[w['meta'] for w in json.loads(checked(I.read_bytes(),'a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390'))['windows']]
n=len(meta)
ids=hashlib.sha256(json.dumps([w['window_id'] for w in meta],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def read(s,arm,names):
 p=T/f'records_{s}'/'stage_01'/arm
 with p.open('rb',buffering=0) as f:
  h=json.loads(f.readline())
  a={}
  for name,shape in h['arrays']:
   count=math.prod(shape)
   if name in names:a[name]=np.fromfile(f,dtype='<f8',count=count).reshape(shape)
   else:f.seek(count*8,1)
 return h,a
ga=[];ch=[];ref=None;totals=[]
for s in seeds:
 h,g=read(s,'F_gain',('gain','replacements'))
 j,r=read(s,'F_statistics',('S_choice','S|F0','baseline','CG|F0','N6|F0'))
 totals.append(r)
 if ref is None:ref=h['index'];counts=g['replacements']
 m.need(h['seed']==j['seed']==s and ids==h['order_sha256'] and h['index']==ref==j['index'] and h['source']==j['source'] and np.array_equal(counts,g['replacements']),'3: original axes')
 ga.append(g['gain']);ch.append(r['S_choice'])
gain=np.stack(ga);pick=np.stack(ch).astype(int)
m.need(np.array_equal(pick,ch) and pick.shape==(3,n) and np.all(pick>=-1),'3: S axis')
ptr=np.r_[0,counts.astype(int).cumsum()]
m.need(ptr[-1]==gain.shape[1],'3: gain axis')
out=np.empty(ptr[-1],int);inn=np.empty_like(out)
for i,w in enumerate(meta):
 slots,outs=tuple(w['slot_ids']),tuple(w['cand_ids'])
 order={k:j for j,k in enumerate(sorted(outs,key=lambda k:k.encode()))}
 actions=[a for a in native.menu(slots,outs) if a[0]==2]
 lo,hi=ptr[i:i+2]
 axis=[(idx,slot,k) for idx,slot in enumerate(slots) if idx and slot is not None for k in outs]
 m.need(len(axis)==len(actions)==counts[i] and all((a[1],a[3],a[4])==b and outs[a[2]]==b[2] for a,b in zip(actions,axis)),'3: slot and candidate keys')
 out[lo:hi]=[a[1] for a in actions];inn[lo:hi]=[order[a[4]] for a in actions]
 rev={k:v for v,k in order.items()}
 m.need(all((int(x),slots[x],rev[y])==k for x,y,k in zip(out[lo:hi],inn[lo:hi],axis)),'3: independent axes')
z=dict(base_calibrated=np.zeros((3,n)),rep_calibrated=-gain,pick_S=pick,r_ptr=ptr,out_slot=out,in_cand=inn)
keep=np.ones(3,dtype=bool)
s,cal,n6,cg=[np.stack([r[key] for r in totals]).T for key in ('S|F0','baseline','N6|F0','CG|F0')]
M=common.registered(n)
"""
    return pre+inspect.getsource(a['draw_functions'])+'\nD=types.SimpleNamespace(**draw_functions('+repr(draw)+',np))\n'
