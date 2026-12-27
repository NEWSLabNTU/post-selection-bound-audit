"""CL1330 PC-only synthetic outer harness. Never imports an SSH wrapper or starts tmux.
Run under WSL python3 -IB from T5. Only local subprocess pipes, disposable fake roots,
mock signatures and historic credentials. No real records or data."""
import sys,os,time,hashlib,tempfile,resource,io,json,subprocess,traceback,runpy,copy,math,ast,base64,zlib
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
os.umask(0o077)
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
assert sys.flags.isolated and sys.dont_write_bytecode and __debug__
def isolate(evt,args):
 if evt in ('socket.connect','socket.bind','socket.getaddrinfo','os.system'):raise AssertionError(evt)
 if evt=='open' and str(args[0]).startswith(('/mnt/evo/','/mnt/renegade/','/home/thsxw/')):raise AssertionError('forbidden domain')
 if evt=='subprocess.Popen':
  assert args[0]==sys.executable and args[1][1:3]==['-IB',str(me)]
sys.addaudithook(isolate)
me=Path(__file__).resolve();A=me.parents[1]/'join30';tree=A/'tree';O=A/'outer30_r2'
U=Path.cwd()
hosts=('118','241');seeds=(20261006,20261007,20261008)
wire=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
sha=lambda b:hashlib.sha256(b).hexdigest()
H=lambda x:sha(wire(x))
def put(p,x):
 p.parent.mkdir(exist_ok=True,parents=True,mode=0o700)
 with p.open('xb') as f:f.write(x)
