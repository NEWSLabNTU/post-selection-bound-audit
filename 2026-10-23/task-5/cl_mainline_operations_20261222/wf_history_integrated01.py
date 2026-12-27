"""Integrate the separately supplied PC02 capacity and PC01 binding fixtures.
Everything below is in memory. No operator, executable, host or study input.
"""
import hashlib
import json
import re
import threading
from contextlib import contextmanager
from pathlib import Path
from types import ModuleType

assert __debug__
T=Path(__file__).resolve().parents[1]
D=T/'cl1330_keyan10/wf/approval22/history_service_pc02'
def pin(path,expected):
    assert path.resolve(strict=True)==path and T in path.parents
    value=path.read_bytes()
    assert hashlib.sha256(value).hexdigest()==expected,path.name
    return value
doc=pin(D/'CAPACITY_PC.md','a39c1044b4890e6aa05a95a5d5c22e65a7912fb1204ffd003e8741ba97819c29')
report=pin(D/'CLAIMS_CAPACITY_PC.txt','092c4d5d95df354eab0bcec9e05a625152d2455a067d054346e10fa904cbd2a2')
assert report.decode('utf-8-sig').splitlines()[-1]=='RESULT: PASS'
refs={}
for row in doc.decode('utf-8-sig').splitlines():
    if re.match(r'^C\d+ \| ',row):
        tag,kind,path,expected=row.split(' | ')
        assert kind=='sha' and tag=='C%02d'%(len(refs)+1) and path.startswith('T5\\')
        f=T/path[3:]
        refs[int(tag[1:])]=(f,pin(f,expected))
assert len(refs)==20
def load(name,path,raw):
    m=ModuleType(name)
    m.__file__=str(path)
    exec(compile(raw,str(path),'exec',dont_inherit=True),vars(m))
    return m
C=load('delta_fixture',*refs[8])
old=D.parent/'history_service_pc01'/'binding_flow.py'
B=load('binding_fixture',old,pin(old,'5cf63eeb87db515c0ea13d88a5c3721fe4ecabaceb233b513eda0a0ed134117a'))
F=B.F
H=F.H=B.H=C.H
assert C.code==refs[6][1] and C.old==refs[4][1]
print('PC02 source matches all 20 references. New history with prior three call sites. No real endpoint.')

class Port(B.BoundPort):
    def capacity_lock(self,oid,h,step,u):
        return self.b.caps[h].capacity_lock(oid,h,step,u)
    def put_exclusive(self,name,raw,u):
        if self.h in H.HOSTS and name in ('spent','receive_history.access.json'):
            return self.b.caps[self.h].put_exclusive(name,raw,u)
        return super().put_exclusive(name,raw,u)
    def authenticated_terminal(self,oid,h,tag,u):
        if self.b.guard:
            self.b.requested.set()
            self.b.wait(lambda: h in self.b.ok)
        return super().authenticated_terminal(oid,h,tag,u)
    def entry(self,service,s,*rest):
        if self.h==241:
            # The original binding fixture simulates _run. Apply the actual two-line
            # pinned expression after GO, before its first write, with synthetic values.
            base=service.verified_transfer_for_this_process
            def receive():
                grant=base()
                assert self.b.caps[241].held and 'spent' in self.d
                blocks=9 if self.b.test=='late free' else 10
                C.original_floor(json.loads(self.d['permit']),blocks,32)
                return grant
            service.verified_transfer_for_this_process=receive
        return super().entry(service,s,*rest)
F.Port=Port

class World(F.World):
    def __init__(self,host,test,step,guard):
        super().__init__('context exit' if test=='pc exit' else None)
        self.dep_calls=0
        self.host,self.test,self.guard=host,test,guard
        self.pc_end=threading.Event()
        self.requested=threading.Event()
        self.ok=set()
        self.caps={h:C.Port(self,h,test if host==h else None,step) for h in H.HOSTS}
        # Each single-port delta fixture seeds the other side. Erase both fake
        # preliminary announcements so the original joint path must publish each.
        self.published.clear()
        assert not self.handles and not self.claims and not self.launched
    @contextmanager
    def claim_once(self,h,oid,issue,until):
        with super().claim_once(h,oid,issue,until) as port:
            yield port
            if self.test=='late supervisor' and h==self.host:
                assert (self.requested if self.guard else self.pc_end).wait(5)
                assert h in self.term and self.exit[h]==0
                raise ValueError('injected supervisor failure')

def exercise(host=None,test=None,step='admit',guard=True):
    b=World(host,test,step,guard)
    result,err={},{}
    def run(h):
        try:
            if h=='pc':
                result[h]=B.B.relay_pc(H,F.J,b.order(),b)
            else:
                result[h]=H.supervise(b.order(),h,b)
                with b.cv:
                    b.ok.add(h)
                    b.cv.notify_all()
        except BaseException as ex:
            err[h]=ex
            b.hold(b.oid,h)
        finally:
            if h=='pc': b.pc_end.set()
    threads=[threading.Thread(target=run,args=(h,)) for h in (241,142,'pc')]
    for t in threads:t.start()
    for t in threads:t.join(7)
    assert all(not t.is_alive() for t in threads)
    assert all(isinstance(e,ValueError) for e in err.values()),err
    saved='reconciled' in b.stores['pc']
    returned=result.get('pc')==b.tag
    if test is None:
        assert not err and not b.stop and b.ok=={241,142} and returned and saved
        assert b.exit=={241:0,142:0} and b.dep_calls==1
        assert b.caps[241].events==['admit','spend','retained','spent']
        assert b.caps[142].events==b.caps[241].events+['access','receive_history.access.json']
        assert b.stores[142]['inputs.json']==F.enc(B.pre)
        assert json.loads(b.stores['pc']['reconciled'])['terminals']=={str(h):F.sha(v) for h,v in b.term.items()}
    elif test=='late supervisor':
        assert str(err[host])=='injected supervisor failure' and b.stop
        assert b.exit=={241:0,142:0}
        assert (saved,returned,'pc' in err)==(not guard,not guard,guard)
    elif test=='pc exit':
        assert 'pc' in err and b.stop and saved and not returned
    else:
        assert host in err and b.stop and not saved and not returned
        d=b.stores[host]
        assert H.PHASE[host]+'.access.json' not in d
        assert H.PHASE[host]+'.done.json' not in d
        if step=='admit':assert host not in b.launched
        assert ('spent' in d)==b.caps[host].held==(step=='access')
        if test!='late free':assert host not in b.handles
        else:assert host in b.handles
    print('host=%s case=%s stage=%s guard=%s saved=%s returned=%s hold=%s'%(
        host,test,step if test not in (None,'late supervisor','pc exit') else '-',guard,saved,returned,b.stop))

if __name__=='__main__':
    for guard in (False,True):
        exercise(guard=guard)
        for h in H.HOSTS:exercise(h,'late supervisor',guard=guard)
    exercise('pc','pc exit')
    for h in H.HOSTS:
        exercise(h,'old')
        for f in ('free bytes','free nodes','commitment','reserve failed'):
            exercise(h,f,'spend')
    exercise(142,'lost hold','access')
    exercise(142,'free nodes','access')
    exercise(241,'late free','access')
    print('PASS. Expected outcomes for 20 synthetic schedules. Only local states verified, no real issuer or exit evidence.')
