"""Offline: historical administrative prefix read only. Only ephemeral synthetic tickets."""
import hashlib,sys,os,tempfile,sqlite3,json,io
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import asdict
from datetime import date
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey as Secret
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
D=Path(__file__).resolve().parent
T=D.parents[1]
Q=T/'cl1330_hp_origin'
H=lambda raw:hashlib.sha256(raw).hexdigest()
manifest=(Q/'ac2.tsv').read_bytes()
assert H(manifest)=='29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416'
for line in manifest.decode().splitlines():
 h,n=line.split('\t')
 assert H((Q/'ac2'/n).read_bytes())==h
for p,h in [(D/'authority30.py','ad342d954318fee435ce5165c16cd0b086bdac9232d8eda625729904dc522b55'),
 (D/'receiver30_r2.py','5117c6cb020102283febfac90630a3218177b8a0d2d353397925edef93bd2771'),
 (Q/'pc30_r2/relay30.py','8acf4e4be4d64a564cfa7f929d0d4ebc7d7b085d60571afc8160bd790b8fce74')]:
 assert H(p.read_bytes())==h
sys.path[:0]=list(map(str,(D,Q/'ac2',Q/'parent30_r2',Q/'pc30_r2')))
import authority30 as a,relay30 as link,q6,site_entry as s,receiver30_r2 as r
C=a.C
owner,request=(D/'OWNER.txt').read_bytes(),(D/'REQUEST.txt').read_bytes()
prior=(T/'cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md').read_bytes()
pins=a.approval(owner,request,prior,manifest)
print('administrative provenance matched',len(pins),len(prior),H(prior))
def pub(k):
 x=k.public_key()
 return NS(verify=x.verify,public_bytes_raw=lambda:x.public_bytes(Encoding.Raw,PublicFormat.Raw))
def reject(call):
 try:call()
 except (ValueError,RuntimeError,AssertionError):return
 raise AssertionError('failed closed test')