def load(p):return json.loads(p.read_bytes())
def file(p,x):put(p,wire(x))
def cli(op,h):return [sys.executable,'-IB',str(me),op,h,str(tmp)]
def root(h):return tmp/h/'SYNTHETIC_T1'
def ab(h):return root(h).parent/'DenseTNT_CL1312_AB'
def directory(f):return [f.stat().st_dev,f.stat().st_ino]
def fixdata():
 # Construct small 118 start, result, per-lane phase, exit, B3 ack and ledger records.
 import numpy as np
 from bridge import transfer as t,controller as c,origin as orig,plan07
 import activation24 as ac,registry_ab as ra,binding14 as bi
 from main_candidate_CL1318 import common
 from t1_receiver24 import FAMILY
 def record(p,x):
  raw=orig.canonical(x);put(p,raw);return sha(raw)
 train=tmp/'fake_train';out=train/'all';B=t.B2
 ticket=dict(id='DT-B2-CL1307-a02',manifest=B,roots=[[0,10]],wave=list(seeds))
 th=sha(orig.canonical(ticket));record(train/(th+'.json'),ticket)
 put(train/'issue-initial/rc',b'0\n')
 shared=dict(ticket=th,roots=ticket['roots'],manifest=B,seeds=list(seeds))
 start=record(out/'start',dict(shared,pid=90))
 ends={};rec={};builds={};acks={};records={};intakes={};anchors={};sigs={}
 for s in seeds:
  k=str(s);rec[k]={}
  buf=io.BytesIO();np.savez(buf,cuts=np.arange(1,10,dtype='<f8'),values=np.full((10,30,2),s,dtype='<f8'),support=np.full(10,5,dtype='<i8'))
  raw=buf.getvalue();put(train/('C_TRAIN_densetnt_%d.npz'%s),raw)
  build=dict(weight=t.WEIGHTS[s],generator=t.ACT,dd01=H('D'+k))
  builds[k]=sha(orig.canonical(build))
  for lane in (0,2):
   tag=k+'.'+str(lane);w=out/tag
   m=dict(pid=s+lane,parent=90,ticket=th,manifest=B,card=plan07.CARDS[0] if lane==0 else '')
   o=dict(bytes=36854*5845,sha=H(s)) if not lane else dict(prediction=H(s),independent=True,table=sha(raw))
   result=dict(seed=s,meta=m,output=o,build=build,events=['before_load','after_load','actual','end'] if not lane else [])
   for v in result['events']:record(w/v,dict(pid=m['pid'],uuid=m['card'],phase=v,build=build))
   ex=dict(pid=m['pid'],rc=0,result=sha(orig.canonical(result)))
   r=dict(exit=ex,result=result,spawn=m,entered=dict(meta=m))
   for key,obj in r.items():record(w/key,obj)
   ends[tag]=sha(orig.canonical(ex));rec[k][tag]=sha(orig.canonical(r))
  a=dict(seed=s,build=builds[k])
  g=dict(seed=s,root=c.ROOT,checkpoint=t.WEIGHTS[s],payload=H(s),footer_sha=H(['foot',s]),index_sha=H(['idx',s]),manifest_sha=H(['m',s]),source_anchor=a)
  records[H(g)]=g;intakes[k]=H(g);anchors[k]=H(a)
  acks[k]=dict(seed=s,payload=g['payload'],index=g['index_sha'],footer=g['footer_sha'],manifest=g['manifest_sha'],intake=H(g))
 complete=record(out/'complete',dict(shared,receipts=ends))
 for h in hosts:ab(h).mkdir(parents=True)
 src=ab('118');q=src/('DenseTNT-CL1312-'+ra.A)
 file(q/'begin',{})
 p=dict(anchors=anchors);close118=dict(end=dict(result=dict(plan=H(p))))
 file(src/'closed24',close118)
 for op,s in ra.steps(ra.A):
  row=dict(stage=ra.A,seed=s,step=op,plan=H(p))
  if op=='acknowledged':
   k=str(s);row.update(body=acks[k],hash=H(acks[k]))
   sigs[k]=dict(build=builds[k],B2_admin=sha(orig.canonical([start,complete,rec[k]])),anchor=anchors[k],intake=intakes[k],ack=H(acks[k]))
  file(q/(str(s)+'-'+op),row)
 dossier=dict(plan=p,evidence=dict(closes={k:dict(B1_build=r['build'],B2_build=r['build'],B2_admin=r['B2_admin']) for k,r in sigs.items()}))
 file(src/(bi.prefix(ra.A)+'dossier'),dossier);file(src/(bi.prefix(ra.A)+'parent'),dict(pin=H(dossier)))
 basis=dict(model='DenseTNT',roster=t.INDEX,cache_sha=c.reader.CACHE_SHA,features_sha=c.reader.FEATURES_SHA,
            native=str(c.reader.NATIVE),cache=str(c.reader.CACHE),features=str(c.reader.FEATURES),order_sha=H(windows),folds=H([[w,common.fold_of(w)] for w in windows]))
 p=dict(basis=H(basis),anchors=anchors,intakes=intakes,B1_closes=FAMILY)
 z=dict(plan=H(p),basis=H(basis),anchors=anchors,intakes=intakes,ledgers={k:dict(S0_F0_sha=H(k)) for k in acks})
 records[H(z)]=z
 binding=dict(owner=ac.OWNER24,B5=ac.RESULT,B3=ac.P3,B4=ac.P4,close=H(z),B1_closes=FAMILY,seeds=sigs)
 claim={'synthetic':True}
 event=dict(intent=H(claim),binding=binding,source='unified-B',private=False,scoring=False)
 file(ab('241')/ac.ACTIVE,event);file(ab('241')/ac.CLAIM,claim)
 file(tmp/'mock',dict(event=event,p=p,basis=basis,z=z,records=records,acks=acks,start=start,complete=complete,src=H(close118)))
windows=['synthetic'+str(i) for i in range(5858)]
J='cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
def envhost(h):
 r=root(h);b=r/'code'
 sys.path.insert(0,str(b))
 import leg24 as leg,admin24 as adm,worker24 as w
 adm.here=w.here=leg.here=lambda name:{h:r}[name]
 adm.interpreter=w.interpreter=lambda host,u:None
 adm.PY[h]=sys.executable
 w.ACTIVE=adm.ACTIVE=H(load(tmp/'mock')['event'])
 w.KIT=adm.KIT=sha(wire({}))
 return r,leg,adm,w
