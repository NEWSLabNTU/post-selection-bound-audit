"""Deterministic arithmetic against the delivered scheduler. No ticket, host calls or attempts."""
from pathlib import Path
from types import SimpleNamespace as NS
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent/'code'))
import parent,admission
from first_bucket import headroom, Claim
N=10**9
GiB=2**30
H=3600*N
t=NS(parallel=3,factor_permille=1250,reserve_ns=6*H,cpu_budget_ns=576*H,
     max_p0_ns=4*H,end_ns=24*24*H)
print('planning only, 300 s illustrative bind, no full-size throughput claim')
for secs in (7869.993,10800,14400):
    g=round(secs*N)
    z={'group_ns':g,'total_ns':g+300*N}
    for w in range(1,t.parallel+1):
        f=parent.forecast(t,z,w,z['total_ns'])
        assert f['projected_cpu']==g+20*300*N+106*((g*1250+999)//1000)+6*H
        print('group_s',secs,'width',w,'remaining_hours',round(f['remaining_wall']/H,3),
              'projected_core_hours',round(f['projected_cpu']/H,3))
R=admission.Reservation
bank=9686609744
k6=16145692*1024+bank*3
a02=8101328*1024
assert k6==45593017840
def calc(rows):
    free,_=headroom(73169944576,admission.growth(rows))
    return free
rows=[R('WF','released','retired',0),R('K6','running','dense',94*GiB,
      (('k6',16145692*1024),)+tuple(('bank'+str(i),bank) for i in range(3))),
      R('T1','outstanding','dense',70*GiB),R('a02','running','timing',20*GiB,(('a02',a02),))]
free=calc(rows)
assert free==4652154352
print('10332 what-if, reflected growth and exclusive Dense envelope, bytes',free)
rows.append(R('margin','outstanding','margin',2*GiB))
before=calc(rows)
assert before==free-2*GiB
print('after proposed margin',before,'after one 20GiB lane',before-20*GiB)
assert before<20*GiB
# A live j1 replaces, rather than supplements, its initial reservation.
s=parent.Snapshot(100*GiB,admission.growth(rows),{123:('one',8*GiB)},(1,2,3),
                  True,True,True,True,123)
test=NS(worker_bytes=20*GiB,cpu_set=(1,2,3))
j1={1:dict(p=NS(pid=123),cpu=1)}
free0=parent.room(test,s,{},1,123)[0]
free1=parent.room(test,s,j1,None,123)[0]
assert free1==free0+8*GiB and parent.room(test,s,j1,2,123)[0]==free1-20*GiB
print('accounting PASS')
