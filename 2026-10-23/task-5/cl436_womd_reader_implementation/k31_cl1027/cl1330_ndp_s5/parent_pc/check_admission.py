"""PC-only arithmetic and admission boundary. Synthetic units, no machine observation."""
import sys,json,tempfile,time
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import asdict
here=Path(__file__).resolve().parent
s=here.parent
sys.path[:0]=[str(here),str(s/'advance_pc'),str(s.parents[2]/'cl1330_keyan10'/'ndp')]
import parent as p
import bridge
from admission import Reservation as R,Admission,growth,identity
from first_bucket import headroom

scope=dict(mode='integrated',site='S5',scope='E9',model='NDPNet',training='pending_control',host='241',
           groups=107,entropy=125705,pins=[p.FIRST,p.BUCKETS,p.READER])
t=p.Ticket(identity(scope),'fixture',(5,6),2,1e-6,20,200,1200,100000,10,100000,'fixture')
jobs=(R('K6','running','exclusive',70,(('bank',27),('k-anon',13))),
      R('T1','outstanding','exclusive',91),R('a02','running','a',20,(('a-anon',8),)),
      R('WF','released','wf',24))
assert headroom(100,growth(jobs))[0]==37
assert headroom(100,growth((jobs[0],R('T1','outstanding','separate',91),*jobs[2:])))[0]==-33
try:growth((*jobs,R('other','running','extra',2,(('bank',1),))))
except ValueError:pass
else:raise AssertionError('double resident')
with tempfile.TemporaryDirectory(prefix='mock-terms-') as d:
    root=Path(d).resolve()
    rec=dict(scope=scope,ticket=json.loads(json.dumps(asdict(t))),root=str(root))
    auth=NS(verify=lambda r:r is rec,unused=lambda *args:True)
    snap=NS(available=150,cgroup_headroom=100,reservations=jobs,workers={88:('lane',5)},cpus=(5,6),
            priority_clear=True,io_clear=True,no_swap=True,disk_clear=True,sampled_ns=time.time_ns())
    a=Admission(auth,NS(current=lambda _:snap,verified=lambda *_:True),rec)
    assert a.precheck(t,root,bridge.Provider(NS(verify_package=lambda x:x==scope)),tuple(scope['pins']))
    x=a.snapshot({1:88})
    live={1:dict(p=NS(pid=88),cpu=5)}
    assert p.room(t,x,live,2,time.time_ns())[0]==2
    assert p.room(t,x,live,None,time.time_ns())[0]==22
    assert p.forecast(t,dict(group_ns=100,total_ns=120),1,0)['remaining_wall']==106*120+19*20+10
    print('PC admission: exclusive/separate, released, cgroup, resident uniqueness, occupied j1, remaining 106')
