"""Synthetic illustrations of estimands. Analytical fractions. No fitted model, truth, or study files."""
from fractions import Fraction as F
from statistics import median_low,median_high
from itertools import product
import sys
print('Python',sys.version.split()[0],'stdlib only. Synthetic demonstrations, displacement in 1D repeated over frames.')
def ck(key,x,r):
    print(key,'observed',x,'expected',r)
    assert x==r
def avg(ls):return sum(ls,F(0))/len(ls)
# A held-out outer a is never used. Teachers in four training folds use means of other three.
def teacher(y):return [avg(y[:g]+y[g+1:]) for g in range(4)]
def student(z,f):return avg(z[:f]+z[f+1:])
y=[1,1,1,-1]; z=teacher(y);f=0
print('marks',y,'demonstrations',list(map(str,z)),'student for 0',student(z,f))
ck('fixed demo f +1 effect on t_f',student([z[0]+1]+z[1:],f)-student(z,f),0)
ck('upstream y_f +1 effect on t_f',student(teacher([2]+y[1:]),f)-student(z,f),F(1,3))
ck('student for outer a',avg(z),avg(y))
# Within one stratum. Non-negative a,t,x; g* a + b where b=t+x, t,x are weights, S and student columns both ones.
# At least one g=2 row. For every b<=1 a=(1-b)/2 fits g=2 rows exactly.
# b>1 dominated at 1. Thus optimal interval is medians of outcomes of g=0 rows.
# Min norm among k copies: (1-b)^2/4 + b^2/k, vertex k/(k+4) projected to interval.
# Hierarchy B fits a=.5,b=0. If b=0 outside optimum interval, T chooses nearest endpoint; J inherits T.
ds=[(2,1),(2,1),(0,0),(0,1),(0,1)]
gains=[];hne=[]
for f,(g,y) in enumerate(ds):
    tr=ds[:f]+ds[f+1:]; zero=[v for j,v in tr if j==0]
    lo,hi=F(median_low(zero)),F(median_high(zero))
    def pred(b,j):return (1-b)*j/2+b
    def loss(b):return avg([abs(pred(b,j)-v) for j,v in tr])
    def opt(copies):return max(lo,min(hi,F(copies,4+copies)))
    b1=opt(1); b2=opt(2); t=F(0) if loss(F(0))-loss(lo)<=F(1,1000000) else lo
    j=t if loss(t)-loss(lo)<=F(1,1000000) else lo
    ck('minimum train losses, fold '+str(f),[loss(q) for q in [b1,b2,t,j]],[loss(lo)]*4)
    e=[abs(y-pred(q,g)) for q in [b1,b2,t,j]]
    print('held',f,'g,y',g,y,'optimal b interval',lo,hi,'old b_T,b_J',b1,b2,'new b_T,b_J',t,j,'outer loss old T/J new T/J',*e)
    gains.append(e[0]-e[1]);hne.append(e[2]-e[3])
ck('old apparent query gain',avg(gains),F(4,75))
ck('new apparent query gain',avg(hne),0)
# Why gain and imitation are different. Base zero; targets all 1. Teacher all 1, trained student is scaled by 1/4.
t=F(1,4);x=F(1)
ck('student imitation against zero',1-((t-x)/x)**2,F(7,16))
ck('outer I when coefficient of student is 4',abs(1-4*t)-abs(1-x),0)
# A second, distinct example: prediction nonlinearity without new information.
# In each fold, identical 3 equiprobable prior states -1,0,1. Query x=p^2, y=p^2. Student is just constant mean 2/3, base all zero.
# Single illustrative restricted student output, not the unspecified random features on the real task.
states=list(product(range(5),[-1,0,1])); x=[F(p*p) for _,p in states]
student_col=avg(x)
bestconst=F(median_low(x)); bt=bestconst/student_col
ck('gain I despite deterministic function of prior',avg([abs(z-bt*student_col) for z in x]),F(1,3))
print('X and J errors both zero. Width, actual recovery and timing for the proposed student remain unmeasured.')
