"""Desktop half for the original operator. No credentials, live issuance or site discovery.
The order witness authenticates the scoped PC ticket under the owner's recorded ruling.
It is NOT a personal digital signature of the owner. The counter has its own signer.
"""
from dataclasses import asdict
from datetime import datetime
import re
from q6 import deadline,separate
from site_entry import QUOTA,EXTENDED,Binding,canonical as C,digest as H,need
from ho_reader import AccessLog
from config30 import ORIGINAL,PRE

W='/home/thsxw/cl131/cl1005_multiobj/heldout'
SITE=W+'/q6_cl1330_a01'
FORMAL=W+'/formal'
ROOT=FORMAL+'/root'
LEAF=W+'/q6_retained_CL1330_a01'
CACHE='/home/thsxw/cl999_ho7b_decision/cache'
BUNDLE='29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416'
FIRST='1364f4d204e2f04d1effc3162169c31eaad543b74c79cf8b09a8410414b2099e'
OWNER='8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069'
REQUEST='0f0b9ee3366a949c522de7c671596a3c5b9f56be3188dc7814e596e60b11fe5d'
ORDER='9fd7d17678a48398ce02ac1a0e49df69750b2e44afe9da3e0d4733f9db2d5c6d'
H5='41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c'
def approval(owner,request,before,manifest):
    need((H(owner),H(request),H(before),H(manifest))==(OWNER,REQUEST,FIRST,BUNDLE))
    need(REQUEST.encode() in owner and BUNDLE.encode() in request)
    pins={n:h for h,n in (s.split(chr(9)) for s in manifest.decode().splitlines())}
    need(len(pins)==27 and len(before)==497)
    return pins
def release_bytes(cfg):
    fields=[('purpose',EXTENDED),('mode','real'),('run_root',ROOT),('config_sha256',cfg),
            ('owner_ruling',SITE+'/OWNER.txt'),('owner_ruling_sha256',OWNER),
            ('seal_manifest_sha256',PRE),('heldout_h5_sha256',H5)]
    return ('# 放行单：留出集多对象分析，标签第二次打开\n'+''.join(k+': '+v+'\n' for k,v in fields)).encode()
def intents(p,expiry):
    return tuple(C(dict(domain='CL1230-Q6-v1',plan=asdict(p),count=1,op=op,target=target,expiry=expiry))
                 for op,target in (('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')))
def opening(t,pins,config_sha):
    p=t.plan
    need(t.independent_run==p.run and t.branch in ('A','C') and t.bundle==BUNDLE)
    # The independent 241 parent attests the raw configuration and its projection.
    # Only digests cross the bridge. The PC has the original source manifest.
    need(t.original_sha==ORIGINAL and H(t.before)==FIRST and H(t.manifest)==BUNDLE)
    need(re.fullmatch('[0-9a-f]{64}',config_sha))
    need((p.leaf,p.host,p.order,p.purpose,p.receipt)==(LEAF,'241',ORDER,EXTENDED,ROOT+'/WRITE_RECEIPT.json'))
    need({ROOT,FORMAL,FORMAL+'_launch',SITE,CACHE}.issubset(p.scopes))
    separate(p.leaf,(*p.scopes,p.receipt))
    need(p.release==H(release_bytes(config_sha)))
    r=t.run_fields
    for k,v in dict(mode='real',run_dir=FORMAL,run_root=ROOT,config=SITE+'/label_ac.json',
            config_sha256=config_sha,release=SITE+'/RELEASE',release_sha256=p.release,
            parent_sha256=pins['ho_label.py'],evidence_program_sha256=pins['ho_evidence.py'],
            shared_log_start_line_sha256=H(t.start.encode())).items():
        need(r[k]==v)
    nl=b'\r\n' if b'\r\n' in t.before else b'\n'
    need(t.after==t.before+t.start.encode()+nl)
    m=AccessLog.FIRST.fullmatch(t.start)
    need(m and m[1]=='2' and t.start.endswith('目的 '+EXTENDED) and m.groups()[3:6]==(p.release,pins['ho_reader.py'],PRE))
    for x in m.groups()[1:3]:datetime.strptime(x,'%Y-%m-%d %H:%M:%S %z')
    return H(C(asdict(p)))

