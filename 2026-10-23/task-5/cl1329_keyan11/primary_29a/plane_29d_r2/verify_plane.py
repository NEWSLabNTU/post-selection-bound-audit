from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import sys, math
from fractions import Fraction as F
import numpy as np
targets=[["cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py","6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"],["cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py","377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"],["cl1329_keyan11/primary_29a/p12_bridge.py","d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"],["cl1329_keyan11/primary_29a/shared/shared_target.py","1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"],["cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py","2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"]]
for p,h in targets:read(T/p,h)
sys.path[:0]=list(dict.fromkeys(str((T/p).parent) for p,h in targets))
import book16,exact16,p12_bridge,shared_target,plane_29d as lib
for module,(p,h) in zip((book16,exact16,p12_bridge,shared_target,lib),targets):
    ck('origin '+module.__name__,Path(module.__file__).resolve(),T/p)

LIMIT=F(1,1000)
def show(name,q):
    print('PROOF',name,'path',q.path,'upper',float(q.point_hi),'lower',float(q.lower),
          'gap',float(q.gap),'debit',float(q.debit),'correction',float(q.correction),flush=True)

def near(name,x,y):
    # Only for reproducing analytic hand values, never used for feasibility.
    print(name,'observed',x,'expected',y,flush=True)
    ck(name+' abs <= 1e-9',abs(x-y)<=1e-9,True)

def rejects(tag,call,why):
    try:call()
    except ValueError as ex:reason=str(ex)
    else:reason='accepted'
    ck('REJECT '+tag,reason,why)

def fixed(*pairs):
    return np.repeat(np.array(pairs,dtype=float)[:,None,:],30,axis=1)

def rotate(a):
    t=a.copy()
    t[:,15:,0]=-a[:,15:,1]
    t[:,15:,1]=a[:,15:,0]
    return t

def audit(name,cols,count,p):
    # Independent validation against the initial arrays; do not use the reduced basis.
    z=list(zip(p.z[::2],p.z[1::2]))
    ck(name+' frames',len(z),len(count)*30)
    ck(name+' unit',all(a*a+b*b<=1 for a,b in z),True)
    if p.path=='orthogonal':
        ips=[]
        for key,free,col in cols:
            val=sum(count[i//30]*(F(float(x))*a+F(float(y))*b)
                    for i,((x,y),(a,b)) in enumerate(zip(col.reshape(-1,2),z)))
            ips.append(val==0 if free else val<=0)
        ck(name+' exact original products',ips,[True]*len(cols))

def analytic(name,b,w,cols,n,objective,route):
    p=lib.certify(b,w)
    show(name,p)
    audit(name,cols,n,p)
    ck(name+' route',p.path,route)
    ck(name+' exact enclosing square',p.lower**2<=objective<=p.point_hi**2,True)
    ck(name+' signed gap',0<=p.gap<=LIMIT,True)
    near(name+' lower',float(p.lower),math.sqrt(objective))
    return p

# P24: exact cancellation on original stored floats; no float multiply to set expectations.
a=fixed((1,1))
up=np.nextafter(1.,2.)
t=fixed((0,1))
r=fixed((1,.1))
ix=fixed((1,0)); iy=fixed((0,1))
last=ix+iy
last[0,29,1]=up
pulse=np.zeros_like(last)
pulse[0,29,1]=1
stress=[
    ('ulp',(a,fixed((1,up))),t,(-2**52,2**52)),
    ('rounded-triple',(r,3*r),t,(-3*2**55,2**55)),
    ('near-sum',(ix,iy,last),pulse,(-2**52,-2**52,2**52)),
    ('tiny',(ix*2.**-600,),ix,(2**600,))]
for label,arms,target,w in stress:
    cols=tuple(('a'+str(i),i==0 or i<len(w)-1,rotate(a)) for i,a in enumerate(arms))
    b=lib.block(rotate(target),cols,(1,))
    ck(label+' original columns kept',len(b.keep),len(w))
    p=analytic('24 '+label,b,w,cols,(1,),0,'inverse')
    ck(label+' exact zero',(p.point_hi,p.lower,p.gap),(0,0,0))
    if label=='tiny':ck('tiny scale',b.scales,(2**600,))
    if label=='ulp':
        changed=(cols[0],('a1',False,cols[0][2]))
        rejects('24 rounded-column',lambda:lib.require_same_problem(b,lib.block(rotate(target),changed,(1,))),'wrong-column')

# P25: independently derived from the two windows. No reference to the old tests.
u=fixed((2,1),(0,1))
g=fixed((1,0),(1,0))
base=fixed((0,0),(2,0))
s=fixed((0,.5),(0,.5))
zero=np.zeros_like(u)
n=(1,1)
cols=(('G',True,g),('B',False,base),('V.direct',False,g))
b=lib.block(u,cols,n)
ck('25 identical kept',b.keep,(0,1))
p=analytic('25 direct',b,(1,0,0),cols,n,2,'inverse')
permuted=tuple(reversed(cols))
bp=lib.block(u,permuted,n)
lib.require_same_problem(b,bp)
pp=analytic('25 permutation',bp,(0,0,1),permuted,n,2,'inverse')
ck('25 free copy first',bp.keep,(2,1))
ck('25 permutation lower',pp.lower,p.lower)
rot=tuple((k,f,rotate(a)) for k,f,a in cols)
analytic('25 rotating',lib.block(rotate(u),rot,n),(1,0,0),rot,n,2,'inverse')

fit,book=lib.ledger(u,g,zero,base,g,s,n)
ck('25 fit',fit.status,'within')
ck('25 point gap',fit.gap<=LIMIT,True)
for key,want in [('B',math.sqrt(5)),('V',math.sqrt(5)/2),('alpha',math.sqrt(5)/2),
                 ('retuned',math.sqrt(5)-math.sqrt(2)),('remaining',math.sqrt(2)-math.sqrt(5)/2)]:
    near('25 '+key,book[key],want)
near('25 identity',book['retuned']+book['remaining'],book['alpha'])
bad=(cols[0],('B',True,base),cols[2])
wrong=lib.block(u,bad,n)
rejects('25 free base',lambda:lib.require_same_problem(b,wrong),'wrong-column')
q=analytic('25 free base counterfactual',wrong,(2,-1,0),bad,n,1,'inverse')
near('25 free base effect',float(q.lower)-math.sqrt(5)/2,1-math.sqrt(5)/2)
rejects('25 negative weight',lambda:lib.certify(b,(2,-1,0)),'weights')
for free in (False,True):
    c=cols[:2]+(('sum',free,g+base),)
    bc=lib.block(u,c,n)
    ck('25 sum retained',len(bc.keep),3)
    wt=(3,0,-1) if free else (1,0,0)
    proof=analytic('25 sum free='+str(free),bc,wt,c,n,1 if free else 2,'orthogonal')
    ck('25 singular',proof.eigen,0)

# This non-optimal candidate forces the positive constrained column into the projection.
c=(cols[0],('flip',False,-base),('sum',False,g-base))
q=lib.certify(lib.block(u,c,(3,1)),(0,0,0))
show('24 correction',q)
audit('24 correction',c,(3,1),q)
ck('24 positive active',len(q.active)>1 and q.correction>0 and 0<q.lower<=1,True)
retry=lib.fit(b,initial=(0,0,0))
ck('24 restart',(len(retry.attempts),retry.attempts[0].gap>LIMIT,
                 retry.attempts[0].debit>0,retry.status),(2,True,True,'within'))
show('24 restarted',retry.point)
ck('24 empty block',lib.fit(lib.block(u,cols,(0,0))).status,'empty')

# P26: V consists solely of V.direct. Removing precisely that column changes the cone.
direct=fixed((2,0),(0,0))
c26=cols[:2]+(('V.direct',False,direct),)
b26=lib.block(u,c26,n)
analytic('26 S zero',b26,(0,0,1),c26,n,1,'orthogonal')
result,book=lib.ledger(u,g,zero,base,direct,zero,n)
ck('26 fit',result.status,'within')
near('26 difference',book['remaining'],0)
ck('26 lower minus V nonpositive',book['lower_minus_V']<=0,True)
dropped=lib.block(u,c26[:-1],n)
rejects('26 missing direct',lambda:lib.require_same_problem(b26,dropped),'wrong-column')
q=analytic('26 missing counterfactual',dropped,(1,0),c26[:-1],n,2,'inverse')
near('26 omitted effect',float(q.lower)-1,math.sqrt(2)-1)
# New 29A link: read only the synthetic returned seed. The five arms below are
# fabricated here, not reconstructed from any errors, target or action winner.
seed=shared_target.run('AutoBot','plane','both')[0]
keys=tuple((w.key,w.fold,w.anchor) for w in seed.windows if w.actions)
cg=np.zeros_like(u)
cg[:, :15,0]=np.array([[-200.],[175.]])
cg[:,15:,1]=np.array([[125.],[500.]])
n6=np.zeros_like(u);n6[:,:15,0]=12.5
bx=cg.copy();bx[:,:,1]=0.
dy=cg.copy();dy[:,:,0]=0.
bridge=lib.from_29a(seed,keys,cg,n6,bx,dy,(1,2))
expected=np.array([[[-187.5,375.]]*15+[[62.5,125.]]*15,
                   [[187.5,375.]]*15+[[62.5,500.]]*15])
ck('link residual',bridge.y,tuple(F(float(v)) for v in expected.flat))
ck('link cone',(bridge.names,bridge.free),
   (('CG.x','CG.y','N6','B','V.direct'),(True,True,True,False,False)))
ck('link original arms',bridge.columns==tuple(tuple(F(float(v)) for v in a.flat) for a in (bx,dy,n6,bx,dy)),True)
arms=(('CG.x',True,bx),('CG.y',True,dy),('N6',True,n6),('B',False,bx),('V.direct',False,dy))
q=analytic('link two-axis',bridge,(1,1,1,0,0),arms,(1,2),F(875,4)**2,'inverse')
ck('link exact',q.gap,0)
rejects('link key order',lambda:lib.from_29a(seed,keys[::-1],cg,n6,bx,dy,(1,2)),'keys')
for p,h in targets:read(T/p,h)
print('RESULT: PASS')
