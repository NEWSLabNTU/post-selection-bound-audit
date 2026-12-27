"""Delta only. No OS sample. Reuse old synthetic records, never run the relay or the stations."""
import difflib
import hashlib
import json
import textwrap
from contextlib import contextmanager
from pathlib import Path
from types import ModuleType,SimpleNamespace as NS

D=Path(__file__).resolve().parent
OLD=D.parent/'history_service_pc01'
T=D.parents[3]
W=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel'
def take(p,pin):
    data=p.read_bytes()
    if hashlib.sha256(data).hexdigest()!=pin or p.resolve(strict=True)!=p:
        raise ValueError('pin')
    return data
def module(p,data,name):
    x=ModuleType(name)
    x.__file__=str(p)
    exec(compile(data,str(p),'exec',dont_inherit=True),vars(x))
    return x

old=take(OLD/'history.py','40d1ef120f9eb091c1c5582bf24de0158a403f08a1ce62256fb66b164684836a')
code=take(D/'history.py','14cdfc93fcaa760f746bd115f09a401543ff080c5f93f6431cd67fd5509ed960')
diff=take(D/'history.diff','e0588c2777771d793a504b81684997a550403451207323b79a487197ef1841e6')
assert ''.join(difflib.unified_diff(old.decode().splitlines(True),code.decode().splitlines(True),
            fromfile='history_service_pc01/history.py',tofile='history_service_pc02/history.py')).encode()==diff
H=module(D/'history.py',code,'capacity_history')
F=module(OLD/'synthetic.py',take(OLD/'synthetic.py',
         'a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa'),'fixture')
R=F.R
phase=take(W/'r2/phase.py','0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa')
snippet=textwrap.dedent('\n'.join(phase.decode().splitlines()[154:156]))
assert snippet.startswith('stat=os.statvfs(ROOT)\nneed(')
check241=compile(snippet,'signed phase.py:155-156 (simulated statvfs)','exec')

def original_floor(p,blocks,inodes):
    def statvfs(root):
        assert root=='fixture'
        return NS(f_bavail=blocks,f_frsize=512,f_favail=inodes)
    exec(check241,{'__builtins__':{},'os':NS(statvfs=statvfs),'ROOT':'fixture','permit':p,'need':H.need})

class Port(F.Port):
    step=None
    held=False
    def __init__(self,b,h,fault,at):
        super().__init__(b,h)
        self.fault,self.at=fault,at
        self.events=[]
        self.plan=dict(added_bytes=4096, added_inodes=24, unreflected_bytes=1024, unreflected_inodes=8,
                 host=h,issue=b.a['issue'],spec_sha256=R.sha(R.wire(b.spec)),dev=31,ino=123,
                 basis_sha256=F.pin('estimate'),commitments_sha256=F.pin('outstanding'))
        q=self.plan
        if fault=='under cap': q['added_bytes']=512
        if fault=='no nodes': q['added_inodes']=3 if h==241 else b.spec['files']+10
        if fault=='negative': q['unreflected_bytes']=-1
        if fault=='bool increment': q['added_inodes']=True
        if fault=='wrong host': q['host']=142 if h==241 else 241
        if fault=='wrong spec': q['spec_sha256']=F.pin('foreign')
        if fault=='wrong issue': q['issue']='sibling'
        if fault=='no basis': q['basis_sha256']=q['commitments_sha256']
        p=json.loads(self.d['permit'])
        if fault!='old':
            p.update(required_free_bytes=q['added_bytes']+q['unreflected_bytes'],
                     required_inodes=q['added_inodes']+q['unreflected_inodes'],
                     capacity_sha256=R.sha(R.wire(q)))
        for key in ('required_free_bytes','required_inodes','capacity_sha256'):
            if fault=='missing '+key: del p[key]
        for key in ('required_free_bytes','required_inodes'):
            for label,val in (('zero',0),('boolean',True),('float',float(p.get(key,0))),('short',p.get(key,0)-1)):
                if fault==label+' '+key:p[key]=val
        self.d['permit']=R.wire(p)
        b.a['permit_pins'][str(h)]=R.sha(self.d['permit'])
        b.raw=R.wire(b.a)
        b.oid=R.sha(b.raw)
        self.order=H.Order(R,b.raw,b.oid)
        other=142 if h==241 else 241
        b.published[other]=R.wire(b.pubs[other])

    def bad(self,case):return self.step==self.at and self.fault==case
    @contextmanager
    def capacity_lock(self,oid,h,step,u):
        assert oid==self.b.oid and h==self.h and self.step is None
        self.step=step
        self.events.append(step)
        try:yield self
        finally:self.step=None
    def authenticated_increment(self,oid,h,u):
        assert self.step and h==self.h and oid==self.b.oid
        return R.wire(dict(self.plan,added_bytes=4097) if self.bad('independent budget') else self.plan)
    def authenticated_outstanding(self,oid,h,dev,u):
        assert dev==31 and oid==self.b.oid
        return R.wire(dict(order=oid,host=h,dev=dev,
                commitments_sha256=F.pin('other' if self.bad('origin') else 'outstanding'),
                unreflected_bytes=1025 if self.bad('commitment') else 1024,unreflected_inodes=8))
    def stat_bound_root(self,oid,h,step,u):
        assert step==self.step and oid==self.b.oid
        return dict(dev=32 if self.bad('other volume') else 31,ino=124 if self.bad('other root') else 123,
              f_bavail=9 if self.bad('free bytes') else 10,f_frsize=True if self.bad('bad unit') else 512,
              f_favail=31 if self.bad('free nodes') else 32,
              monotonic_ns=0 if self.bad('stale') else self.b.monotonic_ns())
    def retain_once(self,oid,h,pin,u):
        assert self.step=='spend' and not self.held and pin==R.sha(R.wire(self.plan))
        if self.bad('reserve failed'):return False
        self.held=True
        self.events.append('retained')
        return True
    def retained(self,oid,h,pin,u):
        assert self.step=='access' and pin==R.sha(R.wire(self.plan))
        return self.held and not self.bad('lost hold')
    def put_exclusive(self,name,raw,u):
        assert self.held and self.step=={'spent':'spend','receive_history.access.json':'access'}[name]
        self.events.append(name)
        return super().put_exclusive(name,raw,u)

