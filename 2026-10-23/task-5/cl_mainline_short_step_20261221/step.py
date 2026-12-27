"""Step-length audit on approved aggregates. From T5:
python -IB -X utf8 cl_mainline_short_step_20261221/step.py
Deterministic. No raw cases, evaluation labels, learned parameters, or model execution.
Toy future coordinates are synthetic x-positions in mm, repeated for 15 frames each, y=0.
"""
from pathlib import Path
import math, runpy, contextlib, hashlib, io, sys, datetime
here=Path(__file__).resolve().parent
prior=here.parent/'cl_mainline_conditioning_20261221'
def checked(p,h):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    return p
review=checked(prior/'review.py','87687568ae91777949a5068c0331b9ab9e7cd79bc55b5f1697501539f7274ac7')
verify=checked(prior/'REVIEW.txt','a09d33458671c1c6984c55012d56d6d21c071c542f343d11dea5c22f55677907')
with contextlib.redirect_stdout(io.StringIO()) as s:
    r=runpy.run_path(str(review))
assert s.getvalue().splitlines()==verify.read_text('utf8').splitlines()
g=r['g'];v7=r['v7'];same=r['same'];out=r['out'];wt=r['wt'];delta=r['delta']
out('Python',sys.version.split()[0],'stdlib. All contributions on the full vehicle-day denominator, mm.')
# Day-mean grid granularity when n_day<=20. This is not a reverse lookup.
L=math.lcm(*range(1,21))
out('LCM; d*LCM max; smallest spacing; spacing / float64 step at 1',L,L*243,'%.14g'%(1/(L*243)),2**52/(243*L))
# Reproduce all 92 registered rates to their nearest lattice point, without solving an incidence problem.
s06=g['keys'][0]
o=g['order'];J=o['actual_J'][s06];P=o['P_diff'][s06]
groups=[v[s06] for v in g['speed']['bands'].values()]+list(P['cells'].values())+list(P['margins'].values())+list(J['cells'].values())+list(J['margins'].values())[:5]
assert len(groups)==46
errs=[];fract=[]
for group in groups:
    for arm in ['S','N6']:
        rate=group[arm+'_rate']['day_equal']['value'];den=L*group['counts']['days']
        errs.append(abs(rate-round(rate*den)/den));fract.append(abs(rate*den-round(rate*den)))
out('06 grid residual count, max rate residual, max fraction of lattice spacing',len(errs),'%.14g'%max(errs),max(fract))
assert max(fract)<.001
# Two configurations of three days each. Pairs are (n, acted), both margins fixed.
toys=[((2,1),(2,1),(6,3)),((2,1),(4,2),(4,2))]
for a in toys:
    out('Toy (n, acted)',a,'N A rate',sum(z[0] for z in a),sum(z[1] for z in a),math.fsum(s/n for n,s in a)/3)
# Unit step is the released N6 step. The threshold q is a post-read illustration.
out('fit W1 W4 W2 strict strict_gap; half linear reference, required bonus to tie W1, half necessary for ANY uniform match, half necessary for r<=1/2; balanced a, necessary U(a)')
for j,(name,vals) in enumerate(zip(g['seeds'],g['values'])):
    x,y,d=vals[:3]
    o3=g['data'](13)
    strict=o3['systems'][name]['N6-1se - C-med']['value'] if j<3 else o3['average']['N6-1se - C-med']
    a=x/(2*x-y)
    same(a*x,(1-a)*x+a*y)
    out(name,x,y,d,strict,x-strict,y/2,x-y/2,x/2,(x+y)/2,a,a*x)
    if j<3:
        bvals=(.05/.1,.1/.2,.2/.3,.3/.5,.5/.75,.75/1.)
        def guard(b,target):return min(b*target,(1.-b)*target+b*y)
        out(name,'if ANY shorter uniform step ties S: lower envelope for previous grid g(b), gap vs original, by b in [.5,.6,2/3,.75]',
            min(guard(b,x) for b in bvals),min(guard(b,x)-y for b in bvals),*[guard(b,x)-y for b in [.5,.6,2/3,.75]])
    if j==1:
        out('07 if gap only reduced to Delta: guaranteed lower bound for g(b)-W4 at previous grid (b=.5,.6,2/3,.75)',*[guard(b,x-delta)-y for b in [.5,.6,2/3,.75]])
        out('07 q=W1-Delta; U(.5) necessary for any r; U(.5) to reach q directly; minimum additional value vs chord, any r and half itself',x-delta,(x-delta)/2,x-delta,(d-delta)/2,x-delta-y/2)
        out('07 strict gate separate: U(.5) to rule out any fixed proportion matching S, half-step required extra vs strict chord',x/2,x-strict/2)
        out('07 O3 increase / W2 and remaining gap above Delta',(strict-y)/d,x-strict-delta)
    out(name,'D+ D- |D| and N6 on I: positive amount, loss amount',vals[13]+vals[14],vals[13]+vals[14]-d,2*(vals[13]+vals[14])-d,y+vals[12]-vals[7],vals[12]-vals[8])
