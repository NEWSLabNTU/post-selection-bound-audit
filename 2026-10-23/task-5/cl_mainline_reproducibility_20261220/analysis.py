"""Aggregate-only reproduction, no event rows, labels, GPU or network."""
from pathlib import Path
import sys, json, itertools, math, hashlib
import numpy as np
from scipy.linalg import eigh
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'cl_mainline_precision_20261220'))
import moments as old
n=5858
sid=old.seeds
def rd(name, decode=json.loads):
    f=(root/name).read_bytes()
    print("AGG",hashlib.sha256(f).hexdigest(),name)
    return decode(f.decode("utf-8-sig"))
def eq(a,b,atol=1.e-8):
    np.testing.assert_allclose(a,b,rtol=0,atol=atol)
def out(k,*values):
    print(k,*(f'{x:.8f}' for x in values))
def four(s):
    # s = 3 seed norms and norm of their average in one common inner product
    a=s[:3]
    ss=a@a
    rr=(9*s[3]**2-ss)/(a.sum()**2-ss)
    return math.sqrt(ss)/3,rr,3*s[3]**2/ss,(9*s[3]**2-ss)/(2*ss)
def record(label,mu,s,pr=True):
    eq(mu[:3].mean(),mu[-1])
    si,r,fr,tr=four(s)
    out(label+' mu,joint',*mu)
    out('  norm06/7/8/joint, uncorrelated, rw, retained, meanCross/meanWithin, joint/norm, joint/ind',*s,si,r,fr,tr,mu[-1]/s[-1],mu[-1]/si)
    if pr:
        for i,j,k in [(0,1,2),(0,2,1),(1,2,0)]:
            # Bounds use only the four norms, not the other arms
            tl=max(abs(s[i]-s[j]),abs(3*s[-1]-s[k]))
            th=min(s[i]+s[j],3*s[-1]+s[k])
            assert tl<=th+1.e-8
            out('  pairwise feasible '+str(i+6)+str(j+6),*[(t*t-s[i]**2-s[j]**2)/(2*s[i]*s[j]) for t in (tl,th)])
    return si,r
def estimands(label,x,ss):
    # rows 06,07,08,pooled and columns X,Y,d
    eq(x[:,0]-x[:,1],x[:,2])
    print('===',label)
    for j,key in enumerate(('X','Y','d')):
        record(key,x[:,j],ss[:,j],j==2)
    v,w,d=(ss**2).T
    cov=(v+w-d)/2
    out('  within r(X,Y) & pooled',*(cov/np.sqrt(v*w)))
    mats=np.array([[[a,c],[c,b]] for a,b,c in zip(v,w,cov)])
    A=mats[:3].mean(0)
    B=mats[3]
    C=(3*B-A)/2
    out('  Axx,Axy,Ayy; Cxx,Cxy,Cyy',A[0,0],A[0,1],A[1,1],C[0,0],C[0,1],C[1,1])
    assert np.linalg.eigvalsh(A-B).min()>-1.e-8
    for key,q in [('level(.5,.5)',np.array([.5,.5])),('contrast(1,-1)',np.array([1.,-1.]))]:
        out('  '+key+' A B C C/A B/A',q@A@q,q@B@q,q@C@q,q@C@q/(q@A@q),q@B@q/(q@A@q))
    eig,vec=eigh(B,A)
    out('  generalized B/A min max, directions X+lambda*Y',*eig,*(vec[1]/vec[0]))
    # RMS difference between two seeds, average across three unordered pairs
    out('  centered RMS(j-k)/RMS(j) X,Y,d',*np.sqrt(3*(1-3*ss[3]**2/(ss[:3]**2).sum(0))))
def normrow(data):
    v,l,h=np.array(data).T
    return v,(h-l)/3.92
def parts(label,W,L,s):
    out(label+' signed mean / L',*(W/L))
    out('  floor, unstratified sd/sqrt(n)',*np.sqrt((L**2-W**2)/n))
    out('  fraction 4PN/(n*s^2)',*((L**2-W**2)/n/(s**2)))
    out('  sd/L',*(s*np.sqrt(n)/L))
