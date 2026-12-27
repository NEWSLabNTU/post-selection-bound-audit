"""PC only. Fictional dates and in-memory substitutes. No service, network or registry."""
from pathlib import Path
import types,hashlib,datetime,sys
from types import SimpleNamespace as N
T=Path(__file__).resolve().parents[3]
def load(p,h):
    b=(T/p).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    m=types.ModuleType(p)
    exec(compile(b,p,'exec'),vars(m))
    return m
C=load('cl1330_keyan10/wf/approval22/service_pc01/custody.py','78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932')
S=load('wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/a13_pc/source13.py','c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad')
A=load('cl1328_wf_origin/nuplan_item7_pc22/a13_holder/service13_r2.py','02c7c374cb8cff772b0b33ac9b897e31856e7dd7a717f649ce920910b114e67d')
assert sys.flags.optimize==0 and C.TRAIN_PATH==A.PATH and S.TRAIN==A.TRAIN and S.EXPOSURE==A.EXPOSURE
dates=[(datetime.date(2070,1,1)+datetime.timedelta(i)).strftime('%Y.%m.%d') for i in range(86)]
rows=[];flags=[]
cities=[k for k,n in S.CITIES.items() for _ in range(n)]
# Construct a connected graph with a nonregistered size. Only the block field becomes NA.
pairs=[(j,0) for j in range(86)]+[(0,i) for i in range(1,27)]
pairs=pairs+[(j,i) for i in range(1,27) for j in range(1,29)][:37]+[(j,i) for i in range(1,27) for j in range(29,86)][:94]
for i,(j,k) in enumerate(pairs):
    d=dates[j]+'_veh-'+str(k)
    rows.append(dict(recording_id=str(i),vehicle_day=d,vehicle=str(k),date=dates[j],city=cities[i]))
    flags.append(dict(day=[cities[i],d],date_seen_dev=j<29))
registry=('vehicle_day\n'+''.join(dates[i%44]+'_veh-0\n' for i in range(564))).encode()
A.TRAIN=S.TRAIN=A.sha(registry)
roster=dict(list_sha256=S.LIST,verified_mapping_sha256=S.MAP,recordings=rows)
exp=S.encode(dict(schema='cl999e-ho7b-exposure-v1',exclusion_list='m0',daily_flags=flags,
    inputs=dict(list_sha256=S.LIST,dev_registry_sha256=S.DEV,training_pool_registry_sha256=S.TRAIN,assembler_sha256=S.ASSEMBLER))).ljust(69812)
A.EXPOSURE=S.EXPOSURE=A.sha(exp)
spent=set();reads=[];received=[]
def spend(fd,host,pin):
    if host in spent:raise FileExistsError()
    spent.add(host)
A._spend=spend
A._registry=lambda:reads.append(1) or registry
A._identity=lambda g:None
D='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/date13/'
R=load(D+'relay.py','8792553db5169b30e7aace8016b1a4f38e6c684f9d65ce1a467bf9d5d7e8abdd')
sys.modules['sim']=types.ModuleType('sim')
sys.modules['sim.relay']=R
dt=(T/D/'dates.py').read_bytes()
assert A.sha(dt)=='e08f4d7acb3c638e89ba609fb87dfef5d39211fcc97699cb24c578a014a2fb1c'
M=types.ModuleType('sim.dates');M.__package__='sim'
exec(compile(dt,'dates.py','exec'),vars(M))
public=b'virtual public fixture'
class Auth:
    def __init__(self,host):
        self.g=N(host=host,sender=243,receiver=241,truth_join=False,source_path=A.PATH,source_sha256=S.TRAIN,
            item13_sha256=A.INDEX,scope_sha256=A.SCOPE,domain=R.DOMAIN,account='thsxw',attempt=1,
            pair_sha256='a'*64,permit243_sha256='b'*64,permit241_sha256='c'*64,public_sha256=A.sha(public),
            expires_ns=deadline,pid=1,hostname='mock',uid=50,roster_sha256=A.sha(S.encode(roster)))
    def verified_grant_for_this_process(self):return self.g
    def verify_and_consume(self,**claim):return N(consumed_for=claim,durable_receipt_sha256='d'*64,journal_fd=None)
    def verified_openssl(self,g):return '/virtual/fixture'
    def commit_source_proof(self,g,p,receipt):self.header=dict(p);return True
    def private_member_once(self,g,b,receipt):return self
    def __enter__(self):return self
    def __exit__(self,*args):return False
    def commit_and_sync(self,content):
        import json
        x=json.loads(content)
        assert len(x['nodes'])==243 and x['status']['used'] is False
        self.buf=content
        return A.sha(content)
    def readback_once(self,n):return self.buf[:n] if not getattr(self,'corrupt',False) else b'x'
    def close_verified(self,h):self.saved=True;return True