# Synthetic dev and evaluation identical: one-dimensional distances, same constant action mask.
cand=(.05,.1,.2,.3,.5,.75,1.)
out('Grid example. kappa, positive gain (same distribution)',[(k,round(.9-abs(.9-k),6)) for k in (*cand,.9)])
out('previous grid fraction when not minimum',*[a/b for a,b in zip(cand,cand[1:])])
s,w=r['v7']['x'],r['v7']['y']
ell=2*s-w
out('07 scaling toy: step, peak r, peak value and full value, max on grid for minimum selected kappa',ell,s/ell,s,s-abs(s-ell),max(s-abs(s-ell*kap/.05) for kap in cand))
assert 0.<s/ell<1. and all(s-abs(s-ell*kap/.05)<w for kap in cand[1:])
# Check the one-interior-point bound using concave tent functions with an arbitrary single peak and fixed endpoints.
for goal in (s,s-delta):
    for r0 in (.01,.25,.5,.618,.75,.895,.99):
        for a in (.1,.5,.6,2/3,.75,.93):
            ft=goal*a/r0 if a<=r0 else ((1-a)*goal+(a-r0)*w)/(1-r0)
            assert ft>min(a*goal,(1-a)*goal+a*w)
out('Interior-point inequality on tent examples OK')
for z in [1.999,2.001]:
    action=min([1.,3.],key=lambda v:abs(z-v))
    out('Toy menu target, winner, score, realized gain',z,action,abs(z)-abs(z-action),1.-abs(1.-action))
# L-margin check from independent aggregate rows, no across-stratum weighting.
for k in g['keys']:
    p=list(o['P_diff'][k]['margins'].values())[5:]
    assert p==list(o['actual_J'][k]['margins'].values())[5:]
    out(k,'L: H1 H2 H3 and D1 D2 D3',*[v[f]['value'] for f in ('H_native','S - N6') for v in p])
