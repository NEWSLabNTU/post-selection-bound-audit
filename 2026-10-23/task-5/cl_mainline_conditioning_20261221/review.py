"""Independent checks of the second review. From T5:
python -IB -X utf8 cl_mainline_conditioning_20261221/review.py
Synthetic cells only, no inference of membership. No model execution.
"""
import runpy,sys,io,contextlib,hashlib,math,itertools
from pathlib import Path
here=Path(__file__).resolve().parent
a=here.parent/'cl_mainline_overlap_20261221'/'audit.py'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'
log=io.StringIO()
with contextlib.redirect_stdout(log):g=runpy.run_path(str(a))
assert log.getvalue().splitlines()==(a.parent/'CHECKS.txt').read_text('utf8').splitlines()
out,same,keys,iv,vals,delta,order,get=[g[j] for j in ('emit','same','keys','intervals','values','delta','order','get')]
print('Python',sys.version.split()[0],'standard library, deterministic')
for k,b in g['geometry']['bands']['C_x'].items():
    out(k,'C_x and day, cluster',b['point'],b['day']['low'],b['day']['high'],b['cluster']['low'],b['cluster']['high'])
for j,k in enumerate(keys):
    J=order['actual_J'][k]; P=order['P_diff'][k]
    def check(d0,sign):
        d=J['cells'][d0];n,s,f,lo,hi=g['row'](d)[:5]
        r,b=[d[x+'_rate']['day_equal']['value'] for x in ('S','N6')]
        raw=s+f-n if sign==1 else f-s
        net=d['counts']['days']*(r+b-1 if sign==1 else b-r)
        out(k,d0,'n a f raw diff and weighted diff',n,s,f,raw,net)
        return raw,net
    lower,upper=g['sum_counts'](J['cells'].values())[3:5]
    if j==0:
        r,v=check('Q2|L=27-52',1)
        assert r==3 and r-.5<v<r
        lower+=1
    if j==1:
        r,v=check('Q2|L>=53',1)
        assert r==0 and -2<v<-1
        lower+=2
        r,v=check('Q5|L=27-52',-1)
        assert r==9 and .5<r-v<2./3.
        upper-=1
    upper=min(upper,g['sum_counts']([z[k] for z in g['speed']['bands'].values()])[4])
    nA,nF=g['sum_counts'](J['cells'].values())[1:3]
    a,b=get(k,'S')*4860-nA,get(k,'N6')*4860-nF
    mlo,mhi=(lower+max(0.,a+b-43))/4860,(upper+min(a,b))/4860
    out(k,'I necessary counts and masses, I/nF minimum, only S min n and day proportion',lower,upper,mlo,mhi,lower/nF,nA-upper,1-mhi/get(k,'S'))
    if j==1:M=mhi
    def amt(t):
        y=t['N6 - C-med']['value'];d=t['S - N6']['value']
        return (y+d,y,d)
    for label,aa in [('actual_J',J),('P_diff',P)]:
        ct=[g['row'](v) for v in aa['cells'].values()]
        forced=sum(z[3]>0 and z[5]>0 for z in ct)
        totals=[amt(e) for e in aa['cells'].values()]
        if label=='actual_J':
            assert all(x<0 and y<0 for x,y,d in totals[3:9])
            assert all(x>0 and y>0 for x,y,d in totals[9:])
        out(k,label,'forced both types, X+Y both neg Q2,Q3 cells, both pos Q4,Q5',forced,
            sum(x<0 and y<0 for x,y,d in totals[3:9]),sum(x>0 and y>0 for x,y,d in totals[9:]))
        for n in (3,5):
            a1=totals[3*(n-1):3*n]
            out(k,label,'Q',n,'X1-X3 then Y1-Y3 then D3-D1',*[r[0] for r in a1],*[r[1] for r in a1],a1[2][2]-a1[0][2])
    out(k,'H_native by L',*[b['H_native']['value'] for b in list(J['margins'].values())[5:]])
for label in ('P_diff','actual_J'):
    dd=[[e['S - N6']['value'] for e in order[label][k]['cells'].values()] for k in keys]
    out(label,'positive mean, all positive',sum(sum(z)>0 for z in zip(*dd)),sum(min(z)>0 for z in zip(*dd)))
