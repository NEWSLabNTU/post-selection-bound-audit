"""Offline synthetic callback exercise. No credentials, actual registrar storage, transport, training or scoring."""
import sys,os,runpy,contextlib,copy,math
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent))
from imports30 import *
assert __debug__ and sys.flags.isolated
fix=runpy.run_path('cl1329_keyan11/da29/r2/run_e2e_r3.py')
seeds=list(main.SEEDS);ident=reg.ident
class FakeBridge:
 def verify_original_release(self,*a):return True
 def verify_bound_evidence(self,*a):return True
class FakeParent:
 def __init__(self,*a):pass
 def complete(self):events.append('end')
class FakeLink:
 def __init__(self,registry,reading,*a):
  self.tables=set();self.used=set()
  self.private=NS(pin=reading['table_plan'],order=[],record=lambda k,i,x:ident(x))
 def bound_table(self,r,h,m,s,ck):
  self.tables.add(s);self.used.add(s);self.private.order.append(s)
class Synthetic(reg.Registrar):
 def __init__(self,g,tag,plans,cfg,main,*args,**kw):
  self.g,self.plans,self.pin,self.cfg=g,plans,ident(cfg),cfg
  self.phase='initial';self.done=[];self.active=None;self.main=main;self.handoff_before_truth=lambda:True;self.pid=os.getpid()
 def check(self):assert self.pin==ident(self.cfg)
 def commit(self,k,b):
  assert k not in journal
  journal[k]=b;events.append(k);self.phase=k;self.chain=ident(b)
 @contextlib.contextmanager
 def reserve_original(self,p,s,scope):
  yield NS(source_sha256=self.g['sources'][str(s)],read=lambda s,w:None)
