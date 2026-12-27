"""Exit handoff only. Synthetic scheduling events and administrative byte stores.
No claimed process, SSH, cryptographic channel, site capacity or real paths are used.
"""
import difflib
import hashlib
import json
import threading
from contextlib import contextmanager
from pathlib import Path
from types import ModuleType

D=Path(__file__).resolve().parent
A=D.parent
def take(path,pin):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=pin or path.resolve(True)!=path:
        raise ValueError('source identity')
    return raw

def module(name,path,raw):
    m=ModuleType(name)
    m.__file__=str(path)
    exec(compile(raw,str(path),'exec',dont_inherit=True),vars(m))
    return m

old=take(A/'history_service_pc02/history.py','14cdfc93fcaa760f746bd115f09a401543ff080c5f93f6431cd67fd5509ed960')
new=take(D/'history.py','50eb8c00ad3675ae3224beaaffa4aa5b9ce1fb4507fb05f95073aed6b5d668b4')
assert ''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),
    fromfile='history_service_pc02/history.py',tofile='history_service_pc03/history.py')).encode()==take(
       D/'history.diff','441b5e9fd0b419a4a50c4324e6e4fdbc6452c892feb907802f698ee5a08751e2')
fixture=A/'history_service_pc01/synthetic.py'
F=module('original_fake_records',fixture,take(fixture,'a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa'))
H=module('history_lifecycle',D/'history.py',new)
R=F.R
pin,sha,wire,enc=F.pin,F.sha,F.wire,F.enc
def prior_admission(l,step):
    # Deliberate test boundary: start after host capacity acceptance, original child already done.
    assert step=='admit' and l.role in (241,142)
H.capacity=prior_admission
ADMIN='accept_pc'
HOSTS=(241,142)
PC='pc'


class Store(F.World):
    def __init__(self,fault,target):
        super().__init__()
        self.case,self.target=fault,target
        self.stores[ADMIN]={}
        self.allow={h:threading.Event() for h in (*HOSTS,PC)}
        self.asked={h:threading.Event() for h in (*HOSTS,PC)}
        self.pending={h:threading.Event() for h in (*HOSTS,PC)}
        self.waited={h:threading.Event() for h in (*HOSTS,PC)}
        self.errors,self.returns={},{}
        self.released=[]
        self.adopted=None
        self.pc_read=0
        self.holds=[]
        self.runmap=dict(order=self.oid,session=self.tag,pc=pin('pc'))
        self.published={h:wire(v) for h,v in self.pubs.items()}
        for i,h in enumerate(HOSTS):
            self.runmap[str(h)]=dict(supervisor=pin('supervisor'+str(h)),
                job=pin('job'+str(h)),bridge=None if fault=='direct' else pin('bridge'+str(h)),
                argv_sha256=self.a['argv_sha'][i])
        self.edge=[]

    def order(self): return H.Order(R,self.raw,self.oid)
    def hold(self,oid,h):
        self.holds.append(h)
        super().hold(oid,h)

    @contextmanager
    def claim_once(self,h,oid,issue,u):
        assert oid==self.oid and h not in self.claims and issue==self.a['issue']
        self.claims.add(h)
        yield Port(self,h)
        if h==ADMIN:
            if self.case=='admin exit':raise ValueError('late adoption context')
            return
        name='reconciled.pending' if h==PC else 'terminal.pending'
        assert name in self.stores[h]
        self.pending[h].set()
        # Scheduler only pauses this simulated worker. The supervisor never asks the PC to proceed.
        assert self.allow[h].wait(4)
        if h==self.target and self.case=='late':raise ValueError('late simulated context')

    def adopt_if_clear_once(self,oid,role,raw,u):
        if self.case=='last stop': self.stop=True
        if self.stop or self.adopted is not None:return False
        assert role==ADMIN and oid==self.oid and not self.errors and all(x.is_set() for x in self.waited.values())
        assert json.loads(raw)['pending_sha256']==sha(self.stores[PC]['reconciled.pending'])
        self.adopted=raw
        return True