def stage(h,pc,code):
 # Parse the caller's own stage envelope. The shell/install & identity are not executed.
 script=pc.stage(h,code).decode().splitlines()
 hdr=ast.literal_eval(script[4].split('=',1)[1]);val=ast.literal_eval(script[5].split('=',1)[1])
 assert hdr[0]==h and hdr[2]==sha(val.encode()) and hdr[-1]==pc.u
 data=json.loads(zlib.decompress(base64.b32decode(val)))
 r=root(h);r.mkdir()
 for n,data64 in data.items():
  assert n in ('K6.accepted','T1.private','KIT24.json') or n.startswith('code/') and n[5:] in code
  put(r/n,base64.b64decode(data64))
 j=directory(ab(h));ch=sha(code['FILES.json']);ph=pc.PYHASH[h]
 u=dict(pc.u,host=h,code=ch,python=sys.executable,python_sha=ph,journal=j,host_identity=H([{'118':'newslab-118-server','241':'newslab-server-241'}[h],os.getuid(),j]),environment=H([ph,ch,j,h]),entry=sha(code['worker24.py']))
 file(r/'session',u);pc.note('stage'+h,u)
def failed(call,types=(ValueError,RuntimeError,FileExistsError)):
 try:call()
 except types:return True
 raise AssertionError('negative accepted')
class Proxy:
 def __init__(self,m,**kw):self.m=m;self.__dict__.update(kw)
 def __getattr__(self,k):return getattr(self.m,k)
def worker(h):
 r,leg,adm,w=envhost(h);b=r/'code'
 import dependencies24 as dep
 dep.bind=lambda:None
 w.available=lambda:128*2**30
 w.os=Proxy(os,statvfs=lambda p:NS(f_bavail=10**8,f_frsize=4096,f_favail=10**7))
 x=load(tmp/'mock')
 import pair24 as pair,custody24 as custody,activation24 as ac
 from bridge import parent19 as par,site18_pc as site,origin,reader,sealed
 pair.TRAIN=origin.TRAIN=tmp/'fake_train'
 origin.START_B2=pair.START_B2=x['start'];origin.COMPLETE_B2=pair.COMPLETE_B2=x['complete']
 ac.SRC=x['src'];ac.CLOSE=custody.CLOSE=H(x['z']);pair.ACTIVE_T1=H(x['event'])
 # Synthetic 241 prior B5 chain closes exactly at ac.original. Verify received event via pair.receiver241.
 ac.original=lambda fd:(x['event']['binding'],x['p'],x['basis'],x['z'],x['records'],{int(k):v for k,v in x['acks'].items()})
 site.socket=NS(gethostname=lambda:site.HOST[h]);site.pwd=NS(getpwuid=lambda u:NS(pw_name='thsxw'))
 par.os=Proxy(os,getuid=lambda:1000090,geteuid=lambda:1000090)
 # Local-only fixed-width mock signer, never original credentials.
 def sig(ep,msg):return hashlib.sha512(b'FAKE'+bytes.fromhex(ep.channel)+msg).digest()
 sealed.Endpoint.sign=sig;sealed.Endpoint.verify_peer=lambda ep,msg,s:s==sig(ep,msg)
 if h=='241':
  sys.path.insert(0,str(b/J))
  import main_candidate_CL1318 as main,paper1309 as paper,registrar24 as rr,provider24 as prov,t1_receiver24 as base
  base.ACTIVE=pair.ACTIVE_T1;base.CLOSE=ac.CLOSE
  # Model host-only attestations, leave filesystem owner checks on local account.
  rr.socket=prov.socket=site.socket
  def host_uid():
   caller=sys._getframe(1)
   return 1000090 if caller.f_code.co_name=='run241' or (caller.f_code.co_name=='check' and caller.f_lineno==hostline) else os.getuid()
  import inspect
  hostline=next(i for i,l in enumerate(Path(prov.__file__).read_text().splitlines(),1) if 'socket.gethostname()' in l)
  rr.os=prov.os=Proxy(os,getuid=host_uid,geteuid=host_uid)
  pins=[]
  def stub_meta(p,key):
   assert (r/'cpu-independent.done').is_dir() and (r/'reader-journal/reserve-20261006.done').is_dir()
   pins.append(key);return b'fixture'
  prov.bound_bytes=stub_meta
  prov.plan=lambda *a:list(enumerate(windows))
  prov.read_world=lambda rec:(True,None)
  fix=runpy.run_path(str(U/'cl1329_keyan11/da29/r2/run_e2e_r3.py'))
  passing=seeds
  products,j=fix['t1_inputs']('DenseTNT',{s:True for s in seeds})
  for p in products:
   for row in p['scenes']:
    for key in 'slots outside winner U32 lexical top1 mode_ade minADE6 action_ade abstain alignment donor_indices F0-36-weight6'.split():row[key]=None
  def bind(cfg,stack,*,dense):
   # Opening and grants checked. Native data reads and scoring are replaced.
   c=dense.cap
   assert c.verify_consumer_before_inputs(H(cfg),'T1',reader.INDEX,seeds)
   db={}
   for s in seeds:
    g=c.verified_consumer_grant(H(cfg),s,'T1')
    assert c.confirm_accepted_intake(s,g)
    dense.used.add(s);db[s]=(NS(checkpoint=g['checkpoint']),{})
   return [],db
  def score(model,s,ordered,db,binding,source,short):
   assert not short and pins==[prov.RELEASE,prov.INDEX,prov.CACHE]
   assert binding['calibration']['seed']==s
   for win in windows:assert source.read(s,win)==(s,win,True,None)
   return copy.deepcopy(products[seeds.index(s)]),{}
  def joint(model,ps,parts):
   assert len(parts)==3 and len(ps)==3
   def row(ss):
    def stat(k):
     a=math.fsum(j['per_seed'][str(s)]['views']['F0-29'][k]['point'] for s in ss)/len(ss) if k in ('W1','W2','W4') else 0.
     return dict(point=a,A95=[a,a],undefined=0,state='A' if len(ss)>1 and k in ('W1','W2','W3','W4') else None)
    return {k:stat(k) for _,k in paper.COLUMNS}
   per={s:row([s]) for s in seeds};pooled=row(seeds)
   return dict(status='joint',model=model,passing=seeds,gates=[p['gate'] for p in ps],n_passing=3,label='3 of three registered seeds pass',delta_mm=0.,
     per_seed={str(s):{'views':{'F0-29':v}} for s,v in per.items()},views={'F0-29':pooled},_private_decomp=dict(per=per,joint=pooled))
  main.bind=bind;main.scoring=score;main.joint=joint;main.disclosure=lambda j:{}
 tag=H(load(r/'session'))
 failed(lambda:w.valid(dict(load(r/'session'),K6_groups=106)))
 failed(lambda:w.valid(dict(load(r/'session'),scope='E9')))
 failed(lambda:w.valid(dict(load(r/'session'),prior='spent')))
 try:w.run(h,tag)
 except BaseException as e:
  leg.mark(r/'fault',dict(kind=type(e).__name__,at=time.time_ns()))
  raise
