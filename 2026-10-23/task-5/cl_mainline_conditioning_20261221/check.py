"""Check a previous aggregate witness, outcome conditioning and geometric alternatives.
From T5: python -IB -X utf8 cl_mainline_conditioning_20261221/check.py
Only previously released aggregates, no resampling. Units mm on original denominator.
"""
import runpy,sys,io,contextlib,hashlib,math,statistics
from pathlib import Path
here=Path(__file__).resolve().parent
a=here.parent/'cl_mainline_overlap_20261221'/'audit.py'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'
log=io.StringIO()
with contextlib.redirect_stdout(log):
    g=runpy.run_path(str(a))
assert log.getvalue().splitlines()==(a.parent/'CHECKS.txt').read_text('utf8').splitlines()
out,same,keys,iv,vals,delta,order,get=[g[j] for j in ('emit','same','keys','intervals','values','delta','order','get')]
print('Python',sys.version.split()[0],'standard library, deterministic')
out('A. Prior constructed example and actual geometric constraints')
for k,row in zip(keys,vals):
    geo=g['geometry']['systems'][k];gg=geo['groups']
    z1,z2=gg['V_prime'],gg['V_double']
    r=get(k,'S');c1,c2=geo['cuts']
    def dec(z):
        mass=z['acted_U']/z['acted_per_mm']
        top=z['group_U']/z['group_per_mm']
        same(top/z['sigma'],mass)
        return mass,top,r*z['pi']
    m1,h1,r1=dec(z1);m2,h2,r2=dec(z2)
    out(k,'cut1 cut2 H1mass H2mass total1 total2 amountH1 amountH2',c1,c2,r1,r2,m1,m2,h1,h2)
    if k==keys[0]:
        for y0 in (0.,.25):
            for shift in (0.,6.):
                _,X,Y,D=g['build'](k,row,shift,y0)
                # g.build emits rounded synthetic atom weights/values. Off-A |D| maxima <11, so no off-A atom reaches cut2.
                a1=sum(w*abs(x) for w,x in X if abs(x)>c1+1e-6)
                a2=sum(w for w,d in D if abs(d)>c2+1e-6)
                d2=sum(w*abs(d) for w,d in D if abs(d)>c2+1e-6)
                assert a1>h1+1 and a2>r2+.07 and d2>h2+10
                out(k,'y0, B, forced H1 amount, forced H2 mass and amount',y0,shift,a1,a2,d2)
    if k==keys[1]:
        assert c1>c2
        # Plus functions and capped functions are monotone and 1-Lipschitz. Both differences vanish on S only.
        tc=c2
        hi=h1-tc*r1-(h2-tc*r2)
        low=hi-(m1-m2)
        assert low>2.84 and hi>6.87
        out(k,'excess1 LB, excess2 exact, d1-d2 total, (d1-d2)+ LB, (d2-d1)+ LB, min approximation error for fixed scalar, common normalized',
            h1-tc*r1,h2-tc*r2,m1-m2,hi,low,min(hi,low)/2,min(hi,low)/2/iv[k][1])