# Exact algebraic allocation from the checked B3 version zero, with an extension to the off-gate.
def part(a,*b):return r['diff'](a,*b)
def build(v):
    x,y,d,da,u,vv,gp,gm,c,q0,p,cb,c1,c2,m1,m2,h1,h2,x1,d1,d2=[v[t] for t in
        'x y d da u v gp gm c q0 p cb c1 c2 m1 m2 h1 h2 x1 d1 d2'.split()]
    A=(176,19,1861); F=(224,19,2728); I=(126,19,1261)
    H=(45,0,366);K=(59,0,352);W=(40,0,350)
    U=part(A,I);Z=part(F,I);R1=part(H,W);R2=part(K,W);R0=part(I,W,R1,R2)
    ss=(0,0,320);uu=(25,0,360)
    cells={}
    # X and D are amounts; a and b are d1 and d2 amounts. Z has no d2 in V.
    def add(n,sz,X,D,a,b,strict=(0,0,0)):
        part(sz,strict)
        cells[n]=(sz,wt(sz),X,D,a,b,strict)
    for nm,num,xx in [('U+',uu,p),('U-',part(U,uu),-cb)]:
        add(nm,num,xx,xx,12.4*wt(num)/wt(U),12.4*wt(num)/wt(U))
    add('R1',R1,0.,0.,200*wt(R1),c2*wt(R1))
    add('R2',R2,-(d2-d1)*c1/200,d2-d1,c1*wt(R2),200*wt(R2))
    aa,bb,cc,dd=x1+5.6,5.6,5.3,d1+5.3
    t1=h1-200*wt(R1);t2=h2-200*wt(R2)
    l1=(t1*dd-t2*bb)/(aa*dd-cc*bb);l2=(t2*aa-t1*cc)/(aa*dd-cc*bb)
    add('W+', (20,0,215),aa,-cc,aa*l1,cc*l1)
    add('W-', (20,0,135),-bb,dd,bb*l2,dd*l2)
    add('r+',ss,gp-aa,cc-c,gp-aa,c-cc,(0,0,50))
    rr=gm-5.6-(d2-d1)*c1/200
    add('r-',ss,-rr,q0-d2-5.3,rr,q0-d2-5.3)
    add('r0',part(R0,ss,ss),0.,0.,m1-sum(a[4] for a in cells.values()),m2-sum(a[5] for a in cells.values()),(0,0,208))
    # Two subsets of positive Z, one negative. Choose the decomposition so strict N6 total is exact.
    ystrict=g['data'](13)['systems'][v['k']]['N6-1se - C-med']['value']
    yp=ystrict-(gp-aa-cc+c)*50/320
    assert 0<yp<u
    za=(18,0,582);zb=(31,0,151)
    add('Z1',za,0.,-yp,0.,0.,za)
    add('Z2',zb,0.,yp-u,0.,0.)
    add('Z3',part(Z,za,zb),0.,vv,0.,0.)
    assert tuple(map(sum,zip(*[s[0] for k,s in cells.items() if k.startswith('Z')])))==Z
    return cells
cells=build(v7)
def pos(x):return max(x,0.)
def mean_abs(a,b):return (abs(a[0]-b[0])+abs(a[1]-b[1]))/2
def mul(a,r):return a[0]*r,a[1]*r
origin=(0.,0.)
def geometry(nlength,y):
    assert nlength+1.e-9>=abs(y)
    return (max(0.,nlength+y),max(0.,nlength-y))
def amount(n,rho,world,step=64.):
    # Each component stands for 15 scoring frames, with the other coordinate always zero.
    sz,w,X,D,aa,bb,t=cells[n]
    y=(X-D)/w
    if n.startswith('U'):
        N=origin;S=geometry(aa/w,X/w);target=(S[0],0.)
    elif n.startswith('Z'):
        N=geometry(step,y);S=origin
        target=(N[0],0.) if world=='linear' else mul(N,(step+y)/(2*step))
    else:
        N=geometry((aa+bb)/w,y);S=mul(N,aa/(aa+bb));target=(N[0],0.)
    base=mean_abs(origin,target)
    same(base-mean_abs(S,target),X/w)
    same(base-mean_abs(N,target),y)
    if not n.startswith('Z'):
        same(mean_abs(origin,S),aa/w);same(mean_abs(N,S),bb/w)
    gain=base-mean_abs(mul(N,rho),target)
    return gain,base,N,S
# Verify the same movement vectors, base losses and endpoint gains, in both worlds.
K=v7['k'];rates=g['rates'][K]
for arm,ids in [('S',[n for n in cells if not n.startswith('Z')]),('N6',[n for n in cells if not n.startswith('U')]),('N6-1se',list(cells))]:
    counts=[cells[n][6 if arm=='N6-1se' else 0] for n in ids]
    assert sum(map(sum,counts))==rates[arm]['acted']
    same(sum(map(wt,counts)),rates[arm]['day_equal_rate'])
    out('Toy match',arm,sum(map(sum,counts)),sum(map(wt,counts)))
strict=sum(wt(row[6])*(row[2]-row[3])/row[1] for row in cells.values())
same(strict,g['data'](13)['systems'][K]['N6-1se - C-med']['value'])
pairs=[(row[2],row[2]-row[3]) for row in cells.values()]
def signs(x,y):
    a=pos(x)-pos(y);b=pos(-y)-pos(-x)
    return x,y,x-y,pos(-x),pos(-y),pos(a),pos(b),pos(-a),pos(-b)
