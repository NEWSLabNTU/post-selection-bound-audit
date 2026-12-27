"""Pre-run revision replaces a tautological nesting comparison in the unused draft with independently evaluated losses.
Hand examples checking what changes when the same 3 generators span a space.
No optimization software being accepted here. Only synthetic loss and dual arithmetic.
"""
import numpy as np,sys
print(sys.version,np.__version__)
def eq(tag,x,y,tol=1e-10):
    print(tag,'observed',x,'expected',y)
    assert np.allclose(x,y,rtol=0,atol=tol)
def norm(x):return np.linalg.norm(x,axis=-1)
def J(x):return norm(x).mean()
def z(r,eps=0):return r/np.hypot(norm(r),eps)[...,None]
def dot(z,x):return np.sum(z*x,axis=-1).mean()
X=np.array([1.,0.]);u=np.array([-1.,1.]);S=np.array([2.,1.])
rows=[]
for b in (0.,-1.):
    rr=u-b*X;rows.append([J(rr),dot(z(rr),S)])
eq('same displacement: cone/space [loss, optimal slope]',rows,[[np.sqrt(2.),-1/np.sqrt(2.)],[1.,1.]])
t=np.linspace(0,1,101)[:,None]
eq('cone common-step min over t at beta=0',np.min(norm(u-t*S)),np.sqrt(2.))
eq('space optimum at t=1 attained with b=-3',J(u+3*X-S),0)
# 30 planar frames; X1 and X3 are nearly parallel. X2 has its own nonzero support.
r=np.zeros((30,2))
r[:20]=np.tile(np.array([[100.,0.],[-100.,0.],[100.,200.],[-100.,200.]]),(5,1))
r[20:]=[100.,0.]
A=np.zeros((3,30,2))
A[0,:20]=[100.,0.]
A[1,20:]=[0.,100.]
A[2,:20]=[100.,-1e-6]
s=np.zeros_like(r);s[:20]=[100.,100.]
candidate=np.zeros_like(r);opt=s.copy();opt[:,0]=0
eq('signed columns synthesize optimal field',1.e8*(A[0]-A[2]),opt)
eq('S itself is in the span',A[0]+1.e8*(A[0]-A[2]),s)
w=z(r,.001);wo=z(r-opt)
m=np.array([dot(w,x) for x in A]);U=J(r);fake=dot(w,r);RF=J(r-opt)
b0=candidate.copy()
B=J(r-b0);RP=J(r-A[0]*0-A[1]*0-A[2]*0-b0*0)
eq('nonnegative pooled primal/dual agreement',RP,dot(z(r),r))
eq('unrestricted, pooled, original nesting for real optima',RF<=RP<=B,True)
print('signed numerical example U, nominal L, U-L, true RF, max angular norm',U,fake,U-fake,RF,norm(w).max())
print('moments, smooth S, direct S at approximate point, exact S at optimum',m,dot(w,s),dot(z(r),s),dot(wo,s))
eq('a literal abs(column) test plus apparent gap, RF<=RP<=B, direct slope tolerance',
   bool((abs(m)<=1.e-6).all() and 0<=U-fake<.001 and J(r-candidate)<=RP<=B and abs(dot(w,s)-dot(z(r),s))<.001),True)
eq('zero weights attain the pooled nonnegative optimum by the cone test',(np.array([dot(z(r),x) for x in A])<=0).all(),True)
eq('exact unrestricted solution supported by all three exact moments',[dot(wo,x) for x in A],[0,0,0])
eq('exact lower bound and true S slope',[dot(wo,r),dot(wo,s)],[RF,0.])
eq('nominal L fails to lower-bound exact optimum',fake>RF,True)
print('false bound excess',fake-RF)
print('This is a counterexample to using approximate moments alone as exact dual feasibility; not a production solver observation.')
print('RESULT: PASS')