def probe(h,fault=None,at='admit'):
    b=F.World()
    port=Port(b,h,fault,at)
    o=port.order
    lease=H.Lease(o,h,port,H.Window(o,b))
    step='admit'
    try:
        H.capacity(lease,'admit')
        svc=H.Service(lease)
        assert svc.publish_public_once(b.pubs[h])
        step='spend'
        svc.verified_transfer_for_this_process()
    except ValueError:
        assert fault and not b.handles
        if at=='admit': assert step=='admit' and h not in b.published
        if at=='spend': assert 'spend' in port.events and step=='spend'
        if at=='access':
            assert port.held and 'spent' in port.d and 'access' in port.events
        else:assert 'spent' not in port.d
        assert 'receive_history.access.json' not in port.d
        return
    assert fault is None,(h,fault,at)
    expect=['admit','spend','retained','spent']
    if h==142:expect+=['access','receive_history.access.json']
    assert port.events==expect and b.handles==[h]
    return json.loads(port.d['permit'])

if __name__=='__main__':
    assert __debug__
    for h in (241,142):
        p=probe(h)
        assert p['required_free_bytes']==5120 and p['required_inodes']==32
        cases=['old','wrong spec','wrong issue','wrong host','no basis','negative','no nodes','bool increment',
               'missing capacity_sha256']
        if h==142:cases+=['under cap']
        cases+=[kind+' '+k for kind in ('missing','boolean','zero','float','short')
                      for k in ('required_free_bytes','required_inodes')]
        for x in cases:probe(h,x)
        live=['independent budget','origin','commitment','other volume','other root','bad unit',
              'free bytes','free nodes','stale']
        for x in live:
            probe(h,x,'admit')
            probe(h,x,'spend')
            if h==142:probe(h,x,'access')
        probe(h,'reserve failed','spend')
        if h==142:probe(h,'lost hold','access')
        print('SIMULATED host',h,'equal floor pass, admit refusals',len(cases)+len(live),
              'before spend refusals',len(live)+1,'after spend before access refusals',len(live)+1 if h==142 else 0)
        if h==241:
            original_floor(p,10,32)
            for v in [(9,32),(10,31)]:
                try:original_floor(p,*v)
                except ValueError:pass
                else:raise AssertionError('original gate')
            print('SIMULATED frozen phase.py:155-156 local stat stand-in: exact pass, two drops refused')
    print('Delta only. No host sampling, research data, remote processes or relay execution.')