def measures(i):
    k=keys[i];geo=g['geometry']['systems'][k];z=geo['groups']
    x,y,d,T,da,O,to,u,v,aa,bb,hx,hy,p,q,ca,cb=vals[i]
    gp=x+hx-p;gm=hx-cb;c=ca-u;q0=q-v
    c1,c2=geo['cuts']
    z1,z2=z['V_prime'],z['V_double']
    m1,m2=[b['acted_U']/b['acted_per_mm'] for b in (z1,z2)]
    h1,h2=[b['group_U']/b['group_per_mm'] for b in (z1,z2)]
    r1,r2=[b['pi']*get(k,'S') for b in (z1,z2)]
    x1=z1['group_U'];d1=z['V']['group_U'];d2=z2['group_U']
    out(k,'Y in G1 and A excluding G1',x1-d1,y+O-x1+d1)
    return locals()
v6=measures(0);v7=measures(1)
def capacity(M):
    c2,h2,r2,c,q0,p,cb,gm,gp,d,aa,bb,da=[v7[j] for j in 'c2 h2 r2 c q0 p cb gm gp d aa bb da'.split()]
    eta=h2-c2*r2
    rb=M-(c+q0+cb-eta)/c2;ra=M-(c+q0+p-eta)/c2
    out('07 M eta rb ra; crossings vs W2, 0 for XL; B upper and D_I lower under variable shrinkage',M,eta,rb,ra,(bb-d)/(rb+(bb-d)/c2),(gm-p)/ra,p-cb,da-p+cb)
    for t in (0.,delta,3.63033,5.4,5.42,6.,10.):
        loss=bb-t*rb/(1-t/c2);gain=aa+t*ra/(1-t/c2)
        upper=p-gm+t*ra;lower=gp-cb-t*rb
        if t==5.4:assert loss>d
        out('07 t L>= G<= XL<= XG>=',t,loss,gain,upper,lower)
    # Sign masses in I conditioned on N6 outcome, then iid expectation.
    Nminus=v7['hy']-v7['v'];net=v7['y']+v7['O']
    for t in (0.,delta):
        neg=((q0-eta)/M-t)/(c2-t);pos=((c-eta)/M-t)/(c2-t)
        out('07 t, P(Y<-t | I) LB, P(Y>t | I) LB',t,neg,pos)
        if t==0.:
            bot=Nminus+neg*net;top=Nminus+(1-pos)*net
            out('07 null L bounds; null minus S loss group LB, S minus null gain group LB, null-to-S ratio outer bounds',
                bot,top,bot-(q0+p),gp-cb-(1-neg)*net,bot/(q0+p),top/bb)
    # Pointwise checks for both signs. z = shallow q, h = shallow shared loss, e = additional X loss.
    for t in (0.,delta,5.4,c2/2):
        for x,y in itertools.product([-700.,-t-1.,-t,-t/2,-.01,0.,.1,t/2,t,t+1.,400.],repeat=2):
            xp,xm,yp,ym=[max(0.,j) for j in (x,-x,y,-y)]
            s=-t<=y<0;l=y<-t
            p0=max(xp-yp,0.);c0=max(yp-xp,0.);q=max(ym-xm,0.);e=max(xm-ym,0.)
            h=min(xm,ym);z=q*s;eps=p0*l+e*(not l);r=p0*(not l)+e*l
            same(q-e-(x-y)*l,z-eps)
            same(x*l-(p0-h),h*s-r)
            assert (not s)*abs(x-y)+1e-9>=c0+q+e-z-eps
            assert (not s)*abs(x-y)+1e-9>=c0+q+p0-z-r
            assert z+h*s<=t*s+1e-8
    print('Capacity identity and inequality boundary grid OK')
capacity(M)
def diff(a,*bs):
    z=tuple(i-sum(j) for i,*j in zip(a,*bs))
    assert min(z)>=0
    return z
