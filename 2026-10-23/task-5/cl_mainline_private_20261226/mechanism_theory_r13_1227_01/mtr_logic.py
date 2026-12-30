"""Read only a named released aggregate. Synthetic alternate worlds keep synthetic error vectors and budgets, no real scene data."""
from hashlib import sha256
from pathlib import Path
import numpy as np, json
f,h=["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"]
b=Path(f).read_bytes()
print('source observed',sha256(b).hexdigest(),'expected',h);assert sha256(b).hexdigest()==h
j=json.loads(b)
def ck(name,x,y,eps=1e-10):
    print(name,'observed',x,'expected',y)
    assert np.allclose(x,y,rtol=0,atol=eps)
data={}
for k,n in [('all',5858),('own',3247)]:
    z=j['by_support'][k]; pair=z['pairs']['CG|F0']; d=j['donor'][k]
    ck(k+' common paired supports',[z['n'],d['n']],[n,n],0)
    s=z['arms']['S|F0']; g=z['arms']['CG|F0']
    a=s['increment'];c=g['increment'];t=a-d['point']
    ck(k+' pair via both bases',[a-c,s['native']-g['native']],[pair['point']]*2)
    ck(k+' triple difference arithmetic only',pair['point']+(c-t),d['point'])
    print(k,'S CG donor-relative-to-calibration inferred on common denominator',a,c,t,'CG minus T',c-t,'fraction of S minus T', (c-t)/d['point'])
    print('S minus CG marginal/simultaneous 95',pair['ordinary95'],pair['simultaneous95'],'S minus donor',d['A95'])
    ck(k+' intervals sign pattern', [pair['ordinary95'][0]<0<pair['ordinary95'][1],d['A95'][0]>0],[True,True],0)
    data[k]=np.array([a,c,t])
ck('eligible to all scale applied only to component points',data['own']*3247/5858,data['all'])
# Pure examples only, 30 frames of identical radius L. All exposed values below this line are synthetic,
# except anchors of three MEANS and support sizes. No bootstrap IDs or true gate flags.
n=3247; k=n//2
ss=np.r_[np.ones(k),-np.ones(k),0.]
s,c,t=data['own']
S=s+0*ss; C=c+17*ss; T=t+.5*ss
d=np.stack([S,C,T],axis=1)
ck('synthetic means',d.mean(0),data['own'])
def build(d,h):
    L=100.
    # Frame-wise gain d. Offset x with chosen length m exists iff |d|<=m<=2L-d.
    m=25+np.array([-1.,1.])[None,:]*h
    d=d[:,None]
    g=(2*L*d-d*d+m*m)/(2*L)
    y=np.sqrt(np.maximum(0.,m*m-g*g))
    x=np.stack([g,y],axis=-1)
    u=np.array([L,0])
    act=L-np.linalg.norm(u-x,axis=2)
    assert (np.abs(d)<=m).all() and (m<=2*L-d).all()
    assert np.max(abs(act-d))<1.e-11
    assert np.max(abs(np.linalg.norm(x,axis=2).mean(1)-25))<1.e-11
    return act.mean(1),g.mean()/25
def world(tag,mix):
    obs=np.zeros_like(d); a=[]
    for i,h in enumerate(mix):obs[:,i],a0=build(d[:,i],h);a.append(a0)
    ck(tag+' gain and budget constraints, maximum deviation',np.max(abs(obs-d)),0.)
    print(tag,'slopes S CG T',a,'S minus T, S minus CG',a[0]-a[2],a[0]-a[1])
    return obs,np.array(a)
left,al=world('I',[23,0,0]); right,ar=world('II',[0,0,23])
ck('opposite directional predictions across worlds',[al[0]>al[2],ar[0]<ar[2]],[True,True],0)
ck('synthetic paired vectors equal across worlds, maximum deviation',np.max(abs(left-right)),0.)
# All resamples are functions only of three counts, so can pair exactly.
cc=np.random.default_rng(130041).multinomial(n,[k/n,k/n,1/n],2000)
idx=[0,k,-1]
draw0=cc@left[idx]/n;draw1=cc@right[idx]/n
ck('all 2000 synthetic paired draws equal in both worlds, maximum deviation',np.max(abs(draw0-draw1)),0.)
for i in (1,2):
    lo,hi=np.quantile(draw0[:,0]-draw0[:,i],[.025,.975])
    print('synthetic 95 endpoints vs',('S','CG','T')[i],lo,hi)
    ck('synthetic decisions', [lo>0,hi>0],[i==2,True],0)
# Compare the two composition terms on a single eligible aggregate, no model mechanism observation.
# Illustrate toy point inequality R3 = (CG-S loss)+(S-V loss)-(CG-B3 loss)
for beta,slack in [(.0,.30),(.4,.30)]:
    r=c*-1+s+beta-slack
    print('toy not measured: raw slope-free net effect beta=J_S-V; CG catchup; R3',beta,slack,r)
print('RESULT: PASS')