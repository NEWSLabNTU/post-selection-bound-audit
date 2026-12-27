"""No study data: compress by the same farthest-first metric on simulated planar trajectories."""
import numpy as np,sys
print('Numpy',np.__version__,sys.version.split()[0],'seed 12272026. No study data')
rng=np.random.default_rng(12272026)
def norm(A):return np.linalg.norm(A,axis=-1).mean(axis=-1)
def greedy(A):
 d=norm(A)
 lst=[0]
 while len(lst)<min(8,len(A)):
    d[lst]=-1
    j=int(d.argmax())
    lst.append(j)
    d=np.minimum(d,norm(A-A[j]))
 return sorted(lst[1:])
def witness(g):
 # chosen to have deterministic output order; p=0.4, threshold nonnegative.
 A=np.zeros((10,30,2)); A[1,:,0]=1.5;A[2,:,0]=-1.5
 A[3:8,:,1]=np.array([2,4,6,8,10])[:,None]
 A[8,:,0]=.4;A[9,:,0]=-.4
 u=np.zeros((30,2));u[:,0]=1.
 p=u*.4
 acts=greedy(A)
 print('selected swaps observed',acts,'expected',[1,2,3,4,5,6,7])
 assert acts==list(range(1,8))
 H=norm(u)-norm(u-A)
 Hm=norm(u)-norm(-u-A)
 score=norm(p)-norm(p-A)
 for name,ix,expected in [('full',np.arange(1,10),[.5,.5,.2,.4]),('rep',np.array(acts),[.5,.5,0.,0.])]:
    k=ix[score[ix].argmax()]
    vals=[max(0,H[ix].max()),max(0,Hm[ix].max()),max(0,(.75*H[ix]+.25*Hm[ix]).max()),H[k] if score[k]>g else 0.]
    print(name,'H+, H-, weak, real-policy synthetic gain observed',vals,'expected',expected)
    assert np.max(np.abs(np.subtract(vals,expected)))<1e-10
 print('limiting example: actual residual sign not provided to decision rule.')
witness(.1)
bad=np.zeros(7);count=np.zeros(4,dtype=int)
for j in range(3000):
 n=rng.integers(1,25)
 A=rng.normal(size=(n+1,30,2))
 A[0]=0.
 if j%6==0:A[-1]=A[1]
 if j%7==0:A[1]=0.
 ix=greedy(A)
 u=rng.normal(size=(30,2));p=rng.normal(size=(30,2))*3
 g=rng.uniform(-.1,.2)
 sig=norm(p)-norm(A-p); G=norm(u)-norm(A-u)
 full=1+sig[1:].argmax();sub=ix[np.argmax(sig[ix])]
 m=sig[full]>g; mr=sig[sub]>g
 price=norm(A[ix]-A[full]).min()
 e=G[full]*m-G[sub]*mr
 P1=G[full] if m and not mr else 0.
 P2=G[full]-G[sub] if m and mr else 0.
 rho=norm(A[:,None,:,:]-A[[0]+ix][None,:,:,:]).min(axis=1).max()
 H=G.max()-G[[0]+ix].max()
 bad=np.maximum(bad,[sig[sub]-sig[full],sig[full]-sig[sub]-price,int(mr and not m),int(full in ix and sub!=full),abs(e-P1-P2),(sig[full]-g-price) if m and not mr else 0.,H-rho])
 count[int(m)+int(mr)+int(mr and full!=sub)]+=1
print('synthetic counts neither, closed-by-restriction, unchanged-open, changed-open',count)
print('observed max excess; score monotone, score radius, no extra open, tie, sum, gate margin, H-radius',bad,'expected at most 1e-10')
assert max(bad)<1e-10
print('RESULT: PASS')
