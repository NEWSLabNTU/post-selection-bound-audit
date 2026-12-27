"""Final internal paper projection from authorized aggregate outputs only (mm).
No files, scene data, scores, fitting, gates or graph of its own. One table per line.
"""
from math import isfinite,fsum
SEEDS=(20261006,20261007,20261008)
LINES={'ARM':('AutoBot','WOMD'),'Q6':('AutoBot','nuPlan'),
       'WF36':('Wayformer','WOMD'),'WF-plan':('Wayformer','nuPlan'),
       'MTR-F':('MTR','WOMD'),'MTR-plan':('MTR','nuPlan'),
       'NDPNet':('NDPNet','WOMD'),'DenseTNT':('DenseTNT','WOMD')}
HEAD=('model','dataset','member','W2_mm','net_improve_mm','net_avoid_mm',
      'h_S_mm','h_N_mm','p_mm','q_mm','cost_improve_mm','cost_avoid_mm','R_mm')

def require(ok):
    if not ok:raise ValueError('aggregate mismatch')
def close(x,y):
    require(type(x) in (int,float) and isfinite(x) and abs(x-y)<=1.e-9)
def project(line,side,core):
    """core is the original unrounded W2 by member tuple. Never replace its point or interval."""
    name=LINES[line]
    keys=list(core)
    passing=tuple(key[0] for key in keys if len(key)==1)
    require(passing==tuple(s for s in SEEDS if s in passing))
    combine=len(passing)>=(3 if line in ('ARM','Q6','WF-plan','MTR-plan') else 2)
    require(keys==[(s,) for s in passing]+([passing] if combine else []))
    if side is not None:
        main=side['W2_side_mm']
        app=side['gain_appendix_mm']
        require(len(main)==len(app)==len(keys))
    rows=[]
    for i,k in enumerate(keys):
        d=core[k];close(d,d)
        if side is None:
            v=(None,)*9
        else:
            m,a=main[i],app[i]
            require(len(m)==6 and len(a)==10)
            for r in (m,a):require(r[0]==line and tuple(r[1])==k and r[2]=='mm')
            close(m[3],d)
            v=tuple(m[4:])+tuple(a[3:])
            if any(x is None for x in v):
                require(all(x is None for x in v))
            else:
                require(all(type(x) in (float,int) and isfinite(x) for x in v))
                improve,avoid,hs,hn,p,q,c1,c2,r=v
                require(min(hs,hn,p,q)>=0 and min(c1,c2)>=-1e-9)
                for x,y in ((improve+avoid,d),(avoid,hn-hs),(p-improve,c1),
                            (q-avoid,c2),(r,d-hn),(r,improve-hs)):close(x,y)
        rows.append(name+('mean' if len(k)>1 else str(k[0]),d)+v)
    if combine:
        for col in range(3,len(HEAD)):
            vals=[r[col] for r in rows[:-1]]
            if None in vals:require(rows[-1][col] is None)
            else:close(rows[-1][col],fsum(vals)/len(vals))
    return tuple(rows)

def from_side(line,side):
    # CL1321 arm, WF, Q6 and future joins have already checked original points.
    return project(line,side,{tuple(r[1]):r[3] for r in side['W2_side_mm']})

def existing(line,approved):
    key={'Q6':'gain21_tables','WF36':'gain21_tables','MTR-plan':'gain23','ARM':None}[line]
    return from_side(line,approved if key is None else approved[key])

class T1Receiver:
    """Sixth argument from Dense link18.read or NDPNet PaperSummary.side21.
    Put original table first. Keep output in the same authorized domain.
    """
    def __init__(self,pin,model,primary):
        require(model in ('DenseTNT','NDPNet') and callable(primary))
        self.pin,self.model,self.primary=pin,model,primary
        self.used=False
        self.side=None
    def __call__(self,scope,pin,model,passing,rows,side):
        require(not self.used and (scope,pin,model)==('T1',self.pin,self.model))
        self.used=True
        require(self.primary(scope,pin,model,passing,rows) is True)
        w=[(tuple(r[5]),r[8]) for r in rows if r[7]=='W2']
        require(all(r[0]==model and r[2:4]==('F0-29','mm') for r in rows))
        require(len(dict(w))==len(w) and tuple(k[0] for k,v in w if len(k)==1)==tuple(passing))
        self.side=project(model,side,dict(w))
        return True
    def ndp(self,sink):
        require(self.model==sink.model=='NDPNet')
        return self('T1',sink.pin,sink.model,sink.table.passing,sink.rows,getattr(sink,'side21',None))

def tsv(rows):
    def display(x):return '' if x is None else str(x)
    return '\n'.join('\t'.join(map(display,r)) for r in (HEAD,*rows))+'\n'
