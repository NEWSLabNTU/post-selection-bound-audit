"""Offline PC03 joint check. Reuse pinned test ports. Threads model outcomes, not OS exits."""
import hashlib
import json
import threading
from contextlib import contextmanager
from pathlib import Path
from types import ModuleType

assert __debug__
p=Path(__file__).resolve().with_name('wf_history_integrated01.py')
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6002a38a3c77a5bfa0d996983811e5098609112c700e92b65d88c3a4de0880a7'
X=ModuleType('prior_synthetic_helpers')
X.__file__=str(p)
exec(compile(raw,str(p),'exec',dont_inherit=True),vars(X))
B,F,R=X.B,X.F,X.F.R
q=X.D.parent/'history_service_pc03/history.py'
src=X.pin(q,'50eb8c00ad3675ae3224beaaffa4aa5b9ce1fb4507fb05f95073aed6b5d668b4')
assert src.split(b"        l.save('terminal.pending',t)")[0]==X.C.code.split(b"        l.save('terminal',t)")[0].split(b"        # Never publish")[0]+b"        # Never publish from the supervisor. Its independent waiter owns release.\n"
H=F.H=B.H=X.C.H=X.H=X.load('combined03',q,src)
print('PC03 under test, prior capacity and binding fixtures, mock exits, no real roles.')

class Port(X.Port):
    def authenticated_runs(self,oid,tag,u):
        assert oid==self.b.oid and tag==self.b.tag
        return R.wire(self.b.roster)
    def authenticated_session(self,oid,u):
        assert self.h=='accept_pc' and oid==self.b.oid
        return self.b.tag
    def current_run(self,oid,u):
        assert oid==self.b.oid
        return self.b.roster['pc'] if self.h=='pc' or self.b.test=='self accept' else F.pin('other owner')
    def bound_job(self,oid,h,job,u):
        assert oid==self.b.oid and job is self.b.jobs[h]
        return self.b.roster[str(h)]['job']
    def authenticated_exit(self,oid,h,tag,kind,ref,u):
        b=self.b
        assert oid==b.oid and tag==b.tag
        assert ref==(b.roster['pc'] if kind=='pc' else b.roster[str(h)][kind])
        if kind=='supervisor':
            b.asked[h].set()
            b.wait(lambda:h in b.ok)
        elif kind=='pc':
            assert b.finished and self.h=='accept_pc'
        else:
            assert b.jobs[h].poll()==0
        rec=dict(order=oid,host=h,session=tag,kind=kind,run=ref,exited=True,rc=0,clear=True)
        if kind in ('supervisor','pc'):
            key='reconciled.pending' if kind=='pc' else 'terminal.pending'
            rec.update(claim_closed=h in b.closed,pending_sha256=R.sha(b.stores[h][key]))
        if h==b.host and b.test==kind+' rc':
            rec['rc']=1
        if h==b.host and b.test=='changed exit' and self.h=='accept_pc' and kind=='supervisor':
            rec['pending_sha256']=F.pin('wrong')
        if h==b.host and b.test=='unclosed' and kind in ('supervisor','pc'):
            rec['claim_closed']=False
        if self.h=='pc':
            b.proofs[h][kind]=rec
        return R.wire(rec)
    def read_released_terminal(self,oid,h,tag,digest,proof,u):
        b=self.b
        assert self.h=='pc' and h in b.ok and h in b.closed and oid==b.oid and tag==b.tag
        assert h not in b.released and proof==R.sha(R.wire(b.proofs[h]))
        assert len(b.proofs[h])==(3 if b.bridge else 2)
        value=b.stores[h]['terminal.pending']
        assert R.sha(value)==digest
        b.released.add(h)
        return value
    def authenticated_terminal(self,*args):
        raise AssertionError('legacy release path')
    def publish_terminal_once(self,*args):
        raise AssertionError('early release')
F.Port=Port

