"""Independent PC-only integration of the candidate with the original in-memory simulation.
Jobs are inert objects with fragmented in-memory streams. There are no system, network or data jobs."""
from pathlib import Path
from types import ModuleType
import hashlib,threading
assert __debug__
D=Path(__file__).resolve().parent
def module(name,p,pin):
    x=p.read_bytes()
    assert p.resolve(strict=True)==p and hashlib.sha256(x).hexdigest()==pin
    a=ModuleType(name)
    a.__file__=str(p)
    exec(compile(x,str(p),'exec',dont_inherit=True),vars(a))
    return a
A=module('prior',D/'wf_history_accept_pc03_01.py','7ae98d3bff471fd77cf95fc0bc995b014762f743c1f31ec552b5835cc7dbe8fa')
U=module('boundary',D.parent/'cl1330_keyan10/wf/approval22/history_service_pc04/check_handoff.py',
         'cb7084ee0222adb2b160c69aa689e7da4485d50a9efe129bcfbed37a19462fd8')
H,F,R,P=A.H,A.F,A.R,U.P
assert H.HOSTS==U.H.HOSTS==(241,142)
class Joint(A.World):
    def __init__(self,case,first):
        super().__init__(None,case,'admit',True)
        self.case,self.first,self.runs=case,first,self.roster
        self.ready,self.links,self.wrap,self.sealed={},{},{},None
        self.reviews,self.issued,self.bound,self.steps=[],[],[],[]
        self.args=[F.synthetic_args(h) for h in H.HOSTS]
        self.jobs.clear()
        self.seen=set()
        self.acknowledged=False

class Port(A.Port):
    authenticated_plan=U.Port.authenticated_plan
    mark_ready_once=U.Port.mark_ready_once
    authenticated_ready=U.Port.authenticated_ready
    wait_release=U.Port.wait_release
    authenticated_runs_hash=U.Port.authenticated_runs_hash
    binary_jobs_once=U.Port.binary_jobs_once
    bound_job=U.Port.bound_job
    def request_local_review_once(self,*args):
        with self.b.cv:
            value=U.Port.request_local_review_once(self,*args)
            self.b.cv.notify_all()
            return value
    def authenticated_go(self,oid,h,tag,u):
        self.b.wait(lambda:h in self.b.reviews)
        return super().authenticated_go(oid,h,tag,u)
    def wait_child(self,pid,u):
        b,h=self.b,self.h
        order=b.order()
        wrapped=b.wrap[h]=P.StationPort(H,order,h,self,b.spec)
        try:
            H.child(order,h,wrapped,u,self.entry,b)
            assert h==142
            rc=0
        except SystemExit as exc:
            assert h==241
            rc=exc.code
        with b.cv:
            b.exit[h]=rc
            b.cv.notify_all()
        return pid,rc
    def submit_once(self,oid,h,tag,args,u):
        b=self.b
        assert h==H.HOSTS[len(b.issued)] and tuple(F.synthetic_args(h))==args
        assert not b.links and not b.handles and b.steps[-1]==('pc','launch')
        with b.cv:
            b.jobs[h]=F.Job(b,h)
            b.issued.append(h)
            if len(b.issued)==2:
                k=b.first
                b.links[k]=R.wire(dict(order=oid,host=k,session=tag,run=b.runs[str(k)],ready_sha256=R.sha(b.ready[k])))
                b.cv.notify_all()
        return b.jobs[h]
    def authenticated_connection(self,oid,h,tag,u):
        b=self.b
        with b.cv:
            if self.h=='pc':
                # Force one local attachment to have reached the waiting point.
                b.wait(lambda:b.wrap[b.first].state=='connected')
                assert not b.handles and len(b.issued)==2
                if b.case=='lost other':raise ValueError('second connection not delivered')
                if len(b.links)==1:
                    k=383-b.first
                    b.links[k]=R.wire(dict(order=oid,host=k,session=tag,run=b.runs[str(k)],ready_sha256=R.sha(b.ready[k])))
                    b.cv.notify_all()
            b.wait(lambda:h in b.links)
            return b.links[h]
    def release_if_clear_once(self,oid,tag,record,u):
        b=self.b
        b.wait(lambda:all(b.wrap[k].state=='connected' for k in H.HOSTS))
        proof=U.Port.release_if_clear_once(self,oid,tag,record,u)
        if b.case=='lost return':
            # The single publication already exists, delay its response to the PC.
            b.wait(lambda:b.started)
            raise ValueError('release response lost')
        b.acknowledged=(proof==record)
        return proof
    def stream(self,*args,**kw):
        b=self.b
        assert b.sealed is not None and b.bound==[241,142] and 'send_history.access.json' in self.d
        with b.cv:
            b.started=True
            b.cv.notify_all()
        return super().stream(*args,**kw)
    def take_pair_once(self,oid,tag,u):
        b=self.b
        with b.cv:
            H.need(not b.stop)
            assert b.sealed and b.wrap[self.h].state=='released'
            result=super().take_pair_once(oid,tag,u)
            b.cv.notify_all()
            return result
F.Port=Port

def test(case,first):
    b=Joint(case,first)
    b.started=False
    err,res={},{}
    def run(h):
        try:
            if h=='pc':
                res[h]=P.relay_pc(H,F.J,b.order(),b,dict(b.spec))
            else:
                res[h]=H.supervise(b.order(),h,b)
                with b.cv:
                    assert h in b.closed
                    b.ok.add(h)
                    b.cv.notify_all()
        except BaseException as exc:
            err[h]=exc
            b.hold(b.oid,h)
    ts=[threading.Thread(target=run,args=(h,)) for h in (first,383-first,'pc')]
    for t in ts:t.start()
    for t in ts:t.join(8)
    assert not any(t.is_alive() for t in ts)
    b.finished=True
    assert b.issued==[241,142] and set(b.reviews)=={241,142} and len(b.reviews)==2
    assert all('spent' in b.stores[k] for k in (241,142,'pc'))
    assert 'receive_history.access.json' in b.stores[142]
    send='send_history.access.json' in b.stores[241]
    pending='reconciled.pending' in b.stores['pc']
    if case=='OK':
        assert not err and not b.stop and b.started and b.acknowledged and pending and send
        assert res['pc']==b.tag and H.accept_pc(b.order(),b)==R.sha(b.adopted)
    else:
        assert 'pc' in err and 'pc' not in res and all(isinstance(x,ValueError) for x in err.values()),err
        assert b.stop and not b.acknowledged and not pending and b.adopted is None
        if case=='lost return':
            assert str(err['pc'])=='release response lost' and b.started and send and b.sealed is not None
        else:
            assert not b.started and not send and b.sealed is None and not b.handles
    print('first',first,'case',case,'released',b.sealed is not None,'PC_saw_release',b.acknowledged,
          'access241',send,'access142',True,'PC_pending',pending,'accepted',b.adopted is not None)

if __name__=='__main__':
    for first in (241,142):
        for case in ('OK','lost other','revoke in lock','lost return'):
            test(case,first)
    print('Both handoff orders, including loss after publication. No real run, service, keys or payloads.')
