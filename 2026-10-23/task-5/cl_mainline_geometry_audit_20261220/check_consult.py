"""Post-consult. Uses verified approved summary arithmetic and finite toy examples."""
import runpy, sys, os, math, hashlib, json, contextlib, io, itertools
from statistics import mean
from pathlib import Path
p=Path(__file__).resolve().parent
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
with open(os.devnull,'w',encoding='utf-8') as ignore, contextlib.redirect_stdout(ignore):
    v=runpy.run_path(str(p/'verify.py'))
out=v['out']; check=v['check']
for file in ['check_consult.py','verify.py','ANSWER.md','ACK.json','RECEIPT.json','QUESTION.md','request.json']:
    out('sha',file,sha(p/file))
ack,sent,rec=[json.loads((p/f).read_bytes()) for f in ['ACK.json','SENT.json','RECEIPT.json']]
assert rec['id']==ack['id'] and rec['status']=='completed' and not rec['incomplete_details']
assert sha(p/'ANSWER.md')==rec['body_sha'] and sent['request_sha']==sha(p/'request.json')
assert rec['max_output_tokens']==100000 and rec['reasoning']['effort']=='max' and sent['body_sha']==sha(p/'QUESTION.md')
out(rec['model'],rec['status'],rec['usage']['input_tokens'],rec['usage']['output_tokens'],rec['usage']['output_tokens_details']['reasoning_tokens'],rec['completed_at']-rec['created_at'])
out('1. Eligibility rescaling check: fraction for native, pseudo estimate for swap based on native, actual, fraction for swap')
a=v['pr']['average']; frac=a['H_nat_replaceable_only_zero_extended']['value']/a['H_nat_on_replaceable_windows']['value']
h=a['H_swap']['value'];hc=a['H_swap_on_replaceable_windows']['value']
out(frac,h/frac,hc,h/hc)
out('2. N-filter and W2 positive, avoided loss; high-only N, gain by N-high over N, S vs N-high. Absolute gain W2: actual and proposed range; matched sign movement gain. Displacement overlap bound, cosine bound, cosine fraction.')
align=[];absW=[];filters=[];sums=[]
for key,z in zip(v['seeds']+['pool'],v['rows']+[v['pool']]):
    x,y,hs,hn,d,c,da,to,dh,hx,hw,w=z
    Lx=x+2*hs; Ly=y+2*hn; B=Ly-to;total=Ly;g=x-y
    ln=max(abs(da),abs(Lx-B))+to
    assert ln<=w<=c+to
    overlap=(Lx+Ly-w)/2
    gap=(d+B-c)/2
    # P=sum of min(lengths)*positive part of cosine. Increasing worse-case bound in B whenever d>=P,B>=P.
    cos=(d+B-math.sqrt(2*c*c-(d-B)**2))/2
    assert cos>0 and cos<=min(d,B)
    check(math.hypot(d-cos,B-cos),c)
    out(key,g-hn+hs,hn-hs,hx-hw,hx-hw-y,x-hx+hw,w,ln,c+to,overlap,gap,cos,cos/d)
    if key!='pool': align.append(cos);absW.append((w,ln,c+to));filters.append(hx-hw-y)
    else:
        out('pooled EabsW2 (z+,z-), net/gross', (w+g)/2,(w-g)/2,g/w)
        out('from seedwise',*map(mean,zip(*absW)),mean(align),mean(align)/d)
        out('conditional positive and avoidance pieces with S mask', x+hs-(B+x-da)/2,(B-x+da)/2-hs)
        out('N outside big',y-hx+hw,'eta S and relative N difference per S mm, big/rest',hx/dh,(x-hx)/(d-dh),hw/dh,(da-hw)/(d-dh))
assert min(filters)>0
for key,z in zip(v['seeds']+['pool'],v['ww']+[v['wp']]):
    x,y,d,dh,hx,hw,da=z
    out('W N high and difference from N / S vs N-high',key,hx-hw,hx-hw-y,x-hx+hw)
out('3. Check congruence examples, external technical appendix (only its chosen moments).')
for f in (1.,1.25):
    for s,r in zip(v['seeds'],v['rows']):
        x,y,hs,hn,d,c,da,to,dh,hx,hw,w=r
        Lx=x+2*hs; Ly=y+2*hn;k=Lx/d;B=Ly-to
        mini=maxi=0.; gross0=0.
        for m,sx,nx in [(dh,hx,hx-hw),(d-dh,x-hx,x-da-hx+hw)]:
            for sign in [1.,-1.]:
                u=.5*(m+sign*sx/k); z=.5*(m/d*B+sign*nx)
                assert min(u,z)>0
                mini+=max(abs(u-f*z),abs(k*u-z))
                maxi+=u+f*z
                gross0+=abs(k*u-z)
        assert mini<c<maxi
        out(f,s,mini,c,maxi,'implied E|W2_i| and actual',gross0+to,w)
