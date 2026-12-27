"""Illustrate a certificate repair in dyadic arithmetic, not a production solver.
Fixed synthetic witnesses. 5-scene scale 1/256 and 2-scene scale 1/32 with 2000 draws.
All three model seeds identical; each 30-row block encodes two signed columns, remaining slots zero.
"""
from pathlib import Path
import hashlib
from fractions import Fraction as Fq
raw=Path(__file__).with_name('qr_test.py').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='23780f53337d91a6acdcda4526bacc6406bd41c339022c0e04680edb28f2936f'
exec(raw.decode().split('for b in [2.**-5')[0])
def deriv(b,n):
    u,C,wtrue=setup(1.,20,b)
    C=np.tile(C[:30],(n,1,1));u=np.tile(u[:30],(n,1))
    fw,up=fit(u,C,(3,4),w=np.eye(5)[3])
    print('n,b=',n,b,'admissible primal mean exact target 0:',length(u-move(C,wtrue)).mean())
    # Reconstruct direction independently in the original coordinates. No inequality col is nonzero.
    sq=np.sqrt(1/len(u))
    M=(C*sq).transpose(0,2,1).reshape(-1,5)[:,:3]
    r=u-move(C,fw)
    y=(sq*(r/np.sqrt((r*r).sum(1)+.001**2)[:,None])).ravel()
    Q,_=np.linalg.qr(M/np.maximum(np.linalg.norm(M,axis=0),1e-300))
    for t in [0,1]:y-=Q@(Q.T@y)
    y=y.reshape(-1,2)/sq; y=y/max(1.,length(y).max())
    fl,aim=floor_of(u,C,fw,(3,4),v=u)
    print('point: upper, floor, reported aim, independent projection, target 0',up,fl,aim,(u*y).sum()/len(u))
    # Solve two moment equations by one x component in frame 1 and one in 21.
    # Use the dyadic values, not a tolerance on tiny products.
    g,h=([Fq(float(x)) for x in C[:,i,0]] for i in (0,2))
    z=[Fq(float(x)) for x in y[:,0]]
    dot=lambda p,q:sum(a*b for a,b in zip(p,q))/len(u)
    U=[Fq(float(x)) for x in u[:,0]]
    print('original equality constraints (both must vanish)',float(dot(g,z)),float(dot(h,z)),'exactly zero?',dot(g,z)==0,dot(h,z)==0)
    print('amplified violation, projection agree:',float(Fq(float(wtrue[0]))*(dot(g,z)-dot(h,z))),float(dot(U,z)))
    delta=(dot(g,z)-dot(h,z))*len(u)/(g[20]-h[20])
    rest=dot(h,z)*len(u)-delta*h[20]
    z[20]-=delta;z[0]-=rest
    # This test has one active axis; discard the unused y component. Scale to unit ball, using rational comparisons.
    scale=max([Fq(1)]+[abs(a) for a in z])
    cert=[a/scale for a in z]
    print('repaired exact dual (want free moments = 0, norm <=1, objective=0)',dot(g,cert),dot(h,cert),max(map(abs,cert))<=1,dot(U,cert))
    rng=np.random.default_rng(271211)
    d=rng.multinomial(n,np.full(n,1/n),size=2000);uniq,which=np.unique(d,axis=0,return_inverse=True)
    vals=[];sol=[]
    for row in uniq:
        c=np.repeat(row,30);w,p=fit(u,C,(3,4),w=fw,c=c)
        f=floor_of(u,C,w,(3,4),c)
        vals.append([f,p-f]);sol.append(w)
    which=which.ravel();tab=np.asarray(vals)[which];idx=np.argsort(tab[:,0],kind='stable')[:60]
    L=np.quantile(tab[:,0],.025)
    R=min(np.quantile(d@length(u-move(C,w)).reshape(n,30).mean(1)/n,.025) for w in [fw]+[sol[which[i]] for i in idx])
    print('first 60 + 1. want L<=0. observed L,R,max gap,gap>.001',L,R,max(tab[:,1]),int(sum(tab[:,1]>.001)))
    print('fixed exact witness (all support, including every draw) max error',max(length(u-move(C,wtrue))), 'target 0, corrected interval [0,0]')
for b,n in ((1./32,2),(1./256,5)):deriv(b,n)
print('Nonnegative restriction example for the ledger: one free direct G and one nonnegative extra.')
for r in (Fq(0),Fq(1,2),Fq(1)):
    # own G+S, borrowed G+D. On first type u=0, G=S=0, D=1. The true repaired numerator then has independent lower bound 0.
    O=Fq(0);P=Fq(0);borrow=-r/8
    print('borrowed slope',r,'own Z gain, JZ versus borrowed, surplus over better of borrowed and re-opened (expected 0)',O,O-borrow,min(O-P,O-borrow))
print('Only a scalar-block proof of concept. No timing extrapolation.')
