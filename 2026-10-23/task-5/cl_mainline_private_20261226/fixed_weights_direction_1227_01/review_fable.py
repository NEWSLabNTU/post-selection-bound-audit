"""Independent checks of quantitative statements in the completed Fable consultation.
No model execution. Deterministic two-dimensional trajectories with each frame repeated.
"""
import numpy as np,sys
print(sys.version,np.__version__)
norm=lambda x: np.linalg.norm(x,axis=-1)
dot=lambda x,y: np.sum(x*y,axis=-1)
def chk(what,actual,expected):
    print(what,'seen',actual,'expected',expected)
    assert np.allclose(actual,expected,atol=2e-12,rtol=0)
p=np.array([1.,1.])
u=np.tile([2.,0.],(3,1))
s=np.array([[1.6,.8],[1.6,.8],[.4,.8]])
t=s[[2,2,0]]
g=np.broadcast_to(p,u.shape)
# windows 1/2 share one day, 3 another. A fixed menu per scene. No additional signal given the prior.
chk('equal menu distance, own',norm(p-s),np.sqrt(.4))
chk('equal menu distance, donor',norm(p-t),np.sqrt(.4))
chk('both above gate threshold 0',np.min(norm(p)-norm(p-s))>0,True)
chk('signed prior axes reconstruct target',norm(u-p*np.array([2,0])),0)
for tag,x in [('S',s),('T',t),('G',g)]:
    w=u-x
    chk(tag+' stationary on all rays', dot(w,x)/norm(w),0)
vs=(norm(u-t)-norm(u-s)).mean()
vg=(norm(u-g)-norm(u-s)).mean()
aSG=(dot(u-g,s)/norm(u-g)).mean()
chk('S vs T at same gate, speed and prior distance',vs,np.sqrt(.8)/3)
chk('S vs G',vg,np.sqrt(2)-4*np.sqrt(.8)/3)
chk('aim after G',aSG,.4/np.sqrt(2))
# Minimal stationary example. Same displacement for both, both differentiable, distance strictly convex.
v=np.array([np.sqrt(1-.01**2),.01])
x=np.ones((2,1))*np.array([1.,0.])
w=np.array([100*v,-v]);u=w+x
h=dot(w,x)/norm(w);g=dot(u,x)/norm(u);d=norm(u)-norm(w)
omega=norm(u)/(norm(u)+norm(w))
chk('stationarity',h.mean(),0)
chk('exact identity by frame',omega*g+(1-omega)*h,d)
print('E g, E D, E D / E g, E[omega*g], E[(1-omega)*h]',g.mean(),d.mean(),d.mean()/g.mean(),(omega*g).mean(),((1-omega)*h).mean())
chk('D/G far below one half',d.mean()/g.mean()<.011,True)
# Proposed diagnostic example: same realised values but not the same complementarity.
g=np.array([1.,0.]);u=np.array([1.,1.]);s=u*(1-1/np.sqrt(2))
chk('consultant example B: G loss=S loss',norm(u-g),norm(u-s))
chk('gain from adding S on G',norm(u-g)-norm(u-g-s),1-np.sqrt(2-np.sqrt(2)))
chk('combination can reach target if S alone reweighted',norm(u-(2+np.sqrt(2))*s),0)
print('RESULT: PASS')