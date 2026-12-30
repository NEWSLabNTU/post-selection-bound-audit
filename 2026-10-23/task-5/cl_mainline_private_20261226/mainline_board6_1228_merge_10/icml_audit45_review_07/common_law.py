"""Common stationary law with iid training samples and no change of target population.
python -B -u common_law.py. One frame repeated 30 times. Controlled analytic probabilities
integrate synthetic outcomes exactly after the training sample. This is not a nominal error rate."""
import math,sys
import numpy as np
print(sys.version,"numpy",np.__version__)
J=201;n=80;m=41
v=np.array([[1.,0.],[-1.,0.],[0.,1.],[0.,-1.],[0.,0.]])
a=np.array([[1.,0.],[0.,.8]])
loss=np.linalg.norm(v[:,None,:]-a[None,:,:],axis=2)
adv=loss[:,1]-loss[:,0]
print('Atom, L(A),L(B),increment A over B',np.c_[v,loss,adv])
def zero(counts):return np.linalg.norm(counts@v,axis=-1) < counts[...,4]
exact=np.array([[58,58,22,22,41],[48,48,32,32,41]])
print('Rows, median=origin strict, predicted advantage',exact,zero(exact),exact@adv/J,'pooled',exact.mean(0)@adv/J)
assert zero(exact).all() and (exact@adv>0).tolist()==[True,False] and exact.mean(0)@adv<0
# all gates pass at threshold 0 because the smallest simulated no-action distance is sqrt(5)
# and the largest action distance is 2.
print('min baseline',np.min(np.linalg.norm(v+[2,2],axis=1)),'max acted',loss.max())
rng=np.random.default_rng(12290208)
print('Seed 12290208. Independent donors in both speed groups and a new independent future from the identical law.')
for weight in [.7,.75,.9]:
    p=np.array([n*weight,n*weight,n*(1-weight),n*(1-weight),m])/J
    print('True X fraction conditional on nonzero',weight,'atom masses',p,'A margin',p@adv,'two-group H for fixed pair',p@adv/2)
    assert p@adv>0
    for group in [2,13]:
        count=100000
        mass=oknum=pos=neg=0
        for k in range(10):
            train=rng.multinomial(J,p,size=(count//10,group))
            ok=zero(train).all(axis=1)
            oknum+=ok.sum()
            # Restrict to cases where all medians are exactly the origin. No approximate medians.
            vals=train[ok]@adv
            localA=(vals>0).mean(1)
            poolA=(vals.sum(1)>0)*1.
            gap=(localA-poolA)*(p@adv)
            pos+=(gap>1.e-12).sum()
            neg+=(gap< -1.e-12).sum()
            mass+=gap.sum()
        print('groups',group,'J',J,'pool',group*J,'replications',count,'all medians certified',oknum,'joint count certified and H>0',pos,'certified and H<0',neg,'mean H among certified',mass/oknum,'MCSE for joint frequency',math.sqrt((pos/count)*(1-pos/count)/count))
print('An explicit synthetic example where a speed-bin gain appears in the absence of residual information added by speed.')
# In each speed stratum one type of menu is dominant. The law depends only on the revealed type,
# not speed given that type. The same Q-vs-C gap applies to all target menus, encoded by a harmless 3rd choice.
pX=np.array([80,80,0,0,41])/201
pY=np.array([0,0,80,80,41])/201
for mix in [(1.,0.),(.8,.2),(.5,.5),(.2,.8)]:
    laws=np.stack([s*pX+(1-s)*pY for s in mix])
    # Q is A for speed group 1 and B for speed group 2. C is B for both.
    val= (laws@adv)[0]/2
    mixed=(laws.mean(0)@adv)/2
    print('X-frequencies by speed',mix,'H',val,'Hmix',mixed,'H_bin-Hmix',val-mixed,'speed incremental info given type',0)
print('Direction-versus-center: one may see positive reassignment gain even for pure location miscalibration.')
# No variance in either group and no difference in shape of the noise about the true group center.
# Local scoring acts as A and B. Both estimated centers m. True offsets are a and b.
direct=np.linalg.norm(a[0]-a[1])
print('If future=action A in group 1, B in group 2, both deterministic then H',direct/2,'Hmix',0.,'H-Hmix',direct/2,'true within-group variation',0.)
print('No dataset counts. No conditional hypothesis test conducted. End.')