windows=['synthetic'+str(i) for i in range(5858)]
def run(case,passing):
 global events,journal
 events=[];journal={}
 def mutate(s,i,row):
  if s==seeds[0] and i==4:
   if case=='illegal':row['F0-29']['S_action']=['R',9999,1]
   if case=='missing':del row['F0-29']['S_abstain']
   if case=='flag':row['F0-29']['S_abstain']=True
 products,j=fix['t1_inputs']('DenseTNT',{s:s in passing for s in seeds},mutate=mutate)
 for p in products:
  for r in p['scenes']:
   for k in 'slots outside winner U32 lexical top1 mode_ade minADE6 action_ade abstain alignment donor_indices F0-36-weight6'.split():r[k]=None
 ref=tables21.t1(products,j,1e-9)
 def joint(model,ps,parts):
  assert [{k:v for k,v in p.items() if k not in ('binding','rows','components')} for p in ps]==products
  assert all(p['binding']==pin and len(p['rows'])==len(p['components'])==64 for p in ps)
  def row(ss):
   def stat(k):
    x=math.fsum(j['per_seed'][str(s)]['views']['F0-29'][k]['point'] for s in ss)/len(ss) if k in ('W1','W2','W4') else 0.
    return dict(point=x,A95=[x,x],undefined=0,state='A' if len(ss)>1 and k in ('W1','W2','W3','W4') else None)
   return {k:stat(k) for _,k in paper.COLUMNS}
  per={s:row([s]) for s in passing};pooled=row(passing) if len(passing)>1 else None
  return dict(status=("archive only" if not passing else "seed only" if len(passing)==1 else "joint"),model=model,passing=passing,gates=[p['gate'] for p in ps],n_passing=len(passing),label='synthetic',delta_mm=0.,
    per_seed={str(s):{'views':{'F0-29':r}} for s,r in per.items()},views={'F0-29':pooled},_private_decomp=dict(per=per,joint=pooled))
 approval=dict(ruling=H(b'fixture'),accepted_K6=H(b'synK'),T1_private=H(b'synP'))
 cfg=dict(scope='T1',model='DenseTNT',train_sha=reg.REF,code=main.code(),source=base.ACTIVE,clearance=approval['ruling'],positive_control=approval['accepted_K6'],ledgers={str(s):None for s in seeds},folds=ident([[w,main.common.fold_of(w)] for w in windows]))
 pin=ident(cfg)
 common=dict(model='DenseTNT',reader_scope='T1',configuration=pin,seeds=seeds,refs=reg.REF,builds={},main_builds={},closes={},tables={},pair={},pins=site.PINS,weights={str(s):site.WEIGHTS[s] for s in seeds},max_table_bytes=1,through_B3=False,payload_only='restricted-calibration',transport='DenseTNT-C18-pc-memory',direct=False,pc_decrypt=False,pc_persist=False,public_check=H(b'fake'),attempt='synthetic')
 src=dict(common,host='118',stage='B2-private-link');dst=dict(common,host='241',stage='table-consumer')
 if case=='wrong_pair':src['pair']={'bad':1}
 reading=dict(scope='T1',model='DenseTNT',B5=base.B5,B4=base.CLOSE,activation=base.ACTIVE,B1_closes=base.FAMILY,ruling=approval['ruling'],configuration=pin,table_plan=ident(dst),attempt='synthetic')
 obs=dict(host='241',user='thsxw');plans=[src,dst,reading]
 g=dict(approval,sources={str(s):H(str(s).encode()) for s in seeds},expires_ns=__import__("time").time_ns()+120*10**9,registrar=reg.code(reg),layout=entry.LAYOUT,callbacks=reg.PINS,bridge_registry=reg.code(sys.modules[__name__]),observed=ident(obs),K6_decision='accepted',K6_groups=106 if case=='short' else 107,private_scope='T1',approval=ident(approval),plans=list(map(ident,plans)))
 out=dest/case
 def score(model,s,*a):
  for w in windows:a[-2].read(s,w)
  return copy.deepcopy(products[seeds.index(s)]),{}
 def bind(*a,**kw):return [],{s:(NS(checkpoint=None),{}) for s in seeds}
 def trace(frame,event,arg):
  if event=='call' and frame.f_code in functions:events.append(functions[frame.f_code])
 functions={f.__code__:f.__module__+'.'+f.__name__ for f in [parent.consume241,site.consume241,link.read,same.k31,main.execute,main.accepted,paper.build,t1_receiver29.receiver,reg.Registrar.receive_primary_once,reg.Registrar.receive_supplement_once,paper29.safe]}
 with patch.multiple(reg,Registrar=Synthetic,socket=NS(gethostname=lambda:'newslab-server-241'),os=NS(getpid=os.getpid,getuid=lambda:1000090,geteuid=lambda:1000090)),patch.object(parent,'Parent',FakeParent),patch.object(site,'original',lambda h:None),patch.object(link.d,'ReaderLink',FakeLink),patch.multiple(main,scoring=score,joint=joint,bind=bind,disclosure=lambda j:{}):
  sys.setprofile(trace)
  try:
   reg.run241(grant=g,authenticated_pin=ident(g),approval=approval,k6_acceptance=b'synK',private_release=b'synP',layout=layout,root=root,main=main,paper=paper,same=same,parent=parent,tables=tables21,gain=gain20,entry=entry,receiver=base,bridge_registry=FakeBridge(),plans=plans,observed=obs,offers=None,leg_fds=None,cfg=cfg,source=None,fd=None,out=out,handoff_before_truth=None)
  except (RuntimeError,ValueError) as exc:
   assert case in ('wrong_pair','short') and 'reader' not in journal and not out.exists()
   print(case,'blocked',events,str(exc));return
  finally:sys.setprofile(None)
 assert case not in ('wrong_pair','short') and events[-1]=='complete' and all(events.count(k)==(3 if k.endswith('.accepted') else 1) for k in functions.values())
 primary=journal['primary'];text=journal['supplement']['tsv']
 refreg=fix['Registrar']()
 rows=tuple(r for label,r in primary['rows'])
 assert base.receiver(reading,approval,refreg)('T1',pin,'DenseTNT',tuple(passing),rows,ref)
 assert refreg.primary==primary['rows'] and fix['first18'](text)==refreg.text.splitlines()
 head,body=fix['table'](text);assert len(head)==33
 at=head.index('D_A_mm')
 if case in ('illegal','missing','flag'):
  assert ident(primary)==baseline and [bool(r[at]) for r in body]==[False,True,True,False]
 else:
  assert all(r[at] for r in body)
  for r,s in zip(body,passing):assert abs(float(r[at])-fix['plain'](fix['DATA'][s])['D_A'])<1e-6
 (dest/(case+'.tsv')).write_text(text)
 print(case,len(rows),len(body),ident(primary),H(text.encode()),[r[-1] for r in body])
 if case=='all':print(events)
 return ident(primary)
dest=A/sys.argv[1];assert dest.parent==A and dest.name.startswith('syn_');dest.mkdir()
baseline=run('all',seeds)
for key in ['illegal','missing','flag','wrong_pair','short']:run(key,seeds)
run('two',seeds[:2]);run('one',seeds[:1]);run('none',[])
print('PASS synthetic only')