class Link:
    def emit_ciphertext_once(self,g,packet):self.packet=packet;return True
    def take_ciphertext_once(self,g,size):received.append(1);return self.packet
class Verify:
    def authenticated_public(self,g):return public
    def authenticated_projection(self,g):return tx.header.copy()
    def verified_sender_exit(self,g,p):return self.ok
import time
deadline=time.time_ns()+10**11
tx,rx,v,link=Auth(243),Auth(241),Verify(),Link()
def svc(a):return A.Service(a.g.host,a,v,link,R)
def bad(fn):
    try:fn()
    except (ValueError,FileExistsError):return
    raise AssertionError('accepted')
for k,value in [('receiver',142),('source_path',A.PATH.replace('work/','work2/')),('truth_join',True),('attempt',2)]:
    a=Auth(243);setattr(a.g,k,value);bad(lambda:svc(a).verified_grant_for_this_process())
assert not reads
# Exercise actual Sender topology only. Stub both Linux CLI calls, never invoke a binary.
def virtual(exe,args,extra,body,until):
    if args[0]=='pkeyutl':return bytes(R.WRAP)
    assert len(body)==R.PAD
    virtual.data=body[2:2+int.from_bytes(body[:2],'big')]
    return b'Salted__'+bytes(R.PAD+24)
M.cli=virtual
assert A.export243(C,S,M,svc(tx))==A.sha(virtual.data)
bad(lambda:A.export243(C,S,M,svc(tx)))
assert len(reads)==1 and len(link.packet)==R.SIZE
# Only exercise the grant, proof and receive interface; no keys or real decryption.
def receiver():
    r=object.__new__(M.Receiver);M.Base.__init__(r,svc(rx),S);r.public=public
    g=r.verified_grant_for_this_process()
    return r,g,r.authenticated_projection(g)
v.ok=False
bad(receiver);bad(receiver)
assert not received
spent.discard(241);v.ok=True
tx.header['binding']='e'*64
bad(receiver)
tx.header['binding']=R.binding(tx.g)
spent.discard(241)
r,g,p=receiver()
packet=r.s.take_ciphertext_once(g,p,R.SIZE)
assert packet==link.packet
M.shape(S,virtual.data,p.projection_sha256)
nodes=S.bind(roster,exp,virtual.data,roster_sha256=g.roster_sha256,training_projection_sha256=p.projection_sha256)
status=S.graph_status(nodes,lambda pairs:([243],dict.fromkeys(pairs,1)))
r.state='decoded' # synthetic boundary only
assert r.commit_private(g,p,nodes,status) and rx.saved
bad(receiver)
assert len(received)==1
spent.discard(241)
rx.corrupt=True;rx.saved=False
r,g,p=receiver()
r.s.take_ciphertext_once(g,p,R.SIZE)
r.state='decoded'
bad(lambda:r.commit_private(g,p,nodes,status))
assert not rx.saved
bad(receiver)
print('PASS verified readback, corrupt readback held, synthetic adapter, sender CLI stub, receiver proof/frame/private commit only, no crypto/site/real exit.')