class Grant:
    """Use a trusted local order independent of the relay.
    proof is supplied only by the desktop registry and authenticated outer process.
    """
    def __init__(self,t,*,binding,keys,proof,expiry):
        self.binding=binding
        self.plan=t.plan
        self.identity=t.identity
        self.independent_run=t.independent_run
        self.fields=binding.verify(self.identity,t.plan,self.independent_run)
        self.proof=proof
        self.expiry=expiry
        self.owner_key,self.counter_key,self.sign_counter=keys
        need(self.owner_key.public_bytes_raw()!=self.counter_key.public_bytes_raw())
        self.signatures=tuple(t.signatures)
        need(len(self.signatures)==2)
        for sig,raw in zip(self.signatures,intents(self.plan,self.expiry)):
            need(self.owner_key.verify(sig,raw) is None)
        need(self.verify_authority_and_clock(QUOTA,binding))
    def attest_peer(self,peer,b):
        return b==self.binding and peer==(b.pid,b.birth) and self.proof.peer_live(b) is True
    def verify_authority_and_clock(self,quota,b):
        if quota!=QUOTA or b!=self.binding:return False
        now,accepted=self.proof.today_and_acceptance()
        return (now<deadline(accepted) and deadline(accepted).isoformat()==self.expiry and
            self.proof.order_current(OWNER,REQUEST,b,self.signatures) is True)
    def verify_isolation_and_expiry(self,plan,exp):
        return (plan==self.plan and exp==self.expiry and self.verify_authority_and_clock(QUOTA,self.binding)
                and self.proof.isolation(self.binding) is True)
    def check_closed_first_and_exclusive_second(self,quota,line):
        return (quota==QUOTA and self.fields['shared_log_start_line_sha256']==line and
                self.proof.exclusive_prefix(FIRST,line,self.binding) is True)
    def confirm_original_log_and_access_marker(self,b,rec):
        need(b==self.binding)
        datetime.strptime(rec['time'],'%Y-%m-%dT%H:%M:%S%z')
        r=self.fields
        expected=dict(event='reserved_before_open',purpose=EXTENDED,mode='real',run_root=ROOT,
            config_sha256=r['config_sha256'],release_sha256=self.plan.release,
            shared_log_start_line_sha256=r['shared_log_start_line_sha256'],
            reader_sha256='a46e61aabe6c98016ba8e56c45d54c1030b5432a3fc37e25e006b4593358c125',
            seal_manifest_sha256=PRE,pid=b.pid,time=rec['time'],binding_sha256=b.fingerprint())
        return C(rec)==C(expected) and self.proof.marker(b,H(C(expected)),H(C(dict(expected,attempt=1)))) is True
    def exterior_receipt_sha256(self,p):
        need(p==self.plan.receipt==ROOT+'/WRITE_RECEIPT.json')
        return self.proof.ordinary_receipt_digest(self.binding,p)

def bind(t,fp,pid,tick,*,proof,keys,db,expiry,pins,config_sha):
    need(type(pid) is int and pid>1 and re.fullmatch(r'[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}:[1-9][0-9]*',tick))
    b=Binding(t.identity,t.plan.run,pid,tick,t.ev,C(t.run_fields),BUNDLE,t.branch,opening(t,pins,config_sha))
    need(b.fingerprint()==fp and proof.peer_live(b) is True and proof.isolation(b) is True)
    g=Grant(t,binding=b,keys=keys,proof=proof,expiry=expiry)
    return db,g,(pid,tick)

def connector(t,**context):
    """Pass to relay30.accept on the original, authenticated channel only."""
    pending=True
    def check_binding(fields):
        nonlocal pending
        need(pending and type(fields) is list and len(fields)==10)
        pending=False
        i,u,fp,plan,pid,tick,ev,branch,bundle,line=fields
        need((i,u,plan,ev,branch,bundle,line)==(t.identity,t.independent_run,H(C(asdict(t.plan))),
             t.ev,t.branch,t.bundle,t.run_fields['shared_log_start_line_sha256']))
        return bind(t,fp,pid,tick,**context)
    return check_binding

def witness(t,*,owner,request,expected,registry,key,public,counter,expiry):
    """The PC custodial witness, bound to two operation intents and nothing else.
    registry.seal_intent is an exclusive durable administrative action for this order.
    It creates neither a counted operation nor an evaluation record.
    """
    pins=approval(owner,request,t.before,t.manifest)
    plan=opening(t,pins,expected['config_sha'])
    now,accepted=registry.today_and_acceptance()
    need(now<deadline(accepted) and expiry==deadline(accepted).isoformat())
    a,b=public.public_bytes_raw(),counter.public_bytes_raw()
    need(len(a)==len(b)==32 and a!=b)
    messages=intents(t.plan,expiry)
    order=dict(quota=QUOTA,issuer='Research10-PC operation witness',owner=OWNER,request=REQUEST,
        bundle=BUNDLE,prior=FIRST,start=H(t.start.encode()),identity=t.identity,run=t.independent_run,
        plan=plan,branch=t.branch,ev=t.ev,role_key=a.hex(),counter_key=b.hex(),config_sha=expected['config_sha'],
        signed_intents=list(map(H,messages)),run_fields=H(C(t.run_fields)))
    need(C(order)==C(expected) and registry.verify_external_order(order) is True)
    proofs=[]
    for i,m in enumerate(messages):
        proof=key.sign(m)
        need(public.verify(proof,m) is None)
        need(registry.seal_intent(order,i,m,proof) is True)
        proofs.append(proof)
    return tuple(proofs)
