"""Independent, synthetic numerical checks. No experiment inputs and no real outputs."""
from pathlib import Path
from hashlib import sha256
from math import fsum,hypot,isclose,sqrt
import random
import statistics as st
import re
D=Path(__file__).resolve().parent
R=D/'registration_candidate'/'CL1330_Wayformer_nuPlan_7b_calibration_cosine_v1'
def check(label,x,expect):
    print(label,'observed',x,'expected',expect)
    assert x==expect
def sha(p):return sha256(p.read_bytes()).hexdigest()
f='PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md'
check('files', sorted(p.name for p in R.iterdir()),[f,'SHA256SUMS'])
check('exact',sha(R/f),'e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10')
check('text',sha(D/f),sha(R/f))
check('manifest',sha(R/'SHA256SUMS'),'5b3bd30a808a9a5aa08cf7c944bca13956e536a7b4bbfe070138fd0241361ba6')
check('sum syntax',(R/'SHA256SUMS').read_bytes()==(sha(R/f)+'  '+f+'\n').encode('ascii'),True)
check('v2',sha(D/'PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md'),'d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438')
C=D.parent/'cl240_placebo_truth_and_round2'
check('CL240',sha(C/'REPORT_CL240.md'),'c32a34142216b54eabfc867d2d8763d4ab426e390a3720aa2f39b3acf5c4a4bf')
rows=(C/'REPORT_CL240.md').read_text(encoding='utf-8').splitlines()
def ct(n,i):
    cell=rows[n-1].split('|')[4].strip().split('（')[0].split('–')
    return float(cell[i])
a=[ct(n,1) for n in (258,268,278)]
b=[ct(n,0) for n in (262,272,282)]
check('low upper bounds',a,[.9084,.7623,.5958])
check('high lower bounds',b,[.9905,.9871,.9850])
print('printed endpoint means',st.mean(a),st.mean(b))
check('cuts do not equal exact means', all(x!=y for x,y in zip((st.mean(a),st.mean(b)),(.755,.987))), True)
def plus(a,b):return [(u+x,v+y) for (u,v),(x,y) in zip(a,b)]
def minus(a,b):return [(u-x,v-y) for (u,v),(x,y) in zip(a,b)]
def scale(c,a):return [(c*u,c*v) for u,v in a]
def norm(a):return fsum(hypot(u,v) for u,v in a)/30
def J(p,y):return norm(minus(p,y))
def H(p,y,ds):return J(p,y)-min([J(p,y)]+[J(plus(p,d),y) for d in ds])
rng=random.Random(5247728)
def path(s):return [(rng.uniform(-s,s),rng.uniform(-s,s)) for k in range(30)]
mx=[0.0]*5
for i in range(3000):
    y=path(1200);p=path(1500);c=plus(p,path(90)) if i%97 else y
    menu=[path(700) for _ in range(i%6)]
    h=H(p,y,menu);hc=H(c,y,menu)
    B=J(p,y)-J(c,y);rho=J(c,p)
    gains=[J(c,y)-J(plus(c,d),y) for d in menu]
    on=bool(menu and rng.randrange(2))
    x=rng.choice(gains) if on else 0.
    am=max(gains) if on else 0.
    assert min(hc,(not on)*hc,on*hc-am,am-x)>=-1e-10
    donor=path(1000)
    pseudo=minus(c,scale(J(c,y)/norm(donor),donor))
    err=(abs(hc-(h-B))-rho,abs(B)-rho,abs(J(c,pseudo)-J(c,y)),abs(hc-x-((not on)*hc+(on*hc-am)+(am-x))),max(0,x,h-B-rho)-hc)
    mx=[max(a,b) for a,b in zip(mx,err)]
print('3000 x 30-frame tests. Max positive error for bounds, equal amplitude, decomposition, sharpened lower bound in mm',mx)
check('tolerance 1e-9',max(mx)<=1e-9,True)
check('forced negative menu', (max(0,-2,-5)-max(-2,-5),max(-2,-5)-(-2)),(2,0))
def tr(source,target):
    m=[0,-1,-4]
    win=min(m,key=lambda d:abs(source+d))
    return (target-abs(target+win))/target
check('same response direction cosine +1 transfer', (tr(1,4),tr(4,1)),(.25,-2.))
# two days, day 1 two recordings with 1 and 3 windows. day 2 only one window
# columns: day, recording, group, H, signed G. z has zero H and loses.
data=[(1,0,'a',1,1),(1,1,'a',2,1),(1,1,'b',1,.5),(1,1,'z',0,-.5),(2,2,'b',4,2)]
def mean(r,k):
    return st.mean(st.mean(st.mean(x[k] for x in r if x[:2]==(day,rec)) for rec in {x[1] for x in r if x[0]==day}) for day in {x[0] for x in r})
def ext(g):return [x if x[2]==g else (*x[:3],0,0) for x in data]
bb={g:(mean(ext(g),3),mean(ext(g),4)) for g in 'abz'}
check('H/G recovery',[isclose(sum(item[i] for item in bb.values()),mean(data,i+3)) for i in (0,1)],[True,True])
check('zero H contribution retained',bb['z'][0]==0 and bb['z'][1]<0,True)
check('do not sum conditional means',not isclose(sum(mean([x for x in data if x[2]==g],3) for g in 'abz'),mean(data,3)),True)
print('SYNTHETIC ONLY. Not a test of the actual runner, bootstrap or custody.')