out('Cauchy upper for CL290',v['base']**2/((v['base']-v['rem'])**2/67+v['rem']**2/2139))
out('4. Exact unequal H+, H- construction with symmetric framewise marginals. repeated 10 blocks: h,b, lengths, best blind, H+,H-, semi-informed (Bayes), fully-informed (Bayes)')
for ca,cb in [(h,v['sw']['three_seed']['Hp_sign']['value']),tuple(map(mean,zip(*(v['womd_h'](s) for s in v['seeds'])))),(191.0835074906,146.1960927721)]:
    m=1.5*(ca-cb); z=.75*(ca+cb)
    assert m<=z
    states=[tuple(x*y for x,y in zip(row,(m,z,z)))*10 for row in itertools.product([-1,1],repeat=3) if math.prod(row)==1]
    # A fixed menu independent of info and state.
    menu=[tuple(-x for x in e) for e in states]+[(0.,)*30]
    gain=lambda e,a,sig:mean(abs(x)-abs(sig*x+y) for x,y in zip(e,a))
    Hf,Ho=[mean(max(gain(e,a,t) for a in menu) for e in states) for t in (1,-1)]
    blind=max(mean(gain(e,a,1) for e in states) for a in menu)
    for marg in zip(*states):assert sorted(marg)==sorted(-q for q in marg)
    check(Hf,ca);check(Ho,cb);check(blind,0)
    partial=[]
    for p0 in (.5,1.):
        partial.append(mean(max(p0*gain(sig,a,1)+(1-p0)*mean(gain(e,a,1) for e in states) for a in menu) for sig in states))
        check(partial[-1],ca*p0)
    out(ca,cb,m,z,blind,Hf,Ho,*partial)
out('5. Direction, step and cosine identities. Per-frame geometry verified on finite 2D grid.')
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
add=lambda x,y:tuple(a+b for a,b in zip(x,y))
mul=lambda x,f:tuple(f*a for a in x)
norm=lambda x:math.hypot(*x)
G=lambda e,a:norm(e)-norm(add(e,a))
grid=list(itertools.product([-2.,-1.,0.,1.,2.],repeat=2))
n=0
for e,h,s in itertools.product(grid,repeat=3):
    q=norm(h); r=norm(e); d=norm(s)
    p=mul(h,1./q) if q>0. else (0.,0.)
    ell=mul(p,dot(p,s)) if q>0 else s
    side=add(s,mul(ell,-1.))
    R=add(ell,mul(side,-1.))
    F=mul(p,-d) if q>0 else s
    a=G(e,s); b=G(e,R); c=G(e,ell); z=G(e,F)
    check(norm(R),d);check(norm(F),d)
    for lam in (0.,.1,1.,1.5,10.):
        u=mul(h,lam);check(G(u,s),G(u,R)); assert G(u,F)>=G(u,s)-1.e-10
    T=(a-b)/2; cost=c-(a+b)/2
    assert cost>=-1.e-10;check(T-cost,a-c)
    check((a-b)*(norm(add(e,R))+norm(add(e,s))),-4*dot(e,side))
    check((a-z)*(norm(add(e,F))+norm(add(e,s))),2*dot(e,add(F,mul(s,-1.))))
    if r:check(2*r*(-dot(e,s)/r-a),d*d-a*a)
    check(d-a,2*max(0.,d-r)+norm(add(e,s))-abs(r-d))
    ps=max(0.,dot(s,h)/max(d,q)) if max(d,q)>0. else 0.
    assert math.hypot(d-ps,q-ps)<=norm(add(s,mul(h,-1.)))+1.e-10
    n+=1
out('grid count',n)
out('6. Explicit examples. h=(1,0), s=(0,-1). Real gains S, mirror, ell=0, radial, then T,K, S minus ell, S minus radial.')
for e in [(1,2),(1,.25),(1,.75),(0.,.5),(-1.,0.),(1.,1.)]:
    a,b,c,z=[G(e,action) for action in [(0.,-1.),(0.,1.),(0.,0.),(-1.,0.)]]
    out(e,a,b,c,z,(a-b)/2,c-(a+b)/2,a-c,a-z)
