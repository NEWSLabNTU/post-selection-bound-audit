"""Fixed-weight support, signed missing-donor accounting and paired changes.
The only inputs are already fitted synthetic in-memory records and the caller's draw IDs.
"""
from fractions import Fraction as Q
from types import SimpleNamespace as NS
import numpy as np
import paired_h as paired
from training_j import groups,require

def number(v):
    require(np.isfinite(v) and v>=0,'loss')
    return Q(float(v))

def contrasts(loss):
    b,v,w,j,k,s,g=map(lambda a:number(loss[a]),('B','V','W','J','joint','S','CG'))
    return dict(A=b-v,E=j-k,C=b-s,D=j-v,G=b-j,H=w-v,X=s-j,Kcg=g-k,Ks=s-k,CgV=g-v)

def identities(t):
    require(t['C']==t['G']+t['E']-t['Ks'] and t['D']==t['A']-t['G'] and
            t['X']==t['G']-t['C'],'signed-19')

def row_terms(item):
    r=item.row
    L=item.loss
    a=contrasts(L)
    identities(a)
    fine=contrasts({**L,**{k:L['fine_'+k] for k in ('B','V','J','joint','W')}})
    identities(fine)
    for name in ('A','E','C'):
        a[name+'3']=fine[name]
        a['change_'+name]=fine[name]-a[name]
    j,v,w,w1,w2,w3,f=[number(L[k]) for k in ('J','V','W','W1','W2','W3','F')]
    require(item.donor>=-1,'donor-index')
    has=item.donor>=0
    if not has:
        require(not r.D.any() and not r.T.any() and not item.donor_gate and not item.t_gate
                and w1==w2,'missing-donor')
    elif item.same:
        require(r.s.tobytes()==r.T.tobytes() and w2==v,'same-menu')
    h=dict(total=w-v,weight=has*(w-w1),rule=has*(w1-w2),menu=has*(w2-v),
           absent=(not has)*(w-v),alt=has*(w-w3),back=has*(w3-v),whole1=w1-v,
           whole2=w2-v,swap=has*(w2-f),own=has*(f-v),missing=int(not has),
           different=int(has and not item.same))
    require(h['total']==h['weight']+h['rule']+h['menu']+h['absent']
            ==h['alt']+h['back']+h['absent'],'paths')
    require(h['menu']==h['swap']+h['own'] and j-v==j-f+f-v,'student-paths')
    off=not (r.cg or r.nh)
    for cut,use in [('off',off),('on',not off)]:
        for k,x in h.items():a[cut+'_'+k]=int(use)*x
    zero=number(np.hypot(*r.u.T).mean())
    a.update(O=off*(zero-v),borrow=off*(zero-w),fv=f-v,refit=j-f)
    require(a['H']==a['off_total']+a['on_total'] and a['off_total']==a['O']-a['borrow'],'cuts')
    residual=r.alpha*(r.s-item.student)
    a['rho2']=number((residual**2).sum(axis=1).mean())
    a['distance']=number(np.hypot(*residual.T).mean())
    a['student_mse']=number(item.errors[5])
    a['zero_mse']=number(item.errors[4])
    return {k:float(v) for k,v in a.items()}

def interval(draws):
    require(len(draws)==paired.N,'band-count')
    if any(x is None for x in draws):return None
    return (paired.q025(draws),-paired.q025([-x for x in draws]))

def ratio(row):
    if row is None or row['rho2']==0:return None
    return row['fv']/np.sqrt(row['rho2'])

def average(names,matrix,count):
    n=int(count.sum())
    if not n:return None
    return dict(zip(names,(count@matrix)/n))

def series(cell,out,ids):
    """Three paired predictions, one scene weight. Do not drop undefined draws."""
    paired.schedule_ok(ids,len(cell.keys))
    require(len(out.held)==3 and all(len(g)==len(cell.live) for g in out.held),'shape')
    rows=[]
    for i,triplet in enumerate(zip(*out.held)):
        require(all(it.row.scene==cell.keys[cell.live[i]] and it.row.seed==j and
                    it.row.speed==triplet[0].row.speed for j,it in enumerate(triplet)),'alignment')
        row=[row_terms(it) for it in triplet]
        if i==0:names=tuple(row[0])
        rows.append(np.mean([[v[k] for k in names] for v in row],axis=0))
    matrix=np.stack(rows)
    require(np.isfinite(matrix).all(),'finite')
    speed=np.array([it.row.speed for it in out.held[0]])
    g=groups(speed,3)
    subset=[names.index(k) for k in ('A','E','C')]
    overall=[]
    cuts=[[] for _ in range(3)]
    for step in range(-1,len(ids)):
        count=(np.ones(len(cell.live),dtype=np.int64) if step<0 else
               np.bincount(ids[step],minlength=len(cell.keys))[list(cell.live)])
        overall.append(average(names,matrix,count))
        for j in range(3):
            cuts[j].append(average(('A','E','C'),matrix[:,subset],count*(g==j)))
    def finish(items,keys):
        return NS(point=items[0],draws=items[1:],undefined=sum(x is None for x in items[1:]),
                  bands={k:interval([None if x is None else x[k] for x in items[1:]]) for k in keys})
    report=finish(overall,names)
    report.speed=tuple((int((g==j).sum()),finish(items,('A','E','C'))) for j,items in enumerate(cuts))
    rho=list(map(ratio,overall))
    report.rho=NS(point=rho[0],undefined=rho[1:].count(None),band=interval(rho[1:]))
    report.unresolved=out.unresolved
    return report

def small(O,borrow,off_total,two_off):
    recovered=O-two_off
    a=min(two_off,off_total)
    b=O-max(recovered,borrow)
    return a,b

def separate_lower(two_left,off_total):
    require(len(two_left)==len(off_total)==paired.N,'band-count')
    if any(x is None for x in two_left) or any(x is None for x in off_total):return None
    return min(paired.q025(two_left),paired.q025(off_total)),sum(
        a>0 and b>0 for a,b in zip(two_left,off_total))
