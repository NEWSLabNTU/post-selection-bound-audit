"""Analytic reduction of a five-fold construction. Repeated frames and seeds, no target access.
Synthetic data resample with exact, unpenalized minimizers. A differs by fitted fold only."""
import numpy as np
def wstar(q):
    l=np.ones_like(q,dtype=float);r=l/.6
    for _ in range(60):
        w=.5*(l+r)
        grad=q*.6*(.6*w-1)/np.hypot(.6*w-1,.1)+(1-q)*(w-1)/np.hypot(w-1,.1)
        l=np.where(grad<0,w,l);r=np.where(grad<0,r,w)
    return (l+r)*.5
def L(w,q,target=.2):
    return (q*np.hypot(.6*w-1,.1)+(1-q)*np.hypot(w-1,.1)+target)/3
v=.1/3+(2/3)*np.hypot((1/.98-1),.1)
w0=wstar(2/3);base2=2*np.hypot((1/.98-1),.1)
b=L(w0,.6,base2);b1=L(wstar(.6),.6);b5=.1
print('training first coefficient',w0,'hindsight common',wstar(.6))
print('B,V,B1,B5',b,v,b1,b5)
print('gain/common/perfold expected rounded .06042,.05445,-.00137')
print('observed',b-v,b1-v,b5-v,'decomposition',b-b1,b1-b5,b5-v,'identity error',b-v-((b-b1)+(b1-b5)+(b5-v)))
print('direct can exactly mimic S at each fold by coefficients',1/.6,1.)
print('expected class order, observed',b>=b1>=b5)
# 2 speeds x 5 folds x 325 scenes, with all 3 seeds and 10 copies of each frame per seed.
r=np.random.default_rng(2727)
m=r.multinomial(3250,[.30,.20,.30,.20],size=2000).reshape(-1,2,2)
p=m[:,:,0]/m.sum(2)
tot=m.sum(2)/3250
a=np.array([1,1/.6])
def dif(w,other=.2):
    return np.sum(tot[None,:,:]*L(np.array(w).reshape(-1,1,2),p[None,:,:],other),axis=-1)-v
g=dif([w0,w0],base2);h=dif([0.,0.],base2)
C=dif([wstar(.6),wstar(.6)])
R=np.concatenate([C,dif(wstar(p)),g,h])
lo=np.quantile(R,.025,axis=-1)
print('list size target 2003 observed',len(lo),'alpha lower',lo[-2],'minimum of listed lower ends',lo.min())
print('ADDITIONAL identity: Q .025 of per-draw infimum',np.quantile(R.min(0),.025),'expected < or = listed lower',lo.min())
print('upper bound lower on supplied numbers via remainder at common optimum')
z=np.array([.6,1]);delta=1-z*wstar(.6)
h0=np.hypot(delta,.1)
proj=np.array([.6,.4])@(delta/h0)/3
h2=(1/.98-1)
bound=np.array([.6,.4])@(np.minimum(delta**2/(2*h0),2*abs(delta)))/3+2/3*min(h2*h2/.2,2*abs(h2))
print('g - remainder bound <= B1-V <= g',proj-bound,b1-v,proj)
print('PASS: analytic instance evaluated')