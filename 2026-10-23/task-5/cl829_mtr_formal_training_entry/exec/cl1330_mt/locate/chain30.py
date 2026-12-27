"""PC synthetic delta, no site calls. Original-source CPU fixture, all case and deployment bytes in memory."""
from pathlib import Path
import sys,io,json,os,hashlib,time,ast
from unittest.mock import patch
w=Path(__file__).resolve().parent
sys.path.insert(0,str(w))
if os.name=='nt':
 sys.modules['resource']=type(sys)('resource')
 sys.modules['pwd']=type(sys)('pwd')
import dispatch30 as pc,outer30 as o,collect30 as rc
src=(w/'test_trace.py').read_text()
exec(compile(src[:src.index('phases=[]')],'tensor_fixture','exec'))
files=pc.package()
pkg=pc.sha(pc.enc({k:pc.sha(v) for k,v in files.items()}))
docs={k:(pc.mt/n).read_bytes() for k,n in [('request','DECISION_07B.md'),('owner','OWNER08P_r2.txt'),('handoff','DIAG07_HANDOFF.md')]}
docs['review']=b'synthetic only'
assert [pc.sha(docs[n]) for n in ['request','owner','handoff']]==[o.REQUEST,o.OWNER,o.HAND]
for k in ('06','07'):
 a=(w.parent/'link08prod/diag07receipt.out' if k=='07' else w.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log/10131_10.4.42.241/stdout.txt').read_text()
 assert all(h in a for h in s.PINS[k]) and s.ORIG[k][-1] in a
print('original target and receipt pins found in the two administrative receipts, no private reads')
def trial(seed,mode):
 now=time.time_ns()
 cmd,data=pc.make(seed,docs,pkg,'a'*64,now-10**9,now+900*10**9,300*10**9)
 install=cmd.split(b"<<'INSTALL'\n")[1].split(b'\nINSTALL\n')[0]
 assert ast.literal_eval(ast.parse(install).body[2].iter.func.value)==data
 assert b'\r' not in cmd and b'tmux new-session -d' in cmd and b'trap finish EXIT' in data['job.sh']
 compile(data['job.sh'].split(b"<<'RC'\n")[1].split(b'\nRC\n')[0],'finish','exec')
 order=pc.sha(data['order'])
 assert order.encode() in data['job.sh']
 events=[]
 def read(p,h=None):
  raw=data[p.name]
  assert h is None or h==pc.sha(raw)
  return raw
 def publish(n,x):
  assert n not in data
  data[n]=pc.enc(x);events.append(n)
  return pc.sha(data[n])
 def verify(k):
  assert k==seed
  return w/'TARGETS',pc.sha(data['TARGETS'])
 cases=[[i,0,4,[[3,dict(roles=[i],key=[0,0,0],frame=0,mode=0)]]] for i in range(3)]
 data['TARGETS']=pc.enc(cases)
 def take(p,h):
  events.append('USE')
  assert events[:2]==['START','USE'] and p.name=='TARGETS'
  return json.loads(read(p,h))
 inp,formal,cert=s.ROOTS[seed]
 fp={};raw={}
 def put(p,b):
  raw[p]=b;fp[str(p)]=pc.sha(b)
 items=[];chosen=[]
 for k in range(5858):
  items.append(dict(sha256='b'*64,meta=dict(window_id=str(k))))
  chosen.append(dict(n_actions=4,window_id=str(k),formal_batches=[4],npz_sha256='b'*64))
 for n,values_list in [('INPUT.json',items),('SELECTION.json',chosen)]:put(inp/n,pc.enc(dict(windows=values_list)))
 for root,packing in [(formal,'formal'),(cert,'certificate')]:
  token=int('202610'+seed)
  model=dict(seed=token,matmul_precision='highest',checkpoint_sha256='c'*64)
  put(root/'RUN_IDENTITY.json',pc.enc(dict(model=model,s4b=dict(verdict='pass'),input_sha256=fp[str(inp/'INPUT.json')],selection_sha256=fp[str(inp/'SELECTION.json')])))
  put(root/'HEADER.json',pc.enc(dict(model=model,cache_header_sha256=fp[str(inp/'INPUT.json')],packing=packing)))
  ledger=[]
  for k in range(3):
   p=root/('w/'+pc.sha(str(k).encode())[:24]+'.npz')
   side=dict(window_id=str(k),input_sha256='b'*64,seed=token,packing=packing,checkpoint_sha256='c'*64,batches=[4] if root==formal else [1]*4,post_ids=[[1]]*4,tensor_sha256=['a']*4)
   stream=io.BytesIO()
   arrays=values(4,root==cert)
   if mode=='bytes' and root==cert:arrays['probs'][:]=0
   np.savez(stream,**arrays,side_json=np.frombuffer(pc.enc(side),np.uint8),a_type=np.zeros(4,'i1'),o_slot=np.zeros(4,'<i2'),i_index=np.zeros(4,'<i4'))
   put(p,stream.getvalue())
   ledger.append(pc.enc(dict(file=p.relative_to(root).as_posix(),window_id=str(k),n_actions=4,sha256=fp[str(p)])))
  put(root/'LEDGER.jsonl',b''.join(ledger+[b'{}\n']*5855))
 def stable(p,h):
  assert pc.sha(raw[p])==h
  return raw.pop(p)
 def load(i,item):
  return dict(**item['meta'],slot_ids=[1],cand_ids=[],target_id=1),dict(s0_obj_trajs=np.zeros((1,2)),cand_obj_trajs=np.ones((1,2))),item['sha256'],None
 def gpu(seed,first):
  if mode=='busy':raise ValueError('busy')
  return {}
 fake=NS(entry=e,torch=None,load_window=load)
 def exists(p):return p.name in data
 with patch.multiple(o,locks=lambda k:None,resources=gpu,identity=lambda k:None,read=read,publish=publish),patch.multiple(s,verify_previous=verify,targets=take,model=lambda *a:(fake,Adapter()),previous=lambda k:fp,stable=stable,high=lambda t:None,save=lambda d,n,v:publish(n,v)),patch.object(os.path,'lexists',exists),patch.object(Path,'glob',lambda p,k:[w/n for n in files]),patch.object(os,'umask',lambda x:None):
  code=o.main(seed,order)
 data['EXIT']=('%d\n'%code).encode()
 with patch.object(rc.socket,'gethostname',lambda:s.ORIG[seed][0]),patch.object(os,'getuid',lambda:1000090,create=True),patch.object(Path,'exists',exists),patch.object(rc,'get',lambda d,n:data[n]):
  receipt=rc.receipt(seed,order)
 if mode=='busy':assert events==['HOLD'] and receipt['state']=='STOP'
 elif mode=='bytes':assert events==['START','USE','0_formal','0_certificate','HOLD'] and receipt['state']=='STOP'
 else:
  assert events==['START','USE']+[str(i)+'_'+n for i in range(3) for n in ('formal','certificate','clamp')]+['CLOSED']
  assert receipt['state']=='CLOSED' and all(r['clamp_layer']==1 and r['clamped_peak_mm']==0 for r in receipt['summary']['results'])
 print(seed,mode,receipt['state'],events)
for seed in ('06','07'):
 for mode in ('normal','busy','bytes'):trial(seed,mode)
print('FILES',pkg)

