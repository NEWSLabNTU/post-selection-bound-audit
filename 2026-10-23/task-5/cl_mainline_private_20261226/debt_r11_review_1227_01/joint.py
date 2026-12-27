"""Only deterministic synthetic counterexamples. Check both tails in the handed implementation.
The two-window block reproduces an extreme unrestricted signed weight contrast. A five-window block tests embedding.
"""
from pathlib import Path
import hashlib
file=Path(__file__).with_name('qr_test.py')
raw=file.read_bytes()
print('local recipe',hashlib.sha256(raw).hexdigest())
exec(raw.decode().split('for b in [2.**-5')[0])
a,A,w0=setup(1.,20,2.**-5)
def run(n):
    t=np.tile(a[:30],(n,1)); C=np.tile(A[:30],(n,1,1)); nn=(3,4)
    full=min([fit(t,C,nn,w=np.eye(5)[i]) for i in [3,4]],key=lambda pair:pair[1])
    fw,fv=full
    rng=np.random.default_rng(271211)
    dr=rng.multinomial(n,np.full(n,1/n),size=2000)
    uniq,ind=np.unique(dr,axis=0,return_inverse=True);ind=ind.reshape(-1)
    vals=[];sol=[]
    for y in uniq:
        c=np.repeat(y,30)
        q,pr=fit(t,C,nn,w=fw,c=c)
        floor,aim=floor_of(t,C,q,nn,c,v=t)
        vals.append([pr,floor,pr-floor,aim]);sol.append(q)
    obs=np.array(vals)[ind]
    lo=obs[:,1]
    L=np.quantile(lo,.025)
    idx=np.argsort(lo,kind='stable')[:60]
    Ws=[fw]+[sol[ind[i]] for i in idx]
    def lower_at(w):
        per=length(t-move(C,w)).reshape(n,30).mean(1)
        return np.quantile(dr@per/n,.025)
    R=min(map(lower_at,Ws))
    lf,aim=floor_of(t,C,fw,nn,v=t)
    print('scene count, distinct counts, candidates (want 61)',n,len(uniq),len(Ws))
    print('fixed exact weight:',w0,'max abs error expected 0',np.abs(t-move(C,w0)).max(),'quantile expected 0',lower_at(w0))
    print('point upper, floor (should be <=0), gap',fv,lf,fv-lf)
    print('L (should be <=0), R, L<=R, max gap, gap>.001 count, floor>0 count expected 0',L,R,L<=R,obs[:,2].max(),np.sum(obs[:,2]>.001),np.sum(lo>0.))
    print('positive lower ends together with 0 true floor despite gap check?',bool(min(lf,L)>0 and L<=R and max(fv-lf,obs[:,2].max())<=.001))
for n in [2,5]:run(n)
print('Diagnostic for example 25. Exact witness [1,0,0] has zero product with repeated free column and negative product on the other column.')
t=np.array([[2.,1.],[0.,1.]])
C=np.stack([np.array([[1.,0.],[1.,0.]]),np.array([[0.,0.],[2.,0.]]),np.array([[1.,0.],[1.,0.]])],1)
v=np.array([[1.,.5],[1.,.5]])
for ww in [fit(t,C,nonneg=(1,2))[0],np.array([1.,0.,0.])]:
    pr=length(t-move(C,ww)).mean()
    fl,aim=floor_of(t,C,ww,(1,2),v=v)
    print('weight, primal, expected sqrt(2), reported lower, gap (want <=.001), aim',ww,pr,np.sqrt(2),fl,pr-fl,aim)
    e=t-move(C,ww); s=np.sqrt(.5)
    z=(e/np.sqrt((e*e).sum(-1)+.001**2)[:,None]*s).ravel()
    Y=(C*s).transpose(0,2,1).reshape(4,3)
    q,_=np.linalg.qr(Y[:,:1]/np.linalg.norm(Y[:,:1],axis=0))
    for i in range(2):z-=q@(q.T@z)
    print('after projection: Y.T @ z, last is redundant, exact last dot expected 0',Y.T@z)
print('Width diagnostic. 90 frames, a single signed column, exact optimal weight 1, candidate 1.02. Each of the last 88 positions always misses by 1.')
line=lambda a:np.column_stack([a,np.zeros_like(a)])
g=line(np.r_[1.,1.,np.zeros(88)])
t=line(np.ones(90))
v=line(np.r_[1.5,.5,np.zeros(88)])
x=1.02*g
pr=length(t-x).mean()
fl,aim=floor_of(t,g[:,None],[1.02],v=v)
print('90-frame primal, true dual and gap, solver lower, reported gap, approximate aim, width',pr,88/90,pr-88/90,fl,pr-fl,aim,width(t-x,v-x))
for d in (-1.,1.):
    z=line(np.r_[d,-d,np.ones(88)])
    print('norm<=1, free=0, dual=88/90, aim expected +/- 1/90',length(z).max(),(z*g).sum()/90,(z*t).sum()/90,(z*v).sum()/90)
h=v-x;r=length(t-x);sel=r>=.01
B=(sel*length(h)**2/np.maximum(r,.01)).mean();gap=pr-88/90
print('corrected width upper bound per 2 exact duals; expected >=2/90',width(t-x,h)+2*np.sqrt(2*gap*B)+gap,'actual',2/90)
print('Quantile thresholds. 2000 draws, 50 nonpositive; interpolate .025 and actual count. Separate point and sampled signs.')
print('q .025 if first 50 zero then 1950 ones',np.quantile(np.r_[np.zeros(50),np.ones(1950)],.025))
print('Synthetic only. No fitted study outputs or evaluation records used.')
