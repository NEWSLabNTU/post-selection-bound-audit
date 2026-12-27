"""Independent numeric checks of the external response. All inference is conditional on fixed estimands."""
from pathlib import Path
import math,json,hashlib,sys
from decimal import Decimal
import itertools
import numpy as np
from scipy.special import ndtr
from scipy.stats import binom
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from analysis import rd,out,eq,old,sid,n
rec=json.loads((root/'RECEIPT.json').read_bytes())
assert rec['id']==json.loads((root/'ACK.json').read_bytes())['id']
assert rec['status']=='completed' and rec['incomplete_details'] is None
assert rec['model']=='gpt-6.3-astra' and rec['max_output_tokens']==100000 and rec['reasoning']['effort']=='max'
digest=lambda k:hashlib.sha256((root/k).read_bytes()).hexdigest()
assert rec['body_sha']==digest('ANSWER.md') and json.loads((root/'SENT.json').read_bytes())['request_sha']==digest('request.json')
assert json.loads((root/'request.json').read_bytes())['input']==(root/'QUESTION.md').read_text('utf8')
print('one ACK matches completed output, duration in seconds',rec['completed_at']-rec['created_at'],'usage',rec['usage'])
inputs=old.read()
p=rd('cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt',lambda x:json.loads(x.splitlines()[-1]))
a=rd('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
wf=rd('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt',lambda x:json.loads(x.splitlines()[2].split(' ',3)[3]))
data=[]
for nm,r,V,band in inputs:
    X,Y,_,_,P,Q,ci,ca,act,top,xg,dg,da,toff,cut,M,Mg=V.T
    L=P+Q+ci+ca
    d=X-Y;w=d.mean();l=L.mean()
    left,right=w-band[0],band[1]-w
    bandx=(a['endpoints']['W1']['A95'] if nm=='AB' else next(t[6:8] for t in wf['core'] if t[4]=='W1' and t[3]==sid))
    data.append((w,l,left,right))
    out(nm+' W,L,absolute endpoints distances, rel distances, b, W/X, W interval width/X width, common-L threshold for 20% and corresponding concentration proxy',w,l,left,right,left/l,right/l,w/l,w/X.mean(),sum([left,right])/(bandx[1]-bandx[0]),.2*l+.8*w,(.2*l+.8*w)**2/(w*w+n*((left+right)/3.92)**2))
    if nm=='AB':
        out('WOMD X_G-Y',*(xg-Y),(xg-Y).mean())
        out('WOMD X_G-Y_G',*dg,dg.mean())
        z=np.stack([dg,da-dg,d-da],axis=1)
        for i in range(3):out('G R O',*z[i])
        out('leave-one-seed, train on other two contributions, compared with N',*(z*((z.sum(0)-z)>0)).sum(1), (z*((z.sum(0)-z)>0)).sum()/3)
        ab=[d,L,da,toff,act]
A,B=data
for which in [2,3]:
    assert A[0]/A[1]<A[which]/A[1]<B[which]/B[1]<B[0]/B[1]
    assert B[which]<A[0]<B[0]<A[which]
out('width ratio AB/WF',sum(A[2:])/sum(B[2:]))
csvpath='cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/'
u=rd(csvpath+'contrasts_theta.json.indexed')
v=rd(csvpath+'displacement_v11.json.indexed')['systems']
q=rd('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt',lambda x:json.loads(x.splitlines()[0]))['supplement']
hold=[]
for i,sj in enumerate(sid):
    s=str(sj);g=v[s]['groups']['V_prime'];gd=v[s]['groups']['V']
    assert v[s]['geometry_check']['passed'] and not any(v[s]['violations'].values())
    eq(g['pi'],gd['pi']);eq(g['sigma'],gd['sigma'])
    x,y,d=[u['tables'][k][s]['point'] for k in ['S-C-med','N6-C-med','S-N6']]
    eq(g['acted_U'],x);eq(gd['acted_U'],q['contribution_mm'][s]['D_A']);eq(d,x-y)
    row=q['gain21_tables']['gain_appendix_mm'][i]
    assert row[:3]==['Q6',[sj],'mm']
    MG=g['group_U']/g['group_per_mm'];LY=y+2*row[4];eq(MG,x*g['sigma']/g['acted_per_mm'])
    xx=g['group_U'];dx=gd['group_U'];yg=xx-dx
    hold.append([xx,y,xx-y,MG,LY,LY-MG,dx,yg,yg-y,gd['acted_U']-dx,x,dx+(yg-y)])
h=np.array(hold)
eq(h[:,2],h[:,-1]);assert min(h[:,0])>max(h[:,1]) and max(h[:,3])<min(h[:,4])
for j,v0 in zip([*sid,'joint'],[*h,h.mean(0)]):
    out('HOLD '+str(j)+' Sg N all gain diff M_Sg LY min_saving Dg Yg Yg-Y Dr X diffcheck',*v0)
out('cross seed envelope min gap, min distance saved',min(h[:,0])-max(h[:,1]),min(h[:,4])-max(h[:,3]))
# External witness 9.2
q0=100**2/n;K=np.sqrt(4000.);J=np.sqrt(5700-2*q0)
def toy(patt,three):
    reg=[sg*np.roll(patt,r) for r in range(3) for sg in (-1,1)]*500
    big=lambda t:[sg*np.roll((t,0.,0.),r) for r in range(3) for sg in (-1,1)]
    extra=[(K,K,K),(-K,-K,-K)]+[(0.,)*3]*4 if three else big(K)
    return np.array(reg+extra+big(J)+[(1.,)*3]*100+[(0.,)*3]*(n-3112))
t0=toy([1,1,2],False);t1=toy([1,1,-2],True)
eq(np.sort(t0,axis=0),np.sort(t1,axis=0))
for t in (t0,t1):
    eq(np.corrcoef(t.T),.2+.8*np.eye(3))
    out('external U or V: b, ratio shared, shared loss',t.mean()/abs(t).mean(),np.maximum(-t.mean(1),0).mean()/np.maximum(-t,0).mean(),np.maximum(-t,0).mean()-np.maximum(-t.mean(1),0).mean())
# Sharp two-frame claim, all proof edges incl h_mirror=0 and equal.
for hp,hm in [(1,0),(1,1),(.7,.66),(63.899,45.371),(75.106,51.398)]:
    for M in (3*hp-hm,4*hp,7*hp):
        for t in [0,.2,.7,1]:
            u=(3*hp-hm)/M
            e=M*np.array([[1,1],[-1,-1],[-1,0],[0,-1],[0,0],[1,-1],[-1,1]])
            weights=np.array([hp/M,hm/M,(hp-hm)/M,(hp-hm)/M,(1-t)*(1-u),t*(1-u)/2,t*(1-u)/2])
            eq(weights.sum(),1);eq(weights@np.sign(e),[0.,0.])
            d=(abs(e)-abs(e-M)).mean(1);mir=(abs(e)-abs(e+M)).mean(1)
            eq(weights@d,weights@mir)
            eq(weights@d,(1-t)*(2*hp-M)-t*(hp-hm))
            eq(weights@np.maximum(0.,d),hp);eq(weights@np.maximum(0.,mir),hm)
print('two frame examples all passed including equal and zero mirror cases')
# Non-Gaussian bounds. Exact empirical bootstrap idealization (conditional on fixed columns).
def chernoff(x,y):return math.exp(-20000*(x*math.log(x/y)+(1-x)*math.log((1-x)/(1-y))))
out('KL upper bounds for the empirical quantiles',chernoff(.025,.021),chernoff(.025,.03),chernoff(.05,.044))
out('binomial tail for the same events',binom.sf(499,20000,.021),binom.cdf(500,20000,.03),binom.sf(999,20000,.044))
w,l,le,ri=A
x,y=le/.620,ri/.620
alpha=.021
lower=alpha*(x+y)**2*(x*y-1)**2/(x*x+y*y)+alpha**2/(1-2*alpha)*(x*x+y*y-2-abs(x-y))**2
out('A full x y, moment lower vs upper, W/.62',x,y,lower,2.5-3/n,w/.620);assert lower>2.5-3/n
p0=.06
mass=1-p0-math.sqrt(3*p0*(1-p0));a0=.95;t=math.pi/a0
ceiling=1-2*mass/(a0*a0)
envelope=math.exp(-(1-math.cos(t))+t**4/(8*n))
out('B full max radius, mass lower, real phi upper, modulus upper, W/.675',max(B[2:])/.675,mass,ceiling,envelope,B[0]/.675)
assert max(B[2:])/.675<a0 and ceiling<-envelope
d,L,da,toff,act=ab
s0=np.array([.90,.96,1.36]);ell=(L-toff-act/n*abs(da))/s0
qb=1-ell**2/act
out('ell lower',*ell);out('q upper',*qb)
b3=qb**1.5+(3*qb+1)/np.sqrt(act)
b4=qb**2+4*qb**1.5/np.sqrt(act)+(6*qb+1)/act
out('b3 upper from data',*b3);out('b4 upper from data',*b4)
B3=np.array([.307,.203,.263]);B4=np.array([.193,.107,.155])
print('used caps valid?',all(b3<=B3),all(b4<=B4))
B3=np.maximum(B3,b3);B4=np.maximum(B4,b4)
delta=3.5**4/(8*n*(1-3.5**2/(2*n)))
logbound=np.expm1(delta)/3.5**4
print('small characteristic function correction',logbound)
assert logbound<.000022
A1=B4/24;B1=B3**2/72;c=.5-3.5**2*A1;h0=c*A1/B1
I=2/math.pi*((A1+.000022)/(2*c*c)+B1/c**3*np.exp(-h0)*(1+h0/2))
out('I small',*I)
c2=.5*((ell-12/(2*math.pi))/np.sqrt(act))**2-12**2/(8*n)
out('A2 exponent min coefficients',*c2);assert min(c2)>.26
c3=min((r*(47-r/math.pi))**2/(4*n) for r in (12,120));print('A3 exponent min',c3)
assert c3>11.4 and min(ell)>47
tail=lambda c,r:math.exp(-c*r*r)/(2*c*r*r)
IR=2/math.pi*(tail(.26,3.5)+tail(.5,3.5)+math.exp(-11.4)*math.log(10)+tail(.035**2/2,120))
print('tail integral ceiling',IR)
assert IR<.0044
h=np.array([min(abs(da[i]-np.array(p['seeds'][str(sj)]['A']['contribution'][1]['A95']))) for i,sj in enumerate(sid)])
tail0=2*ndtr(-(h/s0-.07)/math.sqrt(1+.035**2))
tailprob=(I+IR+tail0)/ndtr(2.)
out('smoothed Gaussian tails',*tail0);out('total tail upper per seed',*tailprob)
assert max(tailprob)<.044
out('union KL bound over three columns',3*chernoff(.05,.044))
lift=(toff**2/((4972-act)/n)+da**2-d**2)/n
sinf=math.sqrt(np.sum(s0**2+lift))/3
out('positive-cov lower SE proxy-free, ratio upper',sinf,w/sinf);assert w/sinf<1.92
print('Checks complete; assumptions in report. No simulated resampling used for nonnormal inequalities.')