class Port(F.Port):
    def wait_child(self,pid,u):
        # Synthetic post-transfer local records. Child completion is deliberately early.
        b,h=self.b,self.h
        o=b.order()
        self.d['spent']=wire(dict(order=o.id,role=h,session=b.tag,votes=H.vote_pins(o,b.tag)))
        self.d[H.PHASE[h]+'.access.json']=enc(H.access(o,h))
        self.d[H.PHASE[h]+'.transport.json']=enc(b.cr)
        self.d[H.PHASE[h]+'.done.json']=enc(H.private_done(o,h,b.ack))
        if h==241:self.d['send_history.ack.json']=enc(b.ack)
        else:
            self.d['project.intent']=enc(dict(stage='project',link=b.spec['link']))
            self.d['project.ack']=enc(b.ack)
            self.d['project142.json']=enc(dict(cache_sha256=pin('index'),windows=1,actions=32,
                     comparison=dict(sha256=pin('comparison')),
                     common=dict(path=self.local_path('common_windows.json'),sha256=pin('common')),
                     preflight=dict(path=self.local_path('inputs.json'),sha256=pin('pre'))))
        b.exit[h]=0
        return pid,0

    def current_run(self,oid,u):
        return pin('pc') if self.h==PC or self.b.case=='self acceptance' else pin('admin')
    def authenticated_session(self,oid,u):return self.b.tag
    def authenticated_runs(self,oid,tag,u):
        assert self.h in (PC,ADMIN) and oid==self.b.oid and tag==self.b.tag
        return wire(self.b.runmap)
    def bound_job(self,oid,h,job,u):
        assert job is self.b.jobs[h]
        return self.b.runmap[str(h)]['job']
    def publish_terminal_once(self,*a):
        raise AssertionError('supervisor published before wait')
    def authenticated_terminal(self,*a):
        raise AssertionError('released without external exit evidence')
    def authenticated_exit(self,oid,h,tag,kind,ref,u):
        b=self.b
        b.edge.append((self.h,h,kind))
        assert oid==b.oid and tag==b.tag
        row=dict(order=oid,host=h,session=tag,kind=kind,run=ref,exited=True,rc=0,clear=True)
        if kind in ('supervisor','pc'):
            # Only the scheduler can attest the join, separately from child and job waits.
            b.asked[h].set()
            assert b.waited[h].wait(4)
            if h in b.errors: raise ValueError('independent wait failed')
            name='reconciled.pending' if h==PC else 'terminal.pending'
            row.update(claim_closed=True,pending_sha256=sha(b.stores[h][name]))
            if h in HOSTS:assert row['pending_sha256']==b.returns[h]
        if h==b.target:
            if b.case=='bridge' and kind=='bridge':row['rc']=1
            if b.case=='job' and kind=='job':row['rc']=1
            if b.case=='wrong run' and kind=='supervisor':row['run']=pin('other')
            if b.case=='wrong order' and kind=='supervisor':row['order']=pin('other')
            if b.case=='uncertain' and kind=='supervisor':row['exited']=False
            if b.case=='no close' and kind=='supervisor':row['claim_closed']=False
            if b.case=='changed' and kind=='supervisor':row['pending_sha256']=pin('other')
            if b.case=='rc' and kind in ('pc','supervisor'):row['rc']=3
            if b.case=='bool' and kind in ('pc','supervisor'):row['rc']=False
            if b.case=='stop' and kind in ('pc','supervisor'):row['clear']=False
            if b.case=='old attestation' and self.h==ADMIN and kind=='supervisor':row['pending_sha256']=pin('stale')
        return wire(row)

    def read_released_terminal(self,oid,h,tag,digest,proof,u):
        b=self.b
        assert self.h==PC and b.waited[h].is_set() and h not in b.errors
        assert b.jobs[h].returncode==0
        assert (PC,h,'job') in b.edge and (PC,h,'supervisor') in b.edge
        if b.case!='direct':assert (PC,h,'bridge') in b.edge
        if digest!=sha(b.stores[h]['terminal.pending']):raise ValueError('terminal mismatch')
        b.released.append(h)
        return b.stores[h]['terminal.pending']

    def read_bound(self,name,u):
        b=self.b
        if self.h==ADMIN:
            assert name=='reconciled.pending' and b.waited[PC].is_set() and PC not in b.errors
            b.pc_read+=1
            return b.stores[PC][name]+(b'x' if b.case=='pc bytes' else b'')
        return super().read_bound(name,u)