for actual,expected in zip(map(sum,zip(*(signs(x,y) for x,y in pairs))),[v7[k] for k in 'x y d hx hy p q ca cb'.split()]):same(actual,expected)
A=[row for n,row in cells.items() if not n.startswith('Z')]
same(sum(row[3] for row in A),v7['da'])
for idx,cut,total,top,num,pi,d in [(4,v7['c1'],v7['m1'],v7['h1'],411,v7['r1'],v7['d1']),(5,v7['c2'],v7['m2'],v7['h2'],411,v7['r2'],v7['d2'])]:
    high=[row for row in A if row[idx]/row[1]>cut+1e-7]
    assert sum(sum(row[0]) for row in high)==num
    same(max(row[idx]/row[1] for row in A if row not in high),cut)
    same(sum(row[idx] for row in A),total);same(sum(row[idx] for row in high),top)
    same(sum(row[1] for row in high),pi);same(sum(row[3] for row in high),d)
    if idx==4:same(sum(row[2] for row in high),v7['x1'])
for n in cells:
    L0=amount(n,0.,'linear');R0=amount(n,0.,'curved')
    same(L0[1],R0[1]);assert L0[2:]==R0[2:]
    same(amount(n,1.,'linear')[0],amount(n,1.,'curved')[0])
    if not n.startswith('U'):
        u=L0[2];length=mean_abs(u,origin);axis=mul(u,1/length)
        same(mean_abs(axis,origin),1.)
        out('Synthetic tier',n,'count and strict count, length, two normalized x components',sum(cells[n][0]),sum(cells[n][6]),length,*axis)
# A feasible order of synthetic layers across three speed bands: Z3,Z2,r0,R1,R2,W-,W+,Z1,r+,r-.
# Only the global raw speed-by-action counts are checked. Not a fit to speed stratified means.
allocation=[{'Z3':783,'Z2':182,'r0':121},{'r0':213,'R1':21,'R2':21,'W-':155,'W+':235,'Z1':127},{'Z1':473,'r+':320,'r-':320}]
for n in cells:
    if not n.startswith('U'):assert sum(x.get(n,0) for x in allocation)==sum(cells[n][0])
for b,row,s in zip(['v0<0.5','0.5<=v0<5','v0>=5'],allocation,[19,97,534]):
    total,ns,nf,*_=g['row'](g['speed']['bands'][b][K])
    assert sum(row.values())==nf and sum(cnt for name,cnt in row.items() if not name.startswith('Z'))+s==ns
    out('Synthetic speed counts n A F: ',b,total,ns,nf)
assert sum([19,97,534])==650
mass=sum(row[1] for n,row in cells.items() if n.startswith('Z'))
out('07 toy: strict, Z weight, abs loss+gain on Z, C-to-N length on Z for exact half-step tie',strict,mass,v7['to'],(2*v7['x']-v7['y']+v7['to'])/mass)
def net(rho,world):
    active=off=0.
    for n,row in cells.items():
        amt=row[1]*amount(n,rho,world)[0]
        if n.startswith('Z'):off+=amt
        else:active+=amt
    return active+off,active,off
for rho in (0.,.25,.5,.625,.75,1.):
    x,y,z=net(rho,'linear');xx,yy,zz=net(rho,'curved')
    same(x,v7['y']*rho);same(y,yy)
    if rho==.5:
        same(xx,.5*(v7['y']+64*mass-v7['to']))
        assert x<v7['x']<xx
    out('Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved',rho,x,xx,yy,z,zz,v7['x']-xx)
out('07 r=half D_A, O in second example',v7['x']-net(.5,'curved')[1],-net(.5,'curved')[2])
out('Synthetic only. No fit to real P10 values, joint strata, day-specific outcomes, candidate generation, or other arms.')
path=checked(here.parent/'cl131_post_seed2_tools/phase_b/ssh_log/10371_10.4.42.241/stdout.txt','c6862d85a7f96e422bbd832bfbe844ab6325f2ad0a1801aed49843e33745702c')
lines=path.read_text('utf8').splitlines()
t=datetime.datetime.strptime(lines[0].split()[0],'%Y-%m-%dT%H:%M:%S%z');ng=int(lines[14].split()[1])
assert ng==100
out('Administrative snapshot and remaining-groups-only scenario',t.isoformat(),ng,107,(t+datetime.timedelta(seconds=(107-ng)*1230)).isoformat())