def sub(op,h):
 r,leg,adm,w=envhost(h);tag=H(load(r/'session'))
 if op=='leg':
  try:leg.main(h,tag)
  except BaseException as ex:
   leg.mark(r/'leg-fault',dict(error=type(ex).__name__));raise
 else:
  adm.resource=resource
  def pop(cmd,**kw):
   assert cmd[2:]==[str(r/'code/worker24.py'),h,tag]
   return subprocess.Popen(cli('worker',h),**kw)
  adm.subprocess=Proxy(subprocess,Popen=pop)
  sys.exit(adm.outer(h,tag))
def test():
 sys.path[:0]=list(map(str,(O,tree,tree/J,A)))
 import pc24 as pc,admin24 as adm,worker24 as w,leg24 as leg,activation24 as ac
 from tree import relay19 as relay
 from bridge import reader
 fixdata()
 assert sha((A/'outer30_r2.json').read_bytes())=='eda33294a258ab7732027bd357c36e9c4294b4bc3a2b075e343be03eee7391ec'
 inputs=load(A/'FILES.json')
 work=tmp/'pc';work.mkdir();pc.WORK=work
 ev={n:('SYNTHETIC ONLY '+n).encode() for n in 'owner request review accepted_K6 T1_private unspent_proof site_proof provenance'.split()}
 now=int(time.time());pairs={str(s):H(['synthetic',s]) for s in seeds}
 grant=dict({k:sha(v) for k,v in ev.items()},ruling=sha(ev['owner']),exclusive=True,unspent=dict.fromkeys(hosts,True),prior='unspent',
  K6_decision='accepted',K6_groups=107,scope='T1',private_scope='T1',model='DenseTNT',attempt='DenseTNT-CL1330-T1-synthetic-only',
  paper_scope='DenseTNT-T1-internal-primary8-supplement33',tree=pc.MANIFEST,threads=1,rss_gib=32,pairs=pairs,B5=ac.RESULT,bundle=H(load(A/'outer30_r2.json')),activation=w.ACTIVE,
  links=inputs['LINKS.tsv'],layout=inputs['LAYOUT.tsv'],registrar=inputs['registrar24.py'],provider_code=inputs['provider24.py'],
  reader_sha=reader.READER,refs=inputs[J+'/train_refs.json'],not_before_ns=now*10**9,issue_by=now+28,handoff_by=now+42,
  expires_ns=(now+70)*10**9,site_until_ns=(now+75)*10**9,terminal_by=now+80,seconds=55,peak_bytes=32*2**30,reserve_bytes=0,
  cpus=sorted(os.sched_getaffinity(0)),disk_needed=10**6,remaining_quota=10**7,inode_needed=100)
 def check(path,pin):
  p=path.resolve()
  if p.parent==A/'evidence30':
   assert sha(ev[p.name])==pin;return ev[p.name]
  if p==pc.X/'KIT24.json':return wire({})
  if p.is_relative_to(A):return before(p,pin)
  assert p.name in ('transport.py','n0_118.py','ssh_log.py','stdout.txt','pipes_pc.py')
  return b'MOCK'
 before=pc.check;pc.check=check
 old={str(s):H(['old',s]) for s in seeds}
 pc.take=lambda path,pin:dict(pairs=old)
 pc.u=dict(grant,pairs=old);assert failed(pc.verify)
 pc.u=grant
 pc.code=pc.verify()
 pc.u['activation']=adm.ACTIVE=w.ACTIVE=H(load(tmp/'mock')['event'])
 adm.KIT=sha(wire({}))
 pc.note('permit',grant)
 for h in hosts:
  assert load(A/('outer30_r2_'+h+'.json'))==json.loads(pc.code[h]['FILES.json'])
  stage(h,pc,pc.code[h])
  adm.PY[h]=sys.executable
 adm.here=lambda h:root(h);adm.interpreter=lambda *args:None
 os.environ.update(TMUX='SYNTHETIC',TMUX_PANE='%0')
 jobs={};negative=[]
 def start(args,**kw):
  h=args[-2];assert args[-3]=='outer' and h not in jobs
  jobs[h]=subprocess.Popen(cli('outer',h),stdin=subprocess.DEVNULL)
  return str(jobs[h].pid)
 adm.subprocess=Proxy(subprocess,check_output=start)
 def admin(h,op,doc):
  tag=H(pc.cached('stage'+h))
  if op=='arm':
   assert failed(lambda:adm.admin(h,op,tag,dict(doc,reader=H('wrong'))))
   assert not (root(h)/'go').exists();negative.append('wrong reader '+h)
  if op=='detach':
   assert failed(lambda:adm.admin(h,op,tag,dict(doc,source_rc=1)))
   assert not (root(h)/'relay-accepted').exists() and not (root(h)/'reader-journal/reserve-20261006').exists()
   negative.append('bad source exit before reserve')
  ans=adm.admin(h,op,tag,doc);pc.note(op+h,ans)
  return ans
 pc.admin=admin
 class Local(relay.MemoryOnly):
  def __init__(self,js,digest,end,outer):
   assert [sha(relay.relay.canon(p.args)) for p in js]==digest
   self.jobs,self.until,self.outer,self.used,self.finished=js,end,outer,False,False
 def commands():
  args={h:cli('leg',h) for h in hosts}
  return NS(MemoryOnly=Local),args,{h:sha(relay.relay.canon(v)) for h,v in args.items()}
 pc.commands=commands
 try:
  for h in hosts:admin(h,'start',dict(session=H(pc.cached('stage'+h))))
  g=pc.draft();pc.bound(g,H(g));go=pc.cached('proposed')
  assert failed(lambda:pc.issue(dict(go,reader=H('wrong')))) and not (work/'issue.json').exists()
  pc.issue(go)
  assert failed(lambda:pc.issue(go),(FileExistsError,))
  print('synthetic rejection',negative,'+ K6=106/E9/spent, stale pair, changed GO, second GO')
  assert all(j.wait(timeout=12)==0 for j in jobs.values())
  final=admin('241','exit',dict(go=H(go)));assert final['status']=='closed'
  assert failed(lambda:adm.admin('241','exit',H(pc.cached('stage241')),dict(go=H('wrong'))))
  assert final['exit']['rc']==0 and final['returned']['release'] is False
  print('handoff',pc.cached('binary-exits'),pc.cached('transfer118')['exit']['rc'],final['exit']['rc'],final['detach']['pid'],final['exit']['pid'])
  assert final['exit']['pid']==final['detach']['pid']
  journal=root('241')/'reader-journal';previous=go['reader']
  for name in ['begin','reader',*(k+'-'+str(s) for s in seeds for k in ('reserve','accepted','closed')),'primary','supplement','complete']:
   line=leg.read(journal/name);assert (journal/(name+'.done')).is_dir() and line['stage']==name and line['previous']==previous
   previous=H(line)
  assert previous==final['returned']['receipt']
  print('complete',previous,'first-reserve',H(load(journal/'reserve-20261006')),'main',len(load(journal/'primary')['body']['rows']),'supplement',len(load(journal/'supplement')['body']['tsv'].splitlines())-1)
  import summary30 as report
  body=final['paper']
  assert body['primary']==load(journal/'primary')['body']
  lines=load(journal/'supplement')['body']['tsv']
  assert body['supplement']['fields']==lines.splitlines()[0].split('\t') and len(body['supplement']['rows'])==4
  assert all(len(row)==33 and row[-1]=='same_read' for row in body['supplement']['rows'])
  sentinel='PRIVATE_DO_NOT_RETURN'
  assert not any(key in wire(body) for key in (b'scenes',b'locators',b'journal',b'checkpoint',b'seed.json',b'claim'))
  m=copy.deepcopy(body['primary']);m['rows'][0][1][1]=sentinel
  assert failed(lambda:report.primary(m))
  r=root('241');u=load(r/'session');assert failed(lambda:report.project(r,dict(u,paper_scope='E9'),go,final['returned']))
  assert failed(lambda:report.project(r,u,dict(go,reader=H('other')),final['returned']))
  # Simulate a separately authenticated but malformed supplemental record.
  def changed(tsv):
   sup=leg.read(journal/'supplement');done=leg.read(journal/'complete')
   sup['body']['tsv']=tsv;done['previous']=done['body']['supplement']=H(sup)
   alt={'complete':done,'supplement':sup}
   with patch.object(report,'read',lambda p:alt[p.name] if p.name in alt else leg.read(p)):
    ans=report.project(r,u,go,dict(final['returned'],receipt=H(done)))
   assert ans['primary']==body['primary'] and sentinel.encode() not in wire(ans)
   return ans['supplement']
  assert changed(lines+sentinel+'\n') is None
  split=[x.split('\t') for x in lines.splitlines()]
  for j in (1,4):split[j][18:]=['']*14+['absent:'+sentinel]
  redacted=changed('\n'.join('\t'.join(row) for row in split)+'\n')
  assert [r[-1] for r in redacted['rows']]==['absent','same_read','same_read','absent']
  assert all(cell is None for j in (0,3) for cell in redacted['rows'][j][18:32])
  assert any(v<0 for row in body['supplement']['rows'] for v in row[3:29])
  print('restricted',H(body),'main unchanged 32 supplement 4 x 33, negative retained, bad scope/reader/label rejected, malformed supplement isolated, free text suppressed')
 finally:
  for j in jobs.values():
   try:j.wait(timeout=4)
   except subprocess.TimeoutExpired:pass
  for h in jobs:
   f=root(h)/'private.out'
   if f.exists() and f.stat().st_size:print(h,f.read_text()[-1900:])
if __name__=='__main__':
 if len(sys.argv)==1:
  with tempfile.TemporaryDirectory(prefix='cl1330_synthetic_',dir='/tmp') as folder:
   tmp=Path(folder)
   test()
   print('PASS offline synthetic only')
 else:
  op,h,folder=sys.argv[1:];tmp=Path(folder)
  assert tmp.parent==Path('/tmp') and tmp.name.startswith('cl1330_synthetic_') and h in hosts
  if op=='worker':worker(h)
  else:sub(op,h)
