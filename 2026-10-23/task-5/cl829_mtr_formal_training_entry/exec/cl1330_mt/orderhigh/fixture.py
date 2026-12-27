"""PC scaled synthetic only. Real editor, H/controls, order, readback, O/Q checks. No host."""
from pathlib import Path
import ast,sys,os,types,json,numpy as np,time,hashlib,io
D=Path(__file__).resolve().parent;T=D.parents[3]
sys.path[:0]=[str(D),str(T/'cl131_post_seed2_tools/tools'),str(T/'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work')]
sys.modules["resource"]=types.ModuleType("resource")
import install,supervisor as S
from cl131.common import *
import editor
def extract(path,names):
 v=ast.parse(path.read_bytes());v.body=[n for n in v.body if getattr(n,'name','') in names]
 exec(compile(v,str(path),'exec'),globals())
extract(T/'cl131_post_seed2_tools/tools/cl131/ledger.py',{'load_shard','action_table'})
extract(Path(editor.__file__).with_name('entry.py'),{'readback','prediction_view','run_window'})
upstream_ledger=entry=b=sys.modules[__name__]
extract(D.parents[1]/'label_free_throughput_20261206/womd/gpu0_a0016_20261209/womd_throughput_gpu0.py',{'ledger_window','noise_n2_window','noise_stream','Budget','bitwise_equal'})
N2_EPSILONS=(.01,.1);NOISE_SEED=20261117;NOISE_EXP={'n2':2}
SEED=20261006;now=time.time;utc=lambda:time.strftime('%Y-%m-%dT%H:%M:%S',time.gmtime());FRAME={};torch=None;n2_perturb=None
WINDOW_FIELDS=('center_objects_world','track_index_to_predict','map_center')
import highest_order as h
from highest_order import enc,put,sha,NS
import worker as w
base=D.parent/('order_fixture_'+str(time.time_ns()))
base.mkdir();inputs=base/'inputs';inputs.mkdir()
items=[];chosen=[];rows=[];cache={}
for k in range(32):
 nv=9 if k==31 else 32
 nc=29 if not k else 23 if k==30 else 0 if k==31 else 10
 meta=dict(window_id='synthetic'+str(k),slot_ids=list(map(str,range(nv)))+[None]*(32-nv),target_id='0',
    cand_ids=['c'+str(i) for i in range(nc)],noise_window_index=k,frame=FRAME)
 arrays={};m=len(editor.enumerate_actions(meta['slot_ids'],meta['cand_ids']))
 for prefix,n in [('s0_',32),('cand_',nc)]:
    for name,shape in zip(AGENT_FIELDS,[(n,1,2),(n,1),(n,1,2),(n,2)]):
        x=np.zeros(shape,bool if name.endswith('mask') else np.float32)
        x[:nv if prefix=='s0_' else nc]=True
        arrays[prefix+name]=x
 for f,x in zip(WINDOW_FIELDS,[np.zeros(10,'f'),np.array(0,np.int64),np.zeros(3,'f')]):arrays['w_'+f]=x
 buf=io.BytesIO();np.savez(buf,**arrays)
 key=str(k)+'.npz';pin=put(inputs/key,buf.getvalue())
 cache[k]=(meta,arrays,pin,0)
 items.append(dict(file=key,sha256=pin,meta=meta))
 chosen.append(dict(npz_sha256=pin,n_actions=m,window_id=meta['window_id'],formal_batches=[min(m-i,128) for i in range(0,m,128)]))
 rows.append(dict(window_id=meta['window_id'],n_actions=m,k=k))
assert sum(x['n_actions'] for x in rows)==11603
w.W=h.W=32;h.PICKS=tuple(range(32));h.o.b=b
w.DATA=put(inputs/'INPUT.json',enc(dict(windows=items,producer='fixture')))
w.SEL=put(inputs/'SELECTION.json',enc(dict(windows=chosen)))
def load_window(i,item):return cache[item['meta']['noise_window_index']]
def s4b_check(*_):return dict(verdict='pass')
def forward(part,arrays,meta):
 n=len(part['obj_trajs']);vals=part['obj_trajs'][:,1,0,0]
 x=np.broadcast_to(vals[:,None,None,None],(n,64,30,2)).copy()
 return dict(traj=x,kept_traj=x[:,:6],kept_ids=np.tile(np.arange(6,dtype=np.int64),(n,1)),top1=np.zeros(n,np.int16),probs=np.ones((n,64),'f')/64)
w.links=lambda *args:NS(receipt='fixture',pins={})
w.MAIN={'06':(base/'F',base/'C')}
def source(s,role,t):
 d=w.MAIN[s][role=='certificate'];d.mkdir()
 head=dict(model=dict(seed=SEED,checkpoint_sha256='synthetic'),packing=role,batch_size=128 if role=='formal' else 1,code={},input_producer='fixture',frame=FRAME,cache_header_sha256=w.DATA,window_order=[r['window_id'] for r in rows])
 t.pins['HEADER.json']=put(d/'HEADER.json',enc(head))
 return d,dict(training_entry={},training_record={}),head,rows
def reference(root,row,role,head):
 m,a,_,_=cache[row['k']]
 out,side=run_window(b,m,a,head['batch_size'])
 side['input_sha256']=cache[row['k']][2]
 return out,side
h.source=source;h.reference=reference;h.construct=lambda *a:(b,b,{},'fixture');h.high=lambda t:None
sys.modules['construct06']=NS(b=b)
h.V.verify.__defaults__=(w.DATA,)+h.V.verify.__defaults__[1:]
h.V.atomic0=h.V.atomic
# Scale denominator constants only in this process. The original module text is untouched.
def scale(mod,fs):
 for f in fs:
    fun=getattr(mod,f);code=fun.__code__
    fun.__code__=code.replace(co_consts=tuple({148468:969,5858:32}.get(x,x) for x in code.co_consts))
scale(w,['produce','verify']);scale(S,['run'])
S.authenticate=lambda *_:{};S.guard=lambda *_:None;S.dest=lambda s:base/'output'
S.admission=lambda *a:dict(ready=True)
S.publish=lambda p,x:put(p,enc(x))
def launch(s,role,stage,phase,pin):
 os.environ['CUDA_VISIBLE_DEVICES']=''
 getattr(w,phase)(s,role,stage,inputs,lambda:None)
 return dict(rc=0)
S.launch=launch
S.read=lambda p:p.read_bytes()
grant=(T/'cl1330_keyan10/mt/primary30/grant06.json').read_bytes()
pkg=sha((D/'FILES').read_bytes())
payload=install.make('06',pkg,grant,sha(grant))
print('fixture',base.name,pkg,sha(payload),flush=True)
assert S.run('06',sha(grant))==0
print('PASS synthetic O + O_CERT 32 H each, 11603 + live and bit controls, 969 order each, entry.readback, V/Q and closure')