def exercise(case,target=None):
    b=Store(case,target)
    def worker(h):
        try:
            o=b.order()
            if h==PC:
                registrar=H.Registrar(o,b,b)
                with registrar.consume_once('project') as live:
                    jobs,pins=live.approved_binary_handles()
                    # No second transport exercise. Start at the successful synthetic pump handoff.
                    for job in jobs:
                        job.stdin.close()
                        assert job.wait(timeout=1)==0
                    assert b.exit=={241:0,142:0}
                    pc={k:b.cr[k] for k in ('wire_bytes','wire_sha256','frames','session')}
                    pc.update(eof=True,exit_codes=[0,0])
                    x,y=[live.authenticated_closure(i) for i in HOSTS]
                    assert R.reconcile(o.spec,live.public241,live.public142,b.tag,pc,x,y)
                    assert live.commit_and_readback(pc,x,y)
                b.returns[h]=b.tag
            elif h==ADMIN:
                b.returns[h]=H.accept_pc(o,b,b)
            else:
                b.returns[h]=H.supervise(o,h,b,b)
        except BaseException as ex:
            b.errors[h]=ex

    ts={}
    def start(h):
        ts[h]=threading.Thread(target=worker,args=(h,))
        ts[h].start()
    def release(h):
        b.allow[h].set()
        ts[h].join(5)
        assert not ts[h].is_alive(),(h,b.errors)
        b.waited[h].set()
    def joined(h):
        ts[h].join(5)
        assert not ts[h].is_alive() and all(isinstance(e,ValueError) for e in b.errors.values()),b.errors

    for h in HOSTS:
        start(h)
        assert b.pending[h].wait(3),b.errors
    assert not b.released and not b.term
    start(PC)
    # Pause each host at the old publication boundary until the new observer reaches the wait.
    for h in HOSTS:
        earlier_refusal = h==142 and target==241 and case!='old attestation'
        if not earlier_refusal and not (h==target and case in ('job','bridge')):
            assert b.asked[h].wait(3),b.errors
        assert h not in b.released and 'reconciled.pending' not in b.stores[PC]
        release(h)
    if target in HOSTS and case!='old attestation':
        joined(PC)
        assert b.stop and PC in b.errors and PC not in b.returns
        assert not b.adopted and target not in b.released and 'reconciled.pending' not in b.stores[PC]
        if case=='late':assert str(b.errors[target])=='late simulated context'
    else:
        assert b.pending[PC].wait(3),b.errors
        assert b.released==[241,142] and not b.adopted
        if case=='self acceptance':
            release(PC)
            start(ADMIN)
        else:
            # Force the external reviewer to encounter a still running PC foreground process.
            start(ADMIN)
            assert b.asked[PC].wait(3),b.errors
            assert not b.adopted and b.pc_read==0
            release(PC)
        joined(ADMIN)
        if case in ('normal','direct'):
            assert not b.errors and not b.stop and b.returns[ADMIN]==sha(b.adopted)
            assert b.pc_read==1
        else:
            assert ADMIN in b.errors and b.stop and b.adopted is None and ADMIN not in b.returns
            if case=='late':assert str(b.errors[PC])=='late simulated context'
    assert 'reconciled' not in b.stores[PC]
    assert all(not t.is_alive() for t in ts.values())
    print(case,target,'child_exits',list(b.exit[h] for h in HOSTS),
          'released',b.released,'pc_pending','reconciled.pending' in b.stores[PC],
          'pc_return',PC in b.returns,'adopted',b.adopted is not None,'hold',b.stop)


if __name__=='__main__':
    assert __debug__
    exercise('normal')
    exercise('direct')
    for h in HOSTS:
        for f in ('late','bridge','job','wrong run','wrong order','uncertain','no close','rc','bool','stop','changed'):
            exercise(f,h)
    for f in ('late','rc','bool','stop','pc bytes','self acceptance','admin exit','last stop'):
        exercise(f,PC)
    exercise('old attestation',142)
    print('SYNTHETIC lifecycle: 2 adopted, 22 stopped before PC stage, 9 stopped before adoption')
