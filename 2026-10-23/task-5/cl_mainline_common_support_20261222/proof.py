"""Closed-form checks from released aggregates, and explicitly artificial 1D trajectories.
From T5: python -IB -X utf8 cl_mainline_common_support_20261222/proof.py
"""
import sys,runpy,hashlib,io,contextlib
from pathlib import Path
from fractions import Fraction as Q
here=Path(__file__).resolve().parent
old=here.parent/'cl_mainline_gate_action_20261222'
def pin(p,h):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    return p
with contextlib.redirect_stdout(io.StringIO()) as buf:
    data=runpy.run_path(str(pin(old/'review.py','6cd893eb497eee2f2e07d624ac046c88f478a83bb92a1b60cd59abde0095434e')))
assert buf.getvalue().splitlines()==pin(old/'JOINT.txt','f3eb39448d83a34da5f18faad995afae486ec20cb4d22f95cac583d30b8145e8').read_text(encoding='utf8').splitlines()
def out(*args):
    print(*(format(x,'.10f') if type(x)==float else str(x) for x in args))
rows=data['rows'][:6]
assert [r['source'] for r in rows]==['AB-N']*3+['AB-W']*3
out('Python',sys.version.split()[0],'no random numbers. mm, original denominators, released aggregates.')
out('cell fit p cb K=p-cb J0 DA W2 DA-W2/2 DA/2 J0/W2(if D>0) abs(DA-K-J0)')
for r in rows:
    D,da,p,q,ca,cb,u,v=(r[k] for k in 'D da p q ca cb u v'.split())
    K=p-cb
    J0=(q-v)-(ca-u)
    err=abs(da-K-J0)
    assert err<2e-6
    out(r['source'],r['k'][-2:],p,cb,K,J0,da,D,da-D/2,da/2,J0/D if D>0 else 'skip',err)
for name in ['AB-N','AB-W']:
    pool=[r for r in rows if r['source']==name]
    D,da,p,cb=[sum(r[k] for r in pool)/3 for k in ('D','da','p','cb')]
    out(name,'mean D DA K J0 DA/2 DA-D/2',D,da,p-cb,da-p+cb,da/2,da-D/2)
r=rows[1]
D,da,p,cb,w,hn,u,v,gross=(r[k] for k in 'D da p cb w hn u v gross'.split())
K=p-cb
out('AB-N 07 if M_U < K then i >',p-K,'and j >',cb-K,'if M_U < cb then i >',p-cb,'j > 0')
out('AB-N 07 N6 common positive, negative, conservative minimum relative reductions',w+hn-u,hn-v,(w+hn-u-r['s']-r['hs'])/(w+hn-u),(hn-v-r['hs'])/(hn-v))
g=5.4796419786
out('Synthetic G from old 07 example, not an estimate. B, DI, DI/W2, i, j, i-j, i+j, common absolute')
for b in [max(-g,g-2*cb),0.,da-D/2,da/2,K,2.5,da,4.5,min(g,2*p-g)]:
    i=p-(g+b)/2
    j=cb-(g-b)/2
    assert min(i,j)>-1e-10 and abs((i-j)-(K-b))<1e-10
    common_abs=gross-u-v-g
    assert abs(common_abs-((r['q']-v)+(r['ca']-u)+i+j))<1e-10
    assert abs(common_abs-27.344542036)<1e-8
    out(b,da-b,(da-b)/D,i,j,i-j,i+j,common_abs)
out('All following examples are artificial. Exact fractions, 5 equal weights, 30 frames, no empirical inputs.')
def path(z):
    l,h=z if isinstance(z,tuple) else (z,z)
    return (Q(l),)*15+(Q(h),)*15
def dist(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))/30
def pos(x):
    return max(x,Q(0))
def toy(a,case):
    base=path(0)
    n=[0,24,24,24,24]
    s=[a,(12-a,12+a),(15,21),15,15]
    targets={'A':[-a,(0,24),(12,24),-24,23],
             'B':[a,(24,0),(18,18),-24,23],
             'C':[-a,(24-2*a,2*a),(18,18),-24,23],
             'D':[a,(24,0),24,24,24]}[case]
    def avg(vals):return sum(vals)/5
    X=[];Y=[];miss=[];errors=[];p=[];cb=[];fs=[];inside=[]
    for k,(step,action,t) in enumerate(zip(n,s,targets)):
        T=path(t)
        e=dist(T,base)
        sn=dist(T,path(action))
        def f(r):return e-dist(T,path(step*r))
        x=e-sn;y=f(1)
        X.append(x);Y.append(y)
        errors.append((e,sn,e-y))
        fs.append(f(Q(5,8)))
        p.append(pos(x-max(0,y)))
        cb.append(pos(min(0,y)-x))
        if k:
            # Piecewise linear in the scalar step; extrema lie at endpoints or framewise kinks.
            cand={Q(0),Q(1)}|{z/step for z in T if 0<=z<=step}
            hi=max(map(f,cand))
            lo=min(map(f,cand))
            assert lo==min(0,y)
            miss.append(pos(lo-x)+pos(x-hi))
            inside.append(hi-max(0,y))
            assert pos(x-max(0,y))+pos(min(0,y)-x)==(abs(x)+abs(x-y)-abs(y))/2
    b=X[0]/5
    i,j=avg(p[1:]),avg(cb[1:])
    totalp,totalc=avg(p),avg(cb)
    k=totalp-totalc
    d=avg(X)-avg(Y)
    assert i-j==k-b and j<=avg(miss)<=i+j
    assert avg(miss)>=j+pos(i-avg(inside))
    assert max(pos(b-k),pos(k-b-avg(inside)))<=avg(miss)
    if case!='D':
        assert Y==[0,0,12,-24,22] and X==([a,-a] if case=='B' else [-a,a])+[15,-15,15]
        assert (avg(X),avg(Y),d,totalp,totalc,k)==(3,2,1,Q(a+3,5),Q(a,5),Q(3,5))
        assert avg(miss)=={'A':Q(a+3,5),'B':Q(a,5),'C':0}[case]
    if case=='B':assert avg(fs)==avg(X) and j>0
    out(a,case,avg(X),avg(Y),d,totalp,totalc,k,Q(a,5),b,d-b,i,j,i-j,avg(miss),avg(fs),avg(inside))
    return errors
out('a case s w W2 p cb K M=G B DI i j i-j R_I mean_of_N_at_5/8 Omega_I')
for a in (1,4):
    A=toy(a,'A');B=toy(a,'B');C=toy(a,'C')
    assert A==C
toy(1,'D')
out('A,C have identical (J(C),J(S),J(N6)) in each window, as well as fixed predictions. All exact tests passed.')

out('AB-N 07. Necessary total interior excess if exact common replication: at DI = D/2 or synthetic DI_max')
out(D/2-da+K, K-max(-g,g-2*cb))
out('Conditional on M below half threshold: strict lower limits for i, j, DI, i-j')
out(p-da+D/2,cb-da+D/2,D/2,K-da+D/2)
out('MTR 08 moving at previous two-point rate, conditional hours for remaining actions, not an ETA')
out((3150786-1257046)*(9*3600+23*60+37)/(1257046-1125040)/3600)