out('7. Enriched two-world construction. X,Y,hx,hy,p,q,cp,cq,DA,T_off,meanabs gap, H-group X,Y,D, S movement and cross distance all constrained.')
from math import fsum
for f in (1.,1.25):
    mm=[]
    for key,z,arm in zip(v['seeds'],v['rows'],v['arm']):
        x,y,hs,hn,d,c,da,to,dh,hx,hw,w=z
        p1,q1,cp,cq=arm[5:9]
        k=(x+2*hs)/d
        qp=(x+hs-p1)/(x+hs);qn=(hn-q1)/hs
        mass=cp+q1-to
        atoms=[]
        for tag,dd,xx,yy in [('G',dh,hx,hx-hw),('L',d-dh,x-hx,x-da-hx+hw)]:
            yp,yn=(dd*k+xx)/2,(dd*k-xx)/2
            assert min(yp,yn)>0
            for sign,u,r in [(1.,yp,qp),(-1.,yn,qn)]:
                # real X, real Y, S displacement, N displacement, group
                atoms.append((sign*u*r,sign*u*r,u*r,u*r*f,tag))
                atoms.append((sign*u*(1-r),0.,u*(1-r),0.,tag))
            net=yy-qp*yp+qn*yn
            exc=mass*dd/d
            assert abs(net)<exc
            for sign in (1.,-1.):
                amp=(exc+sign*net)/2
                atoms.append((0.,sign*amp,dd*(1-k)*amp/exc,amp*f,tag))
        for sign in (1.,-1.):
            amp=(to+sign*(y-x+da))/2
            atoms.append((0.,sign*amp,0.,amp*f,'0'))
        def vv(x,y,u,z,t):
            xp,yp,xn,yn=max(0.,x),max(0.,y),max(0.,-x),max(0.,-y)
            return [x,y,xn,yn,max(0.,xp-yp),max(0.,yn-xn),max(0.,yp-xp),max(0.,xn-yn),(x-y)*(t!='0'),abs(y)*(t=='0'),abs(x-y),x*(t=='G'),y*(t=='G'),u*(t=='G'),u,z]
        lo=sum(max(abs(u-z0),abs(a-b)) for a,b,u,z0,t in atoms if t!='0')
        hi=sum(u+z0 for a,b,u,z0,t in atoms if t!='0')
        assert lo<c<hi
        mix=(c-lo)/(hi-lo)
        cc=0.;nchecks=0
        # realize each weighted atom with six frames, repeat five times. Values represent weight * raw length.
        for a,b,u,z0,t in atoms:
            assert u>=abs(a)-1e-10 and z0>=abs(b)-1e-10
            S=[];N=[]
            for sign in (1.,-1.):
                qa=(u+sign*a)/2;qb=(z0+sign*b)/2
                common=(1-mix)*min(qa,qb)
                S.extend([-6*sign*common,-6*sign*(qa-common),0.])
                N.extend([-6*sign*common,0.,-6*sign*(qb-common)])
            for action,gain0,len0 in [(S,a,u),(N,b,z0)]:
                check(mean(abs(vv0) for vv0 in action),len0)
                check(mean(1000-abs(1000+vv0) for vv0 in action),gain0)
                nchecks+=2
            if t!='0':cc+=mean(abs(l-r) for l,r in zip(S,N))
        check(cc,c)
        vals=list(map(fsum,zip(*(vv(*a) for a in atoms))))
        targets=[x,y,hs,hn,p1,q1,cp,cq,da,to,w,hx,hx-hw,dh,d,f*(y+2*hn)]
        for obs,tar in zip(vals,targets):check(obs,tar)
        mm.append(vals[-1])
        out(f,key,lo,c,hi,cc,vals[-1],max(abs(s-r) for s,r in zip(vals,targets)),nchecks)
    out('pooled N mass, diff from S',mean(mm),mean(mm)-v['pool'][4])
out('8. Positive proxy gain, h=(1,0) lambda=1, s=(-.6,-.8), R=(-.6,.8), ell=(-.6,0), radial=(-1,0).')
out('same predicted gain',G((1.,0.),(-.6,-.8)),G((1.,0.),(-.6,.8)))
out('e, gains of s,R,ell,f, signed benefit, cost, net over ell, net over f')
for e in [(1.,.20),(1.,.45),(-1.,0.),(1.,1.)]:
    a,b,c,z=[G(e,action) for action in [(-.6,-.8),(-.6,.8),(-.6,0.),(-1.,0.)]]
    out(e,a,b,c,z,(a-b)/2,c-(a+b)/2,a-c,a-z)
print('PASS')