def main():
    inp=old.read()
    r=rd('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
    p=rd('cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt',lambda x:json.loads(x.splitlines()[-1]))
    u=rd('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed')
    w=rd('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt',lambda x:json.loads(x.splitlines()[2].split(' ',3)[3]))
    D=[p['seeds'][str(i)] for i in sid]+[p['pool']]
    print('===== WOMD. ALL norm calculations are normal-equivalent width proxies unless otherwise marked')
    a=[]
    for cc,name in enumerate(['X','Ad']):
        g=[t['A']['contribution'][cc] for t in D]
        mu,s=normrow([[v['point'],*v['A95']] for v in g])
        a.append((mu,s))
        record('AB '+name,mu,s)
    z=inp[0][2]
    x,y,hs,hn,pp,q,ci,ca,act,top,xg,dg,da,toff,cut,M,Mg=z.T
    L=pp+q+ci+ca
    W=x-y
    eq(W,pp+q-ci-ca)
    eq(da,a[1][0][:3])
    eq(x,a[0][0][:3])
    sa=a[1][1];xa=a[0][1]
    parts('AB Ad',da,L-toff,sa[:3])
    for key in ['A','G']:
        sizes=np.array([e[key]['support'] for e in D[:3]])
        union=D[3][key]['support']
        # no assumption of independent gates
        setsize=4972
        kmin=max(0,sizes.sum()-2*union)
        kmax=min(min(sizes),(sizes.sum()-union)//2)
        out('  support '+key+' sizes,union,all min,max, mean pair agreement min,max conditional on replaceability',*sizes,union,kmin,kmax,*[1-2*(union-j)/3/setsize for j in (kmin,kmax)])
    off=W-da
    plus,minus=(toff+off)/2,(toff-off)/2
    assert min(min(plus),min(minus))>=-1.e-8
    out('AB O means',*off)
    out('AB T_off',*toff)
    out('AB O +',*plus)
    out('AB O -',*minus)
    # iid empirical draws of n, exact identities conditional on full data.
    # Ad and O have disjoint supports. For each sign, sum squares <= sum^2.
    vmin=toff**2/((4972-act)/n)
    vmax=n*(plus**2+minus**2)
    elev=(da**2-W**2)/n
    lo=np.sqrt(sa[:3]**2+elev+vmin/n)
    hi=np.sqrt(sa[:3]**2+elev+vmax/n)
    out('AB implied full d proxy lo',*lo)
    out('AB implied full d proxy hi',*hi)
    full=r['endpoints']
    sfull=np.array([(full[t]['A95'][1]-full[t]['A95'][0])/3.92 for t in ['W1','W4','W2']])
    sh=sfull[2]
    mind,maxd=np.linalg.norm(lo)/3,np.linalg.norm(hi)/3
    out('AB joint d width-proxy; RSS floor/max; z-ind min,max; mixed z; DA fraction W; LA fraction L',sh,mind,maxd,W.mean()/maxd,W.mean()/mind,W.mean()/four(sa)[0],da.mean()/W.mean(),1-toff.mean()/L.mean())
    out('AB minimum multiplier sA to reach z-ind=1.96',np.sqrt((9*(W.mean()/1.96)**2-(elev+vmin/n).sum())/(sa[:3]@sa[:3])))
    # for fixed proxy for pooled full difference, compute range of weighted correlation.
    # fractional quadratic extremized by monotonicity when positive; endpoints checked below.
    out('AB r(effective) for full d if Ad proxy exact and joint d proxy exact at extrema',four(np.r_[lo,sh])[1],four(np.r_[hi,sh])[1])
    out('AB mixed uncertainty near zero: norm required aggregate covariance<=0, max norm if it holds',3*sh,np.linalg.norm(hi))
    out('AB average M_S and minimum M_N needed to certify advantage, L_N, ratio',M.mean(),M.mean()*y.mean()/x.mean(),(y+2*hn).mean(),x.mean()*(y+2*hn).mean()/(y.mean()*M.mean()))
    out('AB by seed M_S',*M)
    out('AB by seed M_N threshold',*(M*y/x))
    out('AB by seed M_N known lower',*(y+2*hn))
    out('AB for X,Y,d pooled width, approx within pooled r_XY',*sfull,(sfull[0]**2+sfull[1]**2-sh**2)/(2*sfull[0]*sfull[1]))
    wf=[]
    for nm in ['W1','W4','W2']:
        wf.append(normrow([row[5:8] for row in w['core'] if row[4]==nm]))
        assert [row[3] for row in w['core'] if row[4]==nm]==[[i] for i in sid]+[sid]
    wfmu,wfse=np.array(wf).transpose(1,2,0)
    estimands('WF width-equivalent',wfmu,wfse)
    wfL=inp[1][2][:,4:8].sum(1)
    parts('WF d',wfmu[:3,2],wfL,wfse[:3,2])
    fulls=[]
    for key,m,l,s in [('AB',W.mean(),L.mean(),sh),('WF',wfmu[-1,2],wfL.mean(),wfse[-1,2]),('AB Ad',da.mean(),(L-toff).mean(),sa[-1])]:
        out('full denom '+key+' W L proxy Q b z proxy-scale',m,l,s,.5*(1+m/l),m/l,m/s,s*np.sqrt(n)/l)
        fulls.append(np.array([m/l,m/s,s*np.sqrt(n)/l]))
    out('AB/WF b,z,proxy-scale',*(fulls[0]/fulls[1]))
    # actual moment norms; contrast centered across all days via last cluster component
    co=u['tables']
    arr=[[co[arm][str(i)] for arm in ('S-C-med','N6-C-med','S-N6')] for i in sid+['average']]
    assert len({x['day']['index_sha256'] for row in arr for x in row})==1
    assert all(x['day']['n_days']==243 and x['day']['usable'] for row in arr for x in row)
    def mat(f):return np.array([[f(node) for node in row] for row in arr])
    m=mat(lambda a:a['point'])
    for key,fn in [('stratified day SE',lambda a:a['day']['se']),*[(lab,lambda a,i=i:np.sqrt(a['cluster']['components'][i])) for i,lab in enumerate(('vehicle sums','date sums','globally centered day'))]]:
        estimands('AB heldout '+key,m,mat(fn))
    out('heldout day d: empirical SD, E Z^2',math.sqrt(mat(lambda a:a['cluster']['components'][2])[3,2]*242),mat(lambda a:a['cluster']['components'][2])[3,2]*242+m[3,2]**2)
    print('=== SIGN AND TRANSFER WITNESSES')
    witness(W.mean(),L.mean())
    print('=== OK')
def witness(mu,l):
    # exchangeable 3-arm contrast vectors. For each R, equal-prob global sign.
    # sign is unanimously equal w.p. t, otherwise one uniformly random dissenter
    # same R mixture, identical one-coordinate marginals & entire Gram.
    saved=[]
    for j,t in enumerate(((.8,0),(0,.8))):
        fun=[]
        for r,v,tt in zip((1.,3.),(.9,.1),t):
            for sg in (-1,1):
                for odd in (-1,0,1,2):
                    signs=np.ones(3)*sg
                    if odd>=0:signs[odd]*=-1
                    prob=.5*v*(tt if odd<0 else (1-tt)/3)
                    fun.append((prob,mu+r*(l/1.2)*signs))
        p=np.array([k[0] for k in fun]);d=np.stack([k[1] for k in fun]);eq(p.sum(),1)
        m=p@d;eq(m,np.ones(3)*mu);eq(p@np.abs(d),np.ones(3)*l)
        V=(d-m).T@((d-m)*p[:,None])
        eq(V/np.diag(V),.2+.8*np.eye(3))
        expected=lambda x:p@x
        tx=expected(-d[:,1]*(d[:,0]<0))
        agree=expected(d[:,0]*d[:,1]>0)
        allsame=expected((d.min(1)*d.max(1))>0)
        z=d.mean(1)
        out('sign '+str(j)+' W L cov diag/offdiag, agreement all,pair, -E[d2 1(d1<0)], EabsZ, E(minus part Z)',*([m[0],l,V[0,0],V[0,1],allsame,agree,tx,expected(abs(z)),expected(np.maximum(-z,0))]))
        saved.append((V,sorted((round(dd,6),round(p@np.isclose(d[:,0],dd),6)) for dd in set(d[:,0]))))
    eq(saved[0][0],saved[1][0]);assert saved[0][1]==saved[1][1]
if __name__=='__main__':main()
