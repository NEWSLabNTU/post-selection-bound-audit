"""Ordering experiment on the approved local memory-only fixture.
No launcher, socket, filesystem data, study input, actual credential or real vote.
"""
from pathlib import Path
from contextlib import contextmanager
from types import ModuleType
import hashlib
import json
import re
import threading

assert __debug__
T=Path(__file__).resolve().parents[1]
D=T/'cl1330_keyan10/wf/approval22/history_service_pc03'

def read(p,h):
    assert p.resolve(strict=True)==p and T in p.parents
    raw=p.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h,p.name
    return raw

doc=read(D/'IMPLEMENTATION_PC.md','edabe509869c1400fc4df253705e08448de7ed790f821e1fcac03786cb55218b')
audit=read(D/'CLAIMS_IMPLEMENTATION_PC.txt','18017c1fde0168322802a27bf06dd5d11fa5985dbe2d7832713daa652497edd6')
assert audit.decode('utf-8-sig').splitlines()[-1]=='RESULT: PASS'
n=0
for row in doc.decode('utf-8-sig').splitlines():
    if not re.match(r'^C\d+ \| ',row):continue
    label,kind,f,h=row.split(' | ')
    n+=1
    assert label=='C%02d'%n and kind=='sha' and f.startswith('T5\\')
    read(T/f[3:],h)
assert n==38
print('IMPLEMENTATION_PC 38/38, document and receipt SHA matched.')
p=Path(__file__).resolve().with_name('wf_history_accept_pc03_01.py')
A=ModuleType('checks03')
A.__file__=str(p)
exec(compile(read(p,'7ae98d3bff471fd77cf95fc0bc995b014762f743c1f31ec552b5835cc7dbe8fa'),str(p),'exec',dont_inherit=True),vars(A))
H,F,R=A.H,A.F,A.R

class TestPort(A.Port):
    def take_pair_once(self,oid,tag,until):
        b,h=self.b,self.h
        assert oid==b.oid and tag==b.tag and 'spent' in self.d
        assert ('receive_history.access.json' in self.d)==(h==142)
        assert 'send_history.access.json' not in self.d
        with b.cv:
            assert h not in b.ready
            b.ready[h]=dict(host=h,session=tag,order=oid,spent=R.sha(self.d['spent']))
            b.cv.notify_all()
        b.wait(lambda:h in b.connected and (not b.guarded or b.release))
        result=super().take_pair_once(oid,tag,until)
        with b.cv:
            b.handovers.add(h)
            b.cv.notify_all()
        return result
    def stream(self,*args,**kw):
        b=self.b
        assert self.h==241 and 'send_history.access.json' in self.d
        with b.cv:
            b.sender_entry=True
            b.before_pair=not b.release
            b.cv.notify_all()
        return super().stream(*args,**kw)
    def authenticated_runs(self,*args):
        assert self.b.roster is not None and len(self.b.connected)==2
        return super().authenticated_runs(*args)
    def binary_jobs_once(self,*args):
        assert len(self.b.jobs)==2 and self.b.roster is not None
        return super().binary_jobs_once(*args)
    def bound_job(self,oid,h,job,u):
        out=super().bound_job(oid,h,job,u)
        if h==142 and self.b.test=='wrong job':return F.pin('unrelated')
        self.b.verified.add(h)
        return out
F.Port=TestPort

class World(A.World):
    def __init__(self,test,guard,first):
        super().__init__(None,test,'admit',True)
        self.guarded,self.first=guard,first
        self.ready,self.jobs={},{}
        self.later,self.roster=self.roster,None
        self.handovers,self.verified=set(),set()
        self.connected=set()
        self.release=self.sender_entry=self.before_pair=False

class CheckedPair:
    def __init__(self,original,b):
        self.original,self.b=original,b
    def __getattr__(self,name):
        return getattr(self.original,name)
    def approved_binary_handles(self):
        jobs,pins=self.original.approved_binary_handles()
        b=self.b
        assert all(j is b.jobs[h] for h,j in zip(H.HOSTS,jobs)) and b.verified==set(H.HOSTS)
        assert all(j.poll() is None for j in jobs)
        assert self.original.state=='relaying'
        self.original.l.check()
        with b.cv:
            assert not b.release and b.connected==set(H.HOSTS)
            if b.guarded:assert not b.handovers
            if b.test=='late stop':raise ValueError('late stop')
            b.release=True
            b.cv.notify_all()
        return jobs,pins