def wt(v):return sum(x/(243*t) for x,t in zip(v,[18,19,20]))
def witness(info,ver):
    i,k,x,y,d,da,O,to,u,v,hx,hy,p,q,ca,cb,gp,gm,c,q0,c1,c2,m1,m2,h1,h2,r1,r2,x1,d1,d2=[info[j] for j in
            'i k x y d da O to u v hx hy p q ca cb gp gm c q0 c1 c2 m1 m2 h1 h2 r1 r2 x1 d1 d2'.split()]
    full=(21*18,19,221*20)
    A,F,I,H,K,W=[[(312,19,2773),(83,0,1266),(72,0,1038),(34,0,587),(48,0,573),(30,0,505)],
                 [(176,19,1861),(224,19,2728),(126,19,1261),(45,0,366),(59,0,352),(40,0,350)]][i]
    U=diff(A,I);Z=diff(F,I);B=diff(full,A,Z)
    R1=diff(H,W);R2=diff(K,W);R0=diff(I,W,R1,R2)
    assert sum(B)>=736 and sum(full)==4817
    assert [sum(A),sum(F)]==list(g['sum_counts'](order['actual_J'][k]['cells'].values())[1:3])
    for a1,goal in zip([A,F,H,K],[get(k,'S'),get(k,'N6'),r1,r2]):same(wt(a1),goal)
    # Make an explicit anonymous packing for counts of days in upper tails and S arm.
    aa=info['geo']['A']['days']
    hs,ks=info['z1']['counts']['days'],info['z2']['counts']['days']
    slots=[18]*21+[19]+[20]*221
    wh=[0]*243;rh=[0]*243;rk=[0]*243;act=[0]*243
    for j,(start,end) in enumerate([(0,21),(21,22),(22,243)]):
        avail=end-start-(243-aa if j==2 else 0)
        hh,oh,ok=[[(15,17,21),(0,0,0),(180,186,196)],[(15,18,21),(0,0,0),(166,167,168)]][i][j]
        def assign(b,count,days):
            assert len(days)<=count
            for z in range(count):b[days[z%len(days)]]+=1
        assign(wh,W[j],list(range(start,start+hh)))
        for vv,cnt,dd in [(rh,R1[j],oh),(rk,R2[j],ok)]:
            assign(vv,cnt,list(range(start+hh,start+dd))+list(range(start,start+min(hh,max(0,cnt-(dd-hh))))))
        ids=list(range(start,start+avail))
        for z in ids:act[z]=wh[z]+rh[z]+rk[z]
        left=R0[j]+U[j]
        for z in ids:
            if not act[z]:act[z]+=1;left-=1
        assert left>=0
        while left:
            z=min(ids,key=lambda z:act[z])
            act[z]+=1;left-=1
        assert sum(act[start:end])==A[j]
        assert sum(slots[z]-act[z] for z in range(start,end))>=Z[j]
    assert sum(z>0 for z in act)==aa and max(x-y for x,y in zip(act,slots))<=0
    assert sum(a+b>0 for a,b in zip(wh,rh))==hs and sum(a+b>0 for a,b in zip(wh,rk))==ks
    rows={}
    def add(name,num,X,D,dst1,dst2):
        rows[name]=(num,wt(num),X,D,dst1,dst2)
    if not i:
        # B2. Original proposed allocations at the level of amounts.
        swap=(0,0,170);rem=diff(U,swap);win=(0,0,1200)
        a0=3. if ver else -3.
        a1=wt(swap)*90.;a2=(12.9-a1)/wt(rem)
        add('U0',swap,a0,a0,a1,a1)
        for nm,amt,sz in [('U+',5.5,win),('U-',-2.5,diff(rem,win))]:
            add(nm,sz,amt,amt,wt(sz)*a2,wt(sz)*a2)
        add('I0',swap,-a0,-a0,a1,a1)
        b1=(c1-.6*90.)/.4;b2=(c2-.6*140.)/.4
        beta=x1+3-x;xi=3+d2-da-beta;zet=d2-d1
        add('R1',R1,1.5,0.,wt(R1)*b1,wt(R1)*140.)
        add('R2',R2,0.,zet,.1,wt(R2)*b2)
        for nm,num,X,D in [('W1',(15,0,175),gp-1.5,xi-c),('W2',(15,0,175),-gm,q0-zet),
                         ('W3',(0,0,100),p-8.5,p-8.5),('W4',(0,0,55),5.5+beta-cb,5.5+beta-cb)]:
            add(nm,num,X,D,(h1-wt(R1)*b1)*wt(num)/wt(W),(h2-wt(R2)*b2)*wt(num)/wt(W))
        add('R0',diff(R0,swap),-beta,-beta-xi,m1-sum(t[4] for t in rows.values()),m2-sum(t[5] for t in rows.values()))
    else:
        # B3. ver 1 has more negative X on I, ver 2 more negative Y on I.
        up=(25,0,360);um=diff(U,up)
        move=1.53 if ver==1 else 0.; refl=.4 if ver==2 else 0.
        for nm,num,X in [('U+',up,p),('U-',um,move-cb)]:
            add(nm,num,X,X,12.4*wt(num)/wt(U),12.4*wt(num)/wt(U))
        add('R1',R1,0.,0.,200*wt(R1),c2*wt(R1))
        add('R2',R2,-(d2-d1)*c1/200,d2-d1,c1*wt(R2),200*wt(R2))
        pa,pb,pc,pd=x1+5.6,5.6,5.3,d1+5.3
        t1=h1-200*wt(R1);t2=h2-200*wt(R2)
        lam1=(t1*pd-t2*pb)/(pa*pd-pc*pb);lam2=(t2*pa-t1*pc)/(pa*pd-pc*pb)
        assert lam1>1 and lam2>1
        add('W+', (20,0,215),pa,-pc,pa*lam1,pc*lam1)
        add('W-', (20,0,135),-pb,pd,pb*lam2,pd*lam2)
        ss=(0,0,320)
        add('r+',ss,gp-pa,5.3-c,gp-pa,c-5.3)
        rr=gm-5.6-(d2-d1)*c1/200
        add('r-',ss,-rr,q0-d2-5.3-refl,rr,q0-d2-5.3)
        add('r0',diff(R0,ss,ss),-move,refl-move,m1-sum(t[4] for t in rows.values()),m2-sum(t[5] for t in rows.values()))
    assert tuple(map(sum,zip(*[a[0] for a in rows.values()])))==A
    pairs=[];Bsum=0.;badX=badY=badXt=badYt=0;bothN=0
    for nm,(sz,w,X,D,m,n) in rows.items():
        Y=X-D
        assert m+1e-9>=abs(X) and n+1e-9>=abs(D) and min(m,n)>0,(k,nm,m,n,X,D)
        if nm.startswith('U'):
            same(Y,0.);same(m,n);Bsum+=X
        else:
            bothN+=sum(sz)
            badX+=sum(sz)*(X<0);badY+=sum(sz)*(Y<0)
            badXt+=sum(sz)*(X/w<-delta);badYt+=sum(sz)*(Y/w<-delta)
            if i and not ver: same(X,Y*m/(m+n))
        pairs.append((X,Y))
    assert bothN==sum(I)
    for ind,cut,tgt,sz0,total,dd in [(4,c1,h1,H,m1,d1),(5,c2,h2,K,m2,d2)]:
        pos=.8*(sum(A)-1);frac=pos%1.
        multi=sorted((z[ind]/z[1],sum(z[0])) for z in rows.values())
        def at(ix):
            for val,num in multi:
                if ix<num:return val
                ix-=num
        same((1-frac)*at(int(pos))+frac*at(int(pos)+1),cut)
        high=[z for z in rows.values() if z[ind]/z[1]>cut+1.e-7]
        assert tuple(map(sum,zip(*[z[0] for z in high])))==sz0
        same(sum(z[ind] for z in rows.values()),total);same(sum(z[ind] for z in high),tgt)
        same(sum(z[3] for z in high),dd)
        if ind==4:same(sum(z[2] for z in high),x1)
    same(sum(a-b for a,b in pairs),da)
    pairs.extend([(0.,u),(0.,-v)])
    def plus(x):return max(0.,x)
    def vals1(a,b):
        ax=plus(a)-plus(b);ay=plus(-b)-plus(-a)
        return a,b,a-b,plus(-a),plus(-b),plus(ax),plus(ay),plus(-ax),plus(-ay)
    for z,y1 in zip(map(sum,zip(*(vals1(a,b) for a,b in pairs))),[x,y,d,hx,hy,p,q,ca,cb]):same(z,y1)
    out(k,'version, I, A_days, high1 & high2 days, B, DI, losses I: X Y, above delta X Y',ver,bothN,aa,hs,ks,Bsum,da-Bsum,badX,badY,badXt,badYt)
    if i and not ver:
        out('07 variable shrink fractions by group',*[nm+'=%.5f'%(row[4]/(row[4]+row[5])) for nm,row in rows.items() if not nm.startswith('U')])
for args in [(v6,0),(v6,1),(v7,0),(v7,1),(v7,2)]:witness(*args)
print('B2/B3: scalar signs, totals, tail cuts, counts, support sizes, day rates and movement checks only. No claim for joint strata or fitted outputs.')