assert H((D/'pc_register30.py').read_bytes())=='0c4ee3fb91141a4b03de9aa71473663b4052a0f413c06195298e55fc3e235901'
import pc_register30 as pc
def trial(branch,crash=False):
 cfg=H(('synthetic config '+branch).encode())
 rel=H(a.release_bytes(cfg))
 run=H(b'fixture only');identity=H(b'synthetic PC order')
 ev=a.FORMAL+'_launch/20200101T000000'
 stamp='2020-01-01 00:00:00 +0800'
 line=f"- 第 2 条前半 | PC 时刻 {stamp} | 241 时刻 {stamp} | 放行单 {rel} | 读取器 {pins['ho_reader.py']} | 封存清单 {a.PRE} | 目的 {s.EXTENDED}"
 lineh=H(line.encode())
 scope=(a.FORMAL,a.ROOT,a.FORMAL+'_launch',a.SITE,a.CACHE)
 plan=q6.Plan(run,rel,a.ORDER,a.LEAF,a.ROOT+'/WRITE_RECEIPT.json',scope,s.EXTENDED)
 fields=dict(mode='real',run_dir=a.FORMAL,run_root=a.ROOT,config=a.SITE+'/label_ac.json',config_sha256=cfg,
 release=a.SITE+'/RELEASE',release_sha256=rel,parent_sha256=pins['ho_label.py'],evidence_program_sha256=pins['ho_evidence.py'],shared_log_start_line_sha256=lineh)
 t=NS(identity=identity,plan=plan,independent_run=run,ev=ev,manifest=manifest,bundle=a.BUNDLE,branch=branch,original_sha=a.ORIGINAL,
      before=prior,after=prior+line.encode()+ (b'\r\n' if b'\r\n' in prior else b'\n'),start=line,run_fields=fields)
 ph=H(C(asdict(plan)));expiry='2027-06-30'
 key,counter=Secret.generate(),Secret.generate()
 k1,k2=pub(key),pub(counter)
 msgs=link.messages(NS(plan=plan,expiry=expiry))
 auth=dict(quota=s.QUOTA,issuer='Research10-PC operation witness',owner=H(owner),request=H(request),
 bundle=H(manifest),prior=H(prior),start=lineh,identity=identity,run=run,plan=ph,branch=branch,ev=ev,
 role_key=k1.public_bytes_raw().hex(),counter_key=k2.public_bytes_raw().hex(),config_sha=cfg,
 signed_intents=list(map(H,msgs)),run_fields=H(C(fields)))
 b=s.Binding(identity,run,1234,'00000000-0000-0000-0000-000000000000:10',ev,C(fields),a.BUNDLE,branch,ph)
 fp=b.fingerprint()
 rec=dict(event='reserved_before_open',purpose=s.EXTENDED,mode='real',run_root=a.ROOT,config_sha256=cfg,release_sha256=rel,
 shared_log_start_line_sha256=lineh,reader_sha256=pins['ho_reader.py'],seal_manifest_sha256=a.PRE,pid=b.pid,time='2020-01-01T00:00:30+0800',binding_sha256=fp)
 data=b'fixture only'
 receipt=dict(run=run,plan_sha256=ph,write_sha256=H(data),bytes=len(data),bytes_supplied=len(data),written=len(data),
 write_complete=True,file_sync=True,close_complete=True,directory_sync='not attempted',readback=False,expiry=expiry,counts=[1,2],status='written')
 receipt_h=H(C(receipt))
 with tempfile.TemporaryDirectory() as tmp:
  db=sqlite3.connect(tmp+'/sim.sqlite',isolation_level='IMMEDIATE')
  db.executescript("""PRAGMA synchronous=FULL; PRAGMA foreign_keys=ON;
  CREATE TABLE evaluation(quota PRIMARY KEY,identity,run UNIQUE,binding,plan,start_line,mkdir_ticket,file_ticket,state,reader_link,receipt);
  CREATE TABLE journal(run,tag,body,acknowledgment,proof,UNIQUE(run,tag));
  CREATE TABLE counted(sequence INTEGER PRIMARY KEY,run,operation,ticket UNIQUE);
  CREATE TABLE external30(run,kind,body,proof,UNIQUE(run,kind));""")
  db.executescript(pc.SCHEMA)
  log=Path(tmp)/'administrative'
  log.write_bytes(t.after)
  when=lambda:(date(2026,12,20),None)
  sup=NS(attested=lambda x:x==b,isolated=lambda x:x==b,verify_order_before_issue=lambda raw:raw==C(auth),
   owns_channel=lambda x,y:(x,y)==(rx,tx),verify_collection=lambda b,s,p:p==dict(receipt=receipt_h,main_seal=H(b'fixture primary')))
  def reg(db):
   return pc.Register(db,t,log=log,approved=C(auth),approval_sha=H(C(auth)),clock=when,supervisor=sup)
  other=sqlite3.connect(tmp+'/sim.sqlite',isolation_level='IMMEDIATE')
  other.executescript('PRAGMA synchronous=FULL;PRAGMA foreign_keys=ON;')
  first,second=reg(db),reg(other)
  count=[]
  def sign(m):
   count.append(m)
   if crash and len(count)==2:raise RuntimeError('simulated failure')
   return key.sign(m)
  def make(reg):
   return a.witness(t,owner=owner,request=request,expected=auth,registry=reg,
     key=reg.signing_handle(NS(sign=sign)),public=k1,counter=k2,expiry=expiry)
  log.write_bytes(t.after+b'X')
  reject(lambda:make(first))
  assert not count
  log.write_bytes(t.after)
  if crash:reject(lambda:make(first))
  else:t.signatures=make(first)
  reject(lambda:make(second))
  reject(lambda:make(first))
  assert len(count)==2
  other.close()
  if crash:
   assert db.execute("select state from intent30").fetchone()==(3,)
   assert not db.execute("select * from evaluation").fetchall()
   db.close()
   print('PASS partial witness remains held, no second signer, no evaluation')
   return
  rx,tx=io.BytesIO(),io.BytesIO()
  link.write(rx,['0'*32,'bind',link.binding_fields(b)])
  for i,(k,payload) in enumerate([('start',[H(m) for m in msgs]),('link_reader',rec),
    ('reserve_once',H(msgs[0])),('acknowledge',dict(run=run,sequence=1,status='directory-created')),
    ('reserve_once',H(msgs[1])),('acknowledge',dict(receipt,receipt_sha256=receipt_h))],1):
   link.write(rx,[str(i)*32,'account',[fp,i,k,payload]])
  link.write(rx,['7'*32,'exit',[fp,b.pid,b.birth,0,0]])
  rx.seek(0)
  assert first.receive(rx,tx,keys=(k1,k2,counter.sign),expiry=expiry,pins=pins,config_sha=cfg)==(0,0)
  reject(lambda:first.receive(rx,tx,keys=(k1,k2,counter.sign),expiry=expiry,pins=pins,config_sha=cfg))
  reject(lambda:first.reconcile(dict(receipt=receipt_h,main_seal='0'*64)))
  assert len(first.reconcile(dict(receipt=receipt_h,main_seal=H(b'fixture primary'))))==64
  assert db.execute('select count(*) from external30').fetchone()==(4,)
  db.close()
 print(branch,'PASS real Register / relay Desktop / counter, 8 frames, 4 external, replay, dual connection, modified log and bad post rejected')
trial('A',True)
for mode in 'AC':trial(mode)
