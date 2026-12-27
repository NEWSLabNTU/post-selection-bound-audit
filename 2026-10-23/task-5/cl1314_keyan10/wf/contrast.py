"""Additional first-read estimands only. No data openers or unrestricted exports."""
import numpy as np
from scipy.stats import rankdata
from math import fsum
from .item7 import need,close,rho
ARMS=('C|F0','CG|F0','S|F0','Sdonor|F0','M1','M2','N6-1se')+tuple('N%d|F0'%i for i in range(1,7))
PAIRED=('N6-M1','M2-Ceval','N6-M2','N6-1se-N6','Ceval-Ctrain')

def keep(result):
    if not result.gate['pass']:return None
    f=result.fit
    need(set(f.increments)==set(ARMS) and set(f.totals)==set(ARMS)|{'baseline'})
    rows=[]
    for k in ARMS:
        x=f.increments[k]
        need(x.shape==(5858,) and np.isfinite(x).all())
        need(np.allclose(f.totals[k]-f.baseline,x,atol=1e-9,rtol=0))
        rows.append(x)
    n=f.increments['N6|F0']
    a,b,c=(f.increments[k] for k in ('M1','M2','N6-1se'))
    values=np.column_stack([*rows,n-a,b,n-b,c-n,f.baseline-result.W3])
    need(np.all(np.isfinite(values)))
    return values

def comparison(data,idx):
    # Return aggregate contrasts only, never the vectors.
    keys=ARMS+PAIRED
    result={}
    groups=[((s,),v) for s,v in data.items()]
    if len(data)>=2:groups.append((tuple(data),np.mean(list(data.values()),axis=0)))
    for sig,x in groups:
        need(x.shape==(idx.shape[1],len(keys)) and np.isfinite(x).all())
        out=result[sig]={}
        boot=np.empty((20000,len(keys)))
        for i in range(0,20000,32):
            block=idx[i:i+32]
            count=np.stack([np.bincount(row,minlength=len(x)) for row in block])
            v=boot[i:i+32]=count@x/len(x)
            need(np.allclose(x[block].mean(1),v,atol=1e-9,rtol=0))
        for k,row,values in zip(keys,x.T,boot.T):
            g=out[k]=dict(point=fsum(row)/len(row),ci95=tuple(np.quantile(values,[.025,.975])))
            if len(sig)>1 and k in PAIRED[:2]:
                g['ci9875']=tuple(np.quantile(values,[.00625,.99375]))
                def sign(b):return 1 if b[0]>0 else -1 if b[1]<0 else 0
                g['sign95']=sign(g['ci95'])
                g['level_sensitive']=g['sign95']!=sign(g['ci9875'])
    return result

def conditional(a,b,expected):
    need(a.ids==b.ids and len(a.refs)==len(b.refs)==len(a.rows)==len(b.rows))
    rows=[(*x[1:3],*y[1:3],len(r[2])) for x,y,r in zip(a.refs,b.refs,a.rows) if r[2]]
    n=len(rows)
    need(expected['n']==n)
    if not n:return dict(n=0,partial=None,stratified=None)
    ea,ha,eb,hb,L=np.array(rows).T
    ordinary=rho(ha,hb)
    if ordinary is None:need(expected['rho'] is None)
    else:close(ordinary,expected['rho'],1e-12)
    X=np.column_stack([np.ones(n),rankdata(ea),rankdata(eb),rankdata(L)])
    y=np.column_stack([rankdata(ha),rankdata(hb)])
    residual=y-X@np.linalg.lstsq(X,y,rcond=None)[0]
    u,v=residual.T
    partial=None
    if (u@u)>0 and (v@v)>0 and np.ptp(u) and np.ptp(v):
        partial=float(np.corrcoef(u,v)[0,1])
    e=(ea+eb)/2
    def bins(z,p):
        return np.searchsorted(np.quantile(z,p,method='linear'),z,side='right')
    cells=3*bins(e,[.2,.4,.6,.8])+bins(L,[1/3,2/3])
    insufficient=[];constant=[];valid=[]
    for i in range(15):
        select=cells==i
        size=int(select.sum())
        if size<30:insufficient.append(size)
        else:
            z=rho(ha[select],hb[select])
            if z is None:constant.append(size)
            else:valid.append((size,z))
    used=sum(i for i,_ in valid)
    need(used+sum(constant)+sum(insufficient)==n)
    return dict(n=n,ordinary=ordinary,partial=partial if n>4 else None,
                stratified=fsum(i*v for i,v in valid)/used if used else None,
                used=used,small=(len(insufficient),sum(insufficient)),constant=(len(constant),sum(constant)))

def history(stats,pairs):
    # v0.6 lines 125–134, the historical Y ranges only, no probability score.
    limits=dict(A1=(.93,None),A2=(.85,None),A3=(.85,None),B1=(.75,.90),
                B2=(.10,.35),B3=(.40,.65),B4=(None,.15),B5=(.40,.65),B6=(.05,.35),C1=(.40,None))
    values={k:{} for k in limits}
    for s,row in stats.items():
        for k,label in zip(('A1','A2','A3'),('R2','R2_above_09','holdout_R2')):
            values[k][s]=row.get(label,{}).get('mean')
    for key,both in pairs.items():
        if both is None:continue
        f,t=both
        a=values['B1'][key]=f['T1']['replaceable']['rho']
        b=values['B2'][key]=f['T2']['mean']
        values['C1'][key]=None if None in (a,b) else a-b
        values['B4'][key]=t['T3']['same']/f['replaceable'] if f['replaceable'] else None
        for direction in (key,key[::-1]):
            values['B3'][direction]=f['T3'][direction]['ratio']
            values['B5'][direction]=f['T4'][direction]['ratio']
        for name in ('r_out','r_in'):values['B6'][key,name]=t['T1'][name][0]['point']
    def grade(vals,lo,hi):
        if not vals or None in vals.values():return None
        return all((lo is None or v>=lo) and (hi is None or v<=hi) for v in vals.values())
    status={k:grade(v,*limits[k]) for k,v in values.items()}
    return values,status,sum(x is True for x in status.values())
