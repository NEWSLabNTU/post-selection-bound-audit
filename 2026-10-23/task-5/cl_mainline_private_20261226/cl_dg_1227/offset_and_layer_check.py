
import numpy as np
E=dict(N=229.239,A=362.704,W=251.879);H=dict(N=65.743,A=88.489,W=79.693);H15=dict(N=34.832,A=55.728,W=41.428);n=dict(N=922.8,A=471.5,W=922.8)
print('[1] shares and retention (B2 tables B, E)')
for m in 'NAW': print(m,'menu',n[m],'H15/E %.4f H/E %.4f H15/H %.4f'%(H15[m]/E[m],H[m]/E[m],H15[m]/H[m]))
gap=H['N']/E['N']-H['A']/E['A']
for ref in 'NW':
    s=(H[ref]-H15[ref])/E[ref]/np.log2(n[ref]/15); print(' share gained per doubling after 15 draws',ref,round(s,4),' x log2(922.8/471.5)=',round(np.log2(922.8/471.5),3),'->',round(s*np.log2(922.8/471.5),4),'of AutoBot-NDPNet full gap',round(gap,4))
print(' toy: one gain distribution for all, error scale equal, menus of 923 and 471 (one-sided normal gains, 4000 menus)')
r=np.random.default_rng(1228); 
def f(N,m,R=4000): 
    x=r.standard_normal((R,N)); return np.maximum(x[:,:m].max(1),0).mean(),np.maximum(x.max(1),0).mean()
for N in (923,471): a,b=f(N,15); print('  menu',N,'H15 %.3f H %.3f retention %.3f'%(a,b,a/b))
print(' menu order: K1=14,K2=31, 14(N-14) vs 31(N-31):',[(N,14*(N-14),31*(N-31)) for N in (32,40,44,45,46,65)])
print('\n[2] counter-example: rebuild and least association needed')
e=np.array([322,331,322,313,332,322,328,325,326,326]);z=np.array([1.41463975,1.31239577,2.3183354,.66076677,.38225602,2.31785714,-1.06514024,.99756,.2392638,.54516258])
idx=np.array([0,1,2,3,3,4,5,6,6,7,8,9]);cl=np.repeat([0,1,2],4);t=np.array([1133,1071,1043]);W=np.array([.831,.255,1.661])
C=np.array([[100,329,2,2,1,187,65,29,1,92,320,5],[178,1,1,229,46,144,1,75,221,1,5,169],[44,1,319,34,1,1,256,1,1,232,1,152]])
q=np.array([[C[i][cl==j]@z[idx][cl==j]/C[i][cl==j].sum() for j in range(3)] for i in range(3)]);p3=np.array([C[:,cl==j].sum() for j in range(3)])
print(' coarse high-low',np.round(q[2]-q[0],3),'standardised',round(p3@(q[2]-q[0])/3247,3))
def chi(T): 
    x=np.outer(T.sum(1),T.sum(0))/T.sum(); return ((T-x)**2/x).sum(), np.sqrt(((T-x)**2/x).sum()/T.sum()/2)
T10=np.stack([C[:,idx==k].sum(1) for k in range(10)],1); print(' his table: chi2 %.0f on 18 df, Cramer V %.2f'%chi(T10)); print('  shares of each layer that sit in smallest/middle/largest tier:\n',np.round(T10/T10.sum(0),2))
# least chi2 table: minimise sum (T-x)^2/x with margins fixed and tier means fixed (closed form KKT)
x=np.outer(t,e)/3247.; A=[];b=[]
for i in range(3): v=np.zeros((3,10));v[i]=1;A.append(v.ravel());b.append(t[i])
for k in range(10): v=np.zeros((3,10));v[:,k]=1;A.append(v.ravel());b.append(e[k])
off=(e@z-t@W)/3247
for i in range(3): v=np.zeros((3,10));v[i]=z;A.append(v.ravel());b.append(t[i]*(W[i]+off))
A=np.array(A);b=np.array(b,float);D=x.ravel();lam=np.linalg.lstsq(A*D@A.T,b-A@D,rcond=None)[0];T=(D+D*(A.T@lam)).reshape(3,10)
print(' least-association table reproducing the three tier means with zero effect inside every layer: min cell %.1f, chi2 %.0f, V %.2f'%(T.min(),*chi(T))); print(np.round(T/T.sum(0),2)); print('  tier means',np.round(T@z/t,3))
g=(T[2]/t[2]-T[0]/t[0]); print('  change in layer share, largest minus smallest tier (points)',np.round(100*g,1)); print('  99.9% chi2 on 18 df is 42.3')
print('\n[3] are the ten NDPNet layer means of S-N6 told apart from noise? rough SE from the printed bands of S and N6, all windows of the layer')
w=np.array([474,519,499,540,531,575,614,663,624,819]);S=[(.472,1.458),(.153,1.577),(.045,2.919),(-1.528,1.987),(-.863,1.669),(-.447,2.385),(-1.227,1.880),(.096,2.757),(-2.032,.756),(-.988,1.451)]
N6=[(-.004,.013),(.010,.032),(-.010,.051),(-.789,.488),(-.607,.930),(-1.560,.885),(-.359,2.152),(-.005,1.963),(-1.708,.121),(-.805,.859)]
s1=np.array([(b-a)/3.92 for a,b in S]);s2=np.array([(b-a)/3.92 for a,b in N6]);d=z*e/w
for rho,name in ((0,'S and N6 independent'),(.5,'correlation 0.5')):
    se=np.sqrt(s1**2+s2**2-2*rho*s1*s2); mu=(d/se**2).sum()/(1/se**2).sum(); print(' ',name,'Q %.1f on 9 df (5%% point 16.9)'%(((d-mu)/se)**2).sum(),'SE',np.round(se,2))