class World(X.World):
    def __init__(self,host,test,step,bridge):
        super().__init__(host,test,step,False)
        self.bridge=bridge
        self.asked={h:threading.Event() for h in H.HOSTS}
        self.proofs={h:{} for h in H.HOSTS}
        self.closed=set()
        self.released=set()
        self.finished=False
        self.adopted=None
        self.stores['accept_pc']=self.stores['pc']
        r=self.roster=dict(order=self.oid,session=self.tag,pc=F.pin('PC'))
        for i,h in enumerate(H.HOSTS):
            r[str(h)]=dict(supervisor=F.pin(('supervisor',h)),job=F.pin(('job',h)),
                           bridge=F.pin(('bridge',h)) if bridge else None,argv_sha256=self.a['argv_sha'][i])
    @contextmanager
    def claim_once(self,h,oid,issue,until):
        with F.World.claim_once(self,h,oid,issue,until) as port:
            yield port
            if h==self.host and self.test=='late supervisor':
                assert self.asked[h].wait(4)
                assert 'terminal.pending' in self.stores[h] and self.exit[h]==0
                raise ValueError('injected delayed exit')
            if h=='accept_pc' and self.test=='late accept':
                raise ValueError('delayed final context')
        self.closed.add(h)
    def adopt_if_clear_once(self,oid,role,decision,u):
        assert self.finished and role=='accept_pc' and self.closed=={241,142,'pc','accept_pc'}
        assert oid==self.oid and self.adopted is None and self.released=={241,142}
        d=json.loads(decision)
        assert d['order']==oid and d['session']==self.tag and d['stage']=='project'
        assert d['pending_sha256']==R.sha(self.stores['pc']['reconciled.pending'])
        assert d['runs_sha256']==R.sha(R.wire(self.roster))
        if self.test=='final STOP':self.hold(oid,role)
        if self.stop:return False
        self.adopted=decision
        return True

def run(h0=None,test=None,step='admit',bridge=True):
    b=World(h0,test,step,bridge)
    err,res={},{}
    def work(h):
        try:
            if h=='pc':
                res[h]=B.B.relay_pc(H,F.J,b.order(),b)
            else:
                res[h]=H.supervise(b.order(),h,b)
                with b.cv:
                    assert h in b.closed
                    b.ok.add(h)
                    b.cv.notify_all()
        except BaseException as ex:
            err[h]=ex
            b.hold(b.oid,h)
    ts=[threading.Thread(target=work,args=(h,)) for h in (241,142,'pc')]
    for t in ts:t.start()
    for t in ts:t.join(7)
    assert not any(t.is_alive() for t in ts)
    b.finished=True
    assert all(isinstance(e,ValueError) for e in err.values()),err
    pending='reconciled.pending' in b.stores['pc']
    assert 'reconciled' not in b.stores['pc'] and b.adopted is None
    if not err:
        assert pending and res['pc']==b.tag and b.exit=={241:0,142:0}
        try:res['accept_pc']=H.accept_pc(b.order(),b)
        except ValueError as ex:err['accept_pc']=ex
    if test is None:
        assert not b.stop and not err and res['accept_pc']==R.sha(b.adopted)
        assert b.caps[241].events==['admit','spend','retained','spent']
        assert b.caps[142].events==b.caps[241].events+['access','receive_history.access.json']
    else:
        assert b.stop and err and b.adopted is None and 'accept_pc' not in res
        if test in ('late accept','pc rc','self accept','changed exit','final STOP') or (h0=='pc' and test=='unclosed'):
            assert pending and 'accept_pc' in err
        elif test=='pc exit':
            assert pending and 'pc' in err
        else:
            assert not pending and 'pc' in err and h0 not in b.released
        if test=='late supervisor':
            assert str(err[h0])=='injected delayed exit'
        if test in ('old','free nodes','free bytes','commitment','reserve failed','lost hold','late free'):
            assert h0 in err and (('spent' in b.stores[h0])==(step=='access'))
            assert H.PHASE[h0]+'.access.json' not in b.stores[h0]
            if test=='old':assert h0 not in b.launched
    print('host=%s case=%s bridge=%s pending=%s adopted=%s stop=%s'%(h0,test,bridge,pending,b.adopted is not None,b.stop))

if __name__=='__main__':
    for bridge in (False,True):
        run(bridge=bridge)
        for h in H.HOSTS:run(h,'late supervisor',bridge=bridge)
    for h in H.HOSTS:
        for f in ('supervisor rc','job rc','bridge rc','unclosed','changed exit','old'):
            run(h,f)
        for f in ('free bytes','free nodes','commitment','reserve failed'):
            run(h,f,'spend')
    run(241,'late free','access')
    run(142,'lost hold','access')
    run(142,'free nodes','access')
    for f in ('pc exit','pc rc','unclosed','self accept','late accept','final STOP'):
        run('pc',f)
    print('PASS. 2 accepted, 33 held. Synthetic only. No live authority, payload, or process.')