class Adapter:
    def __init__(self,b,approved):
        self.b=b
        self.reg=H.Registrar(b.order(),b)
        self.approved=R.wire(R.validate(approved))
    @contextmanager
    def consume_once(self,requested):
        b=self.b
        # This check must not first happen after yielding to join142_pc.
        if b.guarded:H.need(self.approved==R.wire(self.reg.order.spec))
        with self.reg.consume_once(requested) as live:
            assert live.pair_sha256==b.tag and 'spent' in b.stores['pc']
            if b.guarded:H.need(self.approved==R.wire(live.spec))
            b.wait(lambda:len(b.ready)==2)
            for h in H.HOSTS:
                proof=dict(order=b.oid,host=h,session=b.tag,spent=R.sha(b.stores[h]['spent']))
                row=b.ready[h]
                if b.test=='stale ready' and h==142:row=dict(row,session=F.pin('stale'))
                H.need(R.wire(proof)==R.wire(row))
            for h in H.HOSTS:
                assert not b.connected
                live.l.check()
                if h==142 and b.test=='second job unavailable':raise ValueError('no second job')
                b.jobs[h]=F.Job(b,h)  # invalid, memory-only jobs
            for h in (b.first,383-b.first):
                with b.cv:
                    if b.connected and b.test=='second connection unavailable':
                        raise ValueError('no second connection')
                    b.connected.add(h)
                    b.cv.notify_all()
                if not b.guarded:
                    b.wait(lambda:b.sender_entry if h==241 else h in b.handovers)
            # Fixture identities become visible together. No data movement required.
            b.roster=b.later
            yield CheckedPair(live,b)

def simulate(test=None,guard=True,first=241):
    b=World(test,guard,first)
    spec=dict(b.spec)
    if test=='different approved spec':spec['expires_ns']+=1
    results,errors={},{}
    def run(h):
        try:
            if h=='pc':
                results[h]=F.J.relay_one(Adapter(b,spec),spec)
            else:
                results[h]=H.supervise(b.order(),h,b)
                with b.cv:
                    b.ok.add(h)
                    b.cv.notify_all()
        except BaseException as ex:
            errors[h]=ex
            b.hold(b.oid,h)
    tasks=[threading.Thread(target=run,args=(h,)) for h in (first,383-first,'pc')]
    for t in tasks:t.start()
    for t in tasks:t.join(7)
    assert all(not t.is_alive() for t in tasks)
    b.finished=True
    assert all(isinstance(e,ValueError) for e in errors.values()),errors
    sent='send_history.access.json' in b.stores[241]
    recv='receive_history.access.json' in b.stores[142]
    if test is None:
        assert not errors and results['pc']==b.tag
        assert H.accept_pc(b.order(),b)==R.sha(b.adopted)
        assert sent and recv and b.release and b.sender_entry and not b.before_pair and not b.stop
    else:
        assert 'pc' in errors and 'pc' not in results and b.stop and b.adopted is None
        assert not b.release and 'reconciled.pending' not in b.stores['pc']
        if guard:assert not b.handovers and not sent
        if test=='different approved spec' and guard:
            assert 'spent' not in b.stores['pc'] and not b.jobs
        else:
            assert recv and 'spent' in b.stores[241]
            assert len(b.jobs)=={'stale ready':0,'second job unavailable':1}.get(test,2)
        if not guard and first==241:assert sent and b.sender_entry and b.before_pair
    print('test=%s first=%d paired=%s jobs=%d send_access=%s receive_access=%s adopted=%s'%(
           test,first,guard,len(b.jobs),sent,recv,b.adopted is not None))

if __name__=='__main__':
    for h in (241,142):
        simulate(first=h)
        for guarded in (False,True):
            simulate('second connection unavailable',guarded,h)
        for fault in ('stale ready','second job unavailable','wrong job','late stop'):
            simulate(fault,True,h)
    for guarded in (False,True):
        simulate('different approved spec',guarded)
    print('All expectations met. This tests a proposed schedule, not a live bridge or issuer.')
