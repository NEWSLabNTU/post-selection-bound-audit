"""Desktop operator / fixed two-way administrative stream for the approved ac2 only.
The authenticated original supervisor, not the reader, owns the far end.
No retry. On any exception retain the original register, log and server locks.
"""
from pathlib import Path
from datetime import datetime,date,timedelta,timezone
from dataclasses import asdict
from types import SimpleNamespace as NS
import sys,os,time,hashlib,json,re,sqlite3,subprocess,fcntl,secrets
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
import authority30 as a, pc_register30 as pc, site_entry as s, q6, exchange30 as ex, relay30 as wire
from authority30 import need,C,H
ZONE=timezone(timedelta(hours=8))
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
def pub(key):
    k=key.public_key()
    return NS(verify=k.verify,public_bytes_raw=lambda:k.public_bytes(Encoding.Raw,PublicFormat.Raw))
def now():
    return datetime.now(ZONE)
def birth(b):
    need(re.fullmatch('[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}:[1-9][0-9]*',b))
    uuid,tick=b.split(':')
    return uuid,int(tick)

class Station:
    def __init__(self,ctx,db,approval,origin,ops):
        self.ctx,self.db,self.cfg,self.origin,self.ops=ctx,db,approval,origin,ops
        self.key,self.counter=Ed25519PrivateKey.generate(),Ed25519PrivateKey.generate()
        self.k1,self.k2=pub(self.key),pub(self.counter)
        self.schedule=dict(approval['schedule'],role_key=self.k1.public_bytes_raw().hex(),counter_key=self.k2.public_bytes_raw().hex())
        need(self.schedule['role_key']!=self.schedule['counter_key'])
        self.b=None
        self.skew=approval['clock_tolerance_s']
        self.until=datetime.fromisoformat(self.schedule['valid_until'])
        self.acceptance=date.fromisoformat(approval['accepted']) if approval['accepted'] is not None else None
        self.expiry=q6.deadline(self.acceptance).isoformat()
        self.seen=set()
    def clock(self):
        return now().date(),self.acceptance
    def current(self):
        need(now()<=self.until and now().date()<q6.deadline(self.acceptance))
        need(self.origin.poll() is None and self.ops.authorized() is True)
    def unused(self):
        self.current()
        need(pc.filebytes(self.ctx.log)==self.ctx.before)
        for table in ('evaluation','counted','journal','events30','external30','intent30'):
            need(self.db.execute('SELECT 1 FROM '+table+' LIMIT 1').fetchone() is None)
    def owns_channel(self,rx,tx):
        return (rx,tx)==(self.rx,self.tx) and self.origin.poll() is None
    def attested(self,b):
        return b==self.b and self.origin.poll() is None and self.b is not None
    def isolated(self,b):
        return self.attested(b) and self.parked['mount_sha']==self.schedule['mount_sha']
    def verify_order_before_issue(self,raw):
        self.current()
        return self.admin==raw and H(raw)==self.pin and self.k1.public_bytes_raw()!=self.k2.public_bytes_raw()
    def verify_collection(self,b,status,x):
        need(b==self.b and status==(0,0) and self.origin.poll() is None and self.reg.prefix())
        need(x['binding']==b.fingerprint() and x['access']!=x['server'])
        return ex.verify_collection(self.db,b,status,x)
    def read(self,expected,fields):
        n,k,x=wire.receive(self.rx)
        need(k==expected and re.fullmatch('[0-9a-f]{32}',n) and n not in self.seen and type(x) is dict and set(x)==set(fields))
        self.seen.add(n)
        return n,x
    def ledger(self,stage,*args):
        t=self.ctx
        self.ops.tool_ok()
        result=subprocess.run([sys.executable,'-IB',str(t.tool),stage,str(t.reader),str(t.log),*map(str,args)],
            capture_output=True,stdin=subprocess.DEVNULL)
        put(t.work/(stage+'.out'),result.stdout)
        put(t.work/(stage+'.err'),result.stderr)
        need(result.returncode==0 and not result.stderr)
    def open(self,x):
        self.unused()
        t=self.ctx
        t.branch=self.schedule['branch']
        cfg=ex.verify_offer(x['offer'],t.branch)
        need(cfg==self.cfg['config_sha'] and x['offer']['release_sha']==self.cfg['release_sha'])
        when=datetime.strptime(x['server_time'],'%Y-%m-%d %H:%M:%S %z')
        need(when.utcoffset()==timedelta(hours=8) and abs((now()-when).total_seconds())<=self.skew)
        t.ev=x['ev']
        need(re.fullmatch(re.escape(a.FORMAL+'_launch/')+r'[0-9]{8}T[0-9]{6}',t.ev))
        t.independent_run,t.identity=self.cfg['run'],self.cfg['identity']
        rel=x['offer']['release_sha']
        t.plan=q6.Plan(t.independent_run,rel,a.ORDER,a.LEAF,a.ROOT+'/WRITE_RECEIPT.json',
            (a.FORMAL,a.ROOT,a.FORMAL+'_launch',a.SITE,a.CACHE),s.EXTENDED)
        t.original_sha=a.ORIGINAL
        t.bundle=a.BUNDLE
        pins=a.approval(t.owner,t.request,t.before,t.manifest)
        self.unused()
        self.ledger('start',x['server_time'],rel,a.PRE,t.work/'first.record',t.work/'entry')
        t.start=(t.work/'entry').read_bytes()[:-1].decode()
        t.after=pc.filebytes(t.log)
        line=H(t.start.encode())
        t.run_fields=dict(mode='real',run_dir=a.FORMAL,run_root=a.ROOT,config=a.SITE+'/label_ac.json',config_sha256=cfg,
            release=a.SITE+'/RELEASE',release_sha256=rel,parent_sha256=pins['ho_label.py'],
            evidence_program_sha256=pins['ho_evidence.py'],shared_log_start_line_sha256=line)
        plan=a.opening(t,pins,cfg)
        auth=dict(quota=s.QUOTA,issuer='Research10-PC operation witness',owner=a.OWNER,request=a.REQUEST,
            bundle=a.BUNDLE,prior=a.FIRST,start=line,identity=t.identity,run=t.independent_run,plan=plan,branch=t.branch,ev=t.ev,
            role_key=self.schedule['role_key'],counter_key=self.schedule['counter_key'],config_sha=cfg,
            signed_intents=list(map(H,a.intents(t.plan,self.expiry))),run_fields=H(C(t.run_fields)))
        self.admin=C(auth)
        self.pin=H(self.admin)
        put(t.work/'order.json',self.admin)
        reg=self.reg=pc.Register(self.db,t,log=t.log,approved=self.admin,approval_sha=self.pin,clock=self.clock,supervisor=self)
        t.signatures=a.witness(t,owner=t.owner,request=t.request,expected=auth,registry=reg,
           key=reg.signing_handle(self.key),public=self.k1,counter=self.k2,expiry=self.expiry)
        self.pins=pins
        need(self.db.execute('SELECT state FROM intent30').fetchall()==[(4,)] and reg.prefix())
        for table in ('evaluation','counted','journal','events30','external30'):
            need(self.db.execute('SELECT 1 FROM '+table+' LIMIT 1').fetchone() is None)
        admission=dict(quota=s.QUOTA,identity=t.identity,run=t.independent_run,first_closed=True,only_this_start=True,
           slot_exclusive=True,line=line,evaluations=0,operations=0,unknown=0,other_issuances=0)
        self.current()
        return dict(order=auth,before=t.before.hex(),start=t.start,signatures=[sig.hex() for sig in t.signatures],
                    accepted=self.cfg['accepted'],admission=admission)
    def observe(self,x):
        self.current()
        t=self.ctx
        need(x['order_sha']==self.pin and x['mount_sha']==self.schedule['mount_sha'])
        _,_,_,_,pid,tick,*_=x['fields']
        sp,sb=x['supervisor']
        lp,lb=x['launcher']
        need(all(type(p) is int and p>0 for p in (pid,sp,lp)) and len({pid,sp,lp})==3)
        u,i=birth(sb);v,j=birth(lb);w,k=birth(tick)
        need(u==v==w==self.cfg['boot_id'] and i<=j<=k)
        b=s.Binding(t.identity,t.independent_run,pid,tick,t.ev,C(t.run_fields),a.BUNDLE,t.branch,H(C(asdict(t.plan))))
        need(wire.binding_fields(b)==x['fields'] and self.reg.prefix())
        b.verify(t.identity,t.plan,t.independent_run)
        put(t.work/'parked.json',C(x))
        self.b,self.parked=b,x
        return [b.fingerprint()]
    def serve(self,rx,tx):
        self.rx,self.tx=rx,tx
        self.unused()
        put(self.ctx.work/'schedule.json',C(self.schedule))
        need(wire.Pipe(rx,tx).ask('schedule',self.schedule)==[H(C(self.schedule))])
        n,x=self.read('ready',('offer','ev','server_time'))
        wire.write(tx,[n,'ready',self.open(x)])
        n,x=self.read('parked',('fields','supervisor','launcher','mount_sha','order_sha'))
        wire.write(tx,[n,'parked',self.observe(x)])
        need(self.reg.receive(rx,tx,keys=(self.k1,self.k2,self.counter.sign),expiry=self.expiry,
                  pins=self.pins,config_sha=self.cfg['config_sha'])==(0,0))
        result=ex.receipt(self.reg,rx,tx)
        put(self.ctx.work/'receipt.json',C({'binding':self.b.fingerprint(),'summary':result[0]}))
        return result
    def finish(self,result):
        t=self.ctx
        need(self.origin.returncode==0 and self.reg.prefix())
        post,done=t.work/'POST_EXIT.json',t.work/'DONE.json'
        put(post,result[1]);put(done,result[2])
        f=json.loads(result[2])
        need(f['windows_read']==4817 and f['exit_code']==0)
        self.ledger('end',H(t.start.encode()),t.work/'end.record',post,done)
        put(t.work/'complete.json',C(dict(summary=result[0],log=H(pc.filebytes(t.log)),time=now().isoformat())))
