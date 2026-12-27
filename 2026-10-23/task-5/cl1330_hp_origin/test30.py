"""Synthetic only, with temporary external SQLite transactions and toy cache."""
from pathlib import Path
from types import SimpleNamespace as NS
import os,sys,sqlite3,json,tempfile,copy,ast
from unittest.mock import patch
from dataclasses import asdict
D=Path(__file__).resolve().parent
T=D.parent
H=T/'cl1005_multi_object_autobot_dev/heldout_port'
sys.path[:0]=[str(D/'q6'),str(H/'cl1252_q6_offline')]
if os.name=='nt':sys.modules['resource']=NS()
import ho_label as E, ho_reader as R, q6 as Q, site_entry as S,accounting_service as A,fixture as fx, supplement30 as B,numpy as np
from q6 import canonical as wire,digest as h
if os.name=='nt':
 import posixpath
 S.os=NS(path=posixpath,getpid=os.getpid)
def reject(fn):
 try:fn()
 except (RuntimeError,Q.Stop,TimeoutError,E.U.Refused,ValueError,sqlite3.IntegrityError):return
 raise AssertionError('unexpected success')
def scenario(case,tmp):
 root='/invented/ordinary/root'
 def put(name,data):
  p=tmp/name;p.write_bytes(data);return str(p)
 fake=b'toy'
 toy=put('toy.bin',fake)
 ok=put('approval',fake)
 put('WINDOWS.jsonl',fake)
 mh=h(b'seal')
 raw=('seal_manifest_sha256: '+mh+'\nheldout_h5_sha256: '+h(fake)+'\n').encode()
 rel=put('release',raw)
 tm='2026-12-20 00:00:00 +0800'
 line='- 第 2 条前半 | PC 时刻 %s | 241 时刻 %s | 放行单 %s | 读取器 %s | 封存清单 %s | 目的 %s'%(tm,tm,h(raw),R.own_sha256(),mh,R.PURPOSE_HELDOUT)
 put('release.start_line',line.encode())
 r=dict(mode='real',run_dir='/invented/ordinary',run_root=root,parent_sha256=h(b'p'),evidence_program_sha256=h(b'e'),config_sha256=h(b'cfg'),release_sha256=h(raw),shared_log_start_line_sha256=h(line.encode()))
 p=Q.Plan(h(b'run'),h(raw),h(fake),'/invented/retained',root+'/WRITE_RECEIPT.json',(root,),S.EXTENDED)
 b=S.Binding(h(b'id'),p.run,os.getpid(),'toy','/invented/ordinary_launch/20261220T000000',wire(r),h(b'bundle'),'A',h(wire(asdict(p))))
 sig=[fx.owner.sign(wire(dict(domain='CL1230-Q6-v1',plan=asdict(p),op=op,count=1,target=dest,expiry='2027-06-30'))) for op,dest in [('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')]]
 db=sqlite3.connect(tmp/'test.sqlite',isolation_level='IMMEDIATE')
 db.execute('PRAGMA foreign_keys=ON')
 db.executescript((T/'cl1294_autobot_service/service_schema.sql').read_text())
 log=[]
 class Store:
  def mkdir(self,path):
   assert path==p.leaf and counter.state('pending-mkdir')
   log.append('mkdir')
  def exclusive(self,path,data,state):
   assert counter.state('pending-exclusive') and path==p.leaf+'/WINDOW_ERRORS_MAIN.npz'
   log.append('exclusive')
   state.update(written=len(data),write_complete=True,file_sync=True,close_complete=True)
  def external(self,path,data):
   assert path==p.receipt
   self.sha=h(data)
 storage=Store()
 yes=lambda *args:True
 grant=NS(binding=b,plan=p,identity=b.identity,independent_run=p.run,signatures=sig,expiry='2027-06-30',owner_key=fx.owner,
  sign_counter=fx.issuer.sign,attest_peer=yes,verify_authority_and_clock=yes,verify_isolation_and_expiry=yes,
  check_closed_first_and_exclusive_second=yes,confirm_original_log_and_access_marker=yes,exterior_receipt_sha256=lambda _:storage.sha)
 counter=A.Counter(db,grant)
 class Channel:
  def start(self,msgs):
   log.append('start')
   if case=='refuse':raise Q.Stop()
   result=counter.start(None,msgs)
   if case=='lost':raise TimeoutError
   return result
  def link_reader(self,rec):
   log.append('linked')
   if case=='link':raise TimeoutError
   return counter.link_reader(None,rec)
  def reserve_once(self,msg,sign):
   out=counter.reserve_once(None,msg,sign)
   if case==json.loads(msg)['op']:raise TimeoutError
   return out
  def acknowledge(self,event):return counter.acknowledge(None,event)
 ac=A.Accounting(b,fx.issuer,Channel())
 s=Q.Session(p,Q.PinnedAuthority(fx.owner,fx.issuer,ac,fx.Policy()),sig,storage)
 s.preflight(p.purpose,root,p.order,p.release,caller_run=p.run)
 local=tmp/'ordinary'
 (local/'run').mkdir(parents=True)
 run=E.Run(NS(mode='standin',root=str(local),release=rel,config_sha=r['config_sha256'],shared_line=r['shared_log_start_line_sha256']),{})
 run.site=NS(binding=b,identity=b.identity)
 run.accounting=ac;run.session=s;run.event=lambda *a,**kw:None
 bd=R.Binding(h(fake),mh,h(fake),toy,h(fake),h(fake),tmp)
 cache=NS(cache_index=lambda _: (None,{'toy':{}}),load_window=lambda *a:({'window_id':'toy','h5_group':'invented'},{}))
 read=R.sha_file
 def traced(path,*a):
  if str(path)==toy:log.append('content')
  return read(path,*a)
 def ctor():
  log.append('ctor')
  return R.LabelReader.heldout(toy,str(tmp),h(fake),['toy'],ok,h(fake),rel,h(raw),E.prepared_log(run,R),tm,bd)
 begin=lambda:E.registered_reader(run,ctor)
 with patch.object(R,'_bound_modules',lambda:(None,cache)),patch.object(R,'sha_file',traced):
  if case in ('refuse','lost','link'):reject(begin)
  else:
   begin()
   if case=='pass':assert s.write(fake)['readback'] is False and counter.state('written')
   else:reject(lambda:s.write(fake))
   reject(lambda:s.write(fake))
  reject(begin)
 counts=[row[0] for row in db.execute('SELECT operation FROM counted ORDER BY sequence')]
 assert log[:1]==['start'] and log.count('start')==1
 if case in ('refuse','lost'):assert log==['start']
 elif case=='link':assert log==['start','ctor','linked']
 else:assert log[:4]==['start','ctor','linked','content']
 assert counts==([] if case in ('refuse','lost','link') else ['mkdir'] if case=='mkdir' else ['mkdir','exclusive'])
 assert log.count('mkdir')==int(case in ('exclusive','pass')) and log.count('exclusive')==int(case=='pass')
 print(case,log,counts)
 db.close()