out('B. Conditional contributions, full denominator. cp, cm, X on Y<0 max, X on Y>0 min, Y on X<0 max, Y on X>0 min; proportional-gain ratios')
for k,row in zip(keys,vals):
    x,y,d,T,da,O,to,u,v,aa,bb,hx,hy,p,q,ca,cb=row
    gp=x+hx-p;gm=hy-q
    same(gp,y+hy-ca);same(gm,hx-cb)
    A=y+hy-u;B=hy-v
    out(k,gp,gm,p-gm,gp-cb,ca-u-gm,gp-q+v,gp/A,gm/B)
    if k!=keys[1]:continue
    tmax=iv[k][1]
    out(k,'Y+I, Y-I, net Y on I, relative compression positive, negative, absolute',A,B,A-B,1-(x+hx)/A,1-hx/B,1-(x+2*hx)/(A+B))
    out(k,'t sufficient, root for C vs S, iid null t0 expectation interval incl conservative endpoints, reference C/LB', (bb-d)/tmax,(gm-p)/tmax,B,A,B/bb)
    for t in [0.,delta,3.63,5.,6.,9.]:
        u1=bb-t*tmax;u2=p+q-v
        v1=B-t*tmax;v2=B
        w1=p-gm+t*tmax;w2=gp-cb-t*tmax
        same(u2-v1,w1)
        out(k,'t, L interval, fallback interval, S-C upper on losses and lower on gains',t,u1,u2,v1,v2,w1,w2)
    # Loss on X side, reciprocal sign statements. Derivation checked directly, including ties and threshold boundary.
    for x0 in (-15,-3.2,0.,1.,8.):
        for y0 in (-10.,-delta,-.2,0.,1.,6.):
            for t0 in (0.,delta,3.2,5.,10.):
                xp,xm,yp,ym=[max(0.,u0) for u0 in (x0,-x0,y0,-y0)]
                p0=max(xp-yp,0);q0=max(ym-xm,0)
                assert (y0 < -t0)*x0<=p0-min(xm,ym)+t0+1e-12
                assert (y0 > t0)*x0>=min(xp,yp)-max(xm-ym,0)-t0-1e-12
                assert (y0 < -t0)*(x0-y0)<=p0+q0+1e-12
    out('Pointwise inequalities verified on finite boundary grid.')
out('C. Within-cell quantities: Q & L D, Q Y and Q X, cell signs. No weighting across strata.')
blocked=[]
for lab in ['P_diff','actual_J']:
    count=0; inc=0;dec=0;ends=0
    for k in keys:
        bloc=order[lab][k];m=list(bloc['margins'].values())
        assert list(order['P_diff'][k]['margins'].values())[5:]==list(order['actual_J'][k]['margins'].values())[5:]
        d=[z['S - N6']['value'] for z in m];y=[z['N6 - C-med']['value'] for z in m]
        out(k,lab,'D: Q1-5, L1-3',*d)
        out(k,lab,'Y and X: Q1-5',*y[:5],*[a+b for a,b in zip(d[:5],y[:5])])
        c=bloc['cells'];assert len(c)==15
        rows=[[c['Q'+str(i)+'|L'+v] for v in ('=1-26','=27-52','>=53')] for i in range(1,6)]
        z=[[a['S - N6']['value'] for a in aa] for aa in rows]
        pos=sum(v>0 for a in z for v in a);count+=pos
        out(k,lab,'positive cells, min, max, QxL values by row',pos,min(map(min,z)),max(map(max,z)),*[round(v,5) for a in z for v in a])
        inc+=sum(a<b<c for a,b,c in z);dec+=sum(a>b>c for a,b,c in z);ends+=sum(c>a for a,b,c in z)
        for cellid,d0 in bloc['cells'].items():
            n,s,f,lo,hi= g['row'](d0)[:5]
            if max(1,lo)>min(s-1,hi):blocked.append((k,lab,cellid,d0['counts']['windows'],s,f,lo,hi))
    out(lab,'positive cells, strictly increasing L rows, strictly decreasing, high > low',count,inc,dec,ends)
for name,b in g['speed']['bands'].items():
    for k in keys:
        n,s,f,lo,hi=g['row'](b[k])[:5]
        assert max(1,lo)<=min(s-1,hi)
assert blocked==[('20261007','actual_J','Q1|L=1-26',233,0,203,0,0)]
out('99 separately considered cells, raw count exceptions',blocked)
out('D. Current contractual off-and-sign example: AutoBot WOMD averaged amounts, compare S vs C caps on N6-loss & N6-gain windows.')
x=g['ab']['W1']['point']
hs,hn,p,q,ca,cb=map(float,g['row44'][6:12])
u,v=map(float,g['row45'][5:7])
gp=x+hs-p;gm=hn-q
out('AutoBot WOMD only: gp,gm,p-gm,gp-cb,ca-u-gm,gp-q+v',gp,gm,p-gm,gp-cb,ca-u-gm,gp-q+v)
print('done')
