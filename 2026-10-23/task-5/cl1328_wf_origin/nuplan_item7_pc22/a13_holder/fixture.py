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
A=load('cl1328_wf_origin/nuplan_item7_pc22/a13_holder/holder.py','1cd24ed380fd6b5668aa3f2f94279d6c6b9b5f2e8a6881087a00ecf56efeb718')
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
class Authority:
    def __init__(self,host):
        self.g=N(host=host,sender=243,receiver=241,truth_join=False,source_path=A.PATH,source_sha256=S.TRAIN,
            item13_sha256=A.INDEX,scope_sha256=A.SCOPE,phase='A13-dates',attempt=1,transaction='a'*64,
            permit='b'*64,pid=1,hostname='mock',uid=50,roster_sha256=A.sha(S.encode(roster)))
    def verified_grant_for_this_process(self):return self.g
    def verify_and_consume(self,**claim):return N(consumed_for=claim,durable_receipt_sha256='c'*64,journal_fd=None)
    def commit_private(self,g,proof,nodes,status):
        assert len(nodes)==243 and status['used'] is False and all(x['block'] is None for x in nodes.values())
        assert all(x['date_seen_training']==(x['date'] in dates[:44]) for x in nodes.values())
        return True
class Link:
    def send_verified_dates(self,h,b):
        assert b==S.encode(dict(dates=dates[:44],recordings=564,source_sha256=A.TRAIN))
        self.header,self.raw=h,b
        return True
    def receive_verified_dates_once(self,h,receipt):
        received.append(1)
        return self.raw
link=Link()
def bad(fn):
    try:fn()
    except (ValueError,FileExistsError):return
    raise AssertionError('accepted')
def send(a):return A.export243(C,S,a,link)
def recv(v):return A.seal241(C,S,Authority(241),link,v,roster=roster,exposure_bytes=exp,
    connected_blocks=lambda pairs:([243],dict.fromkeys(pairs,1)))
for k,v in [('receiver',142),('source_path',A.PATH.replace('work/','work2/')),('truth_join',True),('attempt',2)]:
    a=Authority(243);setattr(a.g,k,v);bad(lambda:send(a))
assert not reads
send(Authority(243))
bad(lambda:send(Authority(243)))
assert len(reads)==1
def proof(**updates):return N(authenticated_projection=lambda *args:dict(link.header,**updates))
bad(lambda:recv(proof(transaction='d'*64)))
bad(lambda:recv(proof()))
assert not received
# Independent hypothetical transactions start with empty synthetic journals.
spent.discard(241)
bad(lambda:recv(proof(projection_sha256='d'*64)))
spent.discard(241)
assert len(recv(proof()))==64
bad(lambda:recv(proof()))
assert len(received)==2
print('PASS synthetic only: 564 -> 44 synthetic dates, 243 rows, graph NA only, wrong receiver/path/truth/attempt/transaction/hash and repeated spend denied. Linux I/O, real authority and transport not exercised.')