for case in ('refuse','lost','link','mkdir','exclusive','pass'):
 with tempfile.TemporaryDirectory() as d:scenario(case,Path(d))
W=NS(registered_part=lambda d:{k:d[k] for k in ('point','day','cluster')})
want={k:{s:dict(point=1.,day=[0.,2.],cluster=[0.,2.]) for s in ['average',*map(str,B.g.SEEDS)]} for k in ('S-N6','N6-C-med')}
B.gate(W,want,want,E.differing_fields)
for k,v in want.items():
 for s,row in v.items():
  for field in row:
   bad=copy.deepcopy(want);bad[k][s][field]=None
   reject(lambda:B.gate(W,bad,want,E.differing_fields))
print('24/24 mismatches refused')
n=4817
pop=NS(n=n,keys=list(range(n)),vday=['d']*n,recording=['r']*n)
loss={s:{k:np.full(n,float(a)) for a,k in enumerate(('S','N6','C-med'))} for s in B.g.SEEDS}
sealed={s:dict(actions={'S':dict(acted=np.zeros(n,bool),ungated_row=np.full(n,-1))}) for s in B.g.SEEDS}
acts={s:[(None,None,[1])]*n for s in B.g.SEEDS}
out=B.supplement(pop,loss,want,sealed,acts)
assert out['contribution_mm']['average']['D_A']==0
assert B.split([-2.,1.],[True,False],[1,-1],acts[B.g.SEEDS[0]][:2],[.5,.5],-.5)==dict(D_A=-1.,T_off=.5,off_signed=.5)
reject(lambda:B.split([1.],[True],[3],[(None,None,[1])],[1.],1.))
del sealed[B.g.SEEDS[0]]['actions']['S']['acted']
assert B.optional(B.supplement,pop,loss,want,sealed,acts)['unavailable']=='missing_input'
print('supplement PASS negative, all abstain, menu off, invalid index, missing flag')
