"""Same Q6 authorization and two signed operation intents. No new desktop start."""
from pathlib import Path
from types import SimpleNamespace as NS
from datetime import datetime,timedelta
import json,re
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey,Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
from supervisor30 import Station as Former,now,pub,put,ex,pc,a,s,q6,need,C,H

def validate(db,admin,ctx,k1,expiry):
    need(not db.in_transaction and pc.filebytes(ctx.log)==ctx.after)
    need(ctx.after==ctx.before+ctx.start.encode()+(b'\r\n' if b'\r\n' in ctx.before else b'\n'))
    for name in ('evaluation','counted','events30','journal','external30'):
        need(db.execute('SELECT 1 FROM '+name+' LIMIT 1').fetchone() is None)
    rows=db.execute('SELECT quota,admin,first,second,state,sig0,sig1,bound FROM intent30').fetchall()
    need(len(rows)==1)
    quota,order,m,n,step,s0,s1,binding=rows[0]
    need(quota==s.QUOTA and order==admin and step==4 and binding is None)
    messages=a.intents(ctx.plan,expiry)
    need(messages==(m,n) and json.loads(order)['signed_intents']==list(map(H,messages)))
    for sig,message in zip((s0,s1),messages):
        need(len(sig)==64 and k1.verify(sig,message) is None)
    return (s0,s1)

class Continued(pc.Register):
    """Authorize receipt of the existing row, never a second intent or signature."""
    def resume(self,k1,expiry):
        need(not self.claimed and self.bound is None and not self.live and not self.closed)
        need(self.supervisor.verify_order_before_issue(self.admin) is True)
        self.t.signatures=validate(self.db,self.admin,self.t,k1,expiry)
        self.claimed=True
    def forbidden(self,*args,**kwargs):
        raise RuntimeError('intent already signed')
    verify_external_order=signing_handle=seal_intent=forbidden

class Station(Former):
    def __init__(self,t,db,g,ops):
        self.ctx,self.db,self.cfg,self.ops=t,db,g,ops
        self.origin=None
        self.admin=t.admin
        self.pin=H(t.admin)
        need(self.pin==g['prior_order'])
        old=self.old=json.loads(self.admin)
        need(C(old)==self.admin)
        k=Ed25519PublicKey.from_public_bytes(bytes.fromhex(old['role_key']))
        self.k1=NS(verify=k.verify,public_bytes_raw=lambda:k.public_bytes(Encoding.Raw,PublicFormat.Raw))
        self.counter=Ed25519PrivateKey.generate()
        self.k2=pub(self.counter)
        self.schedule=dict(g['schedule'],role_key=old['role_key'],counter_key=self.k2.public_bytes_raw().hex())
        need(len({old['role_key'],old['counter_key'],self.schedule['counter_key']})==3)
        self.continuation=dict(approval_sha=g['approval_sha'],order_sha=self.pin,old_peer_sha=g['old_peer_sha'],
            old_counter_key=old['counter_key'],counter_key=self.schedule['counter_key'],schedule_sha=H(C(self.schedule)))
        self.skew=g['clock_tolerance_s']
        self.until=datetime.fromisoformat(self.schedule['valid_until'])
        self.acceptance=None
        need(g['accepted'] is None and self.schedule['branch']==old['branch'])
        self.expiry=q6.deadline(None).isoformat()
        self.b=None
        self.seen=set()
        t.branch=old['branch']
        t.ev=old['ev']
        t.identity,t.independent_run=g['identity'],g['run']
        t.original_sha,t.bundle=a.ORIGINAL,a.BUNDLE
        cfg=g['config_sha']
        need(cfg==old['config_sha'] and H(a.release_bytes(cfg))==g['release_sha'])
        t.plan=q6.Plan(t.independent_run,g['release_sha'],a.ORDER,a.LEAF,a.ROOT+'/WRITE_RECEIPT.json',
            (a.FORMAL,a.ROOT,a.FORMAL+'_launch',a.SITE,a.CACHE),s.EXTENDED)
        pins=self.pins=a.approval(t.owner,t.request,t.before,t.manifest)
        line=H(t.start.encode())
        t.run_fields=dict(mode='real',run_dir=a.FORMAL,run_root=a.ROOT,config=a.SITE+'/label_ac.json',config_sha256=cfg,
            release=a.SITE+'/RELEASE',release_sha256=t.plan.release,parent_sha256=pins['ho_label.py'],
            evidence_program_sha256=pins['ho_evidence.py'],shared_log_start_line_sha256=line)
        proof=dict(quota=s.QUOTA,issuer='Research10-PC operation witness',owner=a.OWNER,request=a.REQUEST,
            bundle=a.BUNDLE,prior=a.FIRST,start=line,identity=t.identity,run=t.independent_run,
            plan=a.opening(t,pins,cfg),branch=t.branch,ev=t.ev,role_key=old['role_key'],counter_key=old['counter_key'],
            config_sha=cfg,signed_intents=list(map(H,a.intents(t.plan,self.expiry))),run_fields=H(C(t.run_fields)))
        need(C(proof)==self.admin)
        self.closed_prefix=validate(db,self.admin,t,self.k1,self.expiry)
    def unused(self):
        self.current()
        need(validate(self.db,self.admin,self.ctx,self.k1,self.expiry)==self.closed_prefix)
    def open(self,x):
        self.unused()
        t=self.ctx
        need(x['ev']==t.ev and ex.verify_offer(x['offer'],t.branch)==self.cfg['config_sha'])
        need(x['offer']['release_sha']==self.cfg['release_sha'])
        when=datetime.strptime(x['server_time'],'%Y-%m-%d %H:%M:%S %z')
        need(when.utcoffset()==timedelta(hours=8) and abs((now()-when).total_seconds())<=self.skew)
        reg=self.reg=Continued(self.db,t,log=t.log,approved=self.admin,approval_sha=self.pin,clock=self.clock,supervisor=self)
        reg.resume(self.k1,self.expiry)
        need(t.signatures==self.closed_prefix and reg.prefix())
        admission=dict(quota=s.QUOTA,identity=t.identity,run=t.independent_run,first_closed=True,only_this_start=True,
           slot_exclusive=True,line=H(t.start.encode()),evaluations=0,operations=0,unknown=0,other_issuances=0)
        self.current()
        return dict(order=self.old,before=t.before.hex(),start=t.start,signatures=[sig.hex() for sig in t.signatures],
                    accepted=self.cfg['accepted'],admission=admission,continuation=self.continuation)
    def ledger(self,stage,*args):
        need(stage=='end')
        return super().ledger(stage,*args)
