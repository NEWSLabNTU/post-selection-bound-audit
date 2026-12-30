"""Incremental checks; no CLI inputs, model calls or old example imports."""
from pathlib import Path
from dataclasses import asdict
from copy import deepcopy
import json,hashlib,sys
D=Path(__file__).resolve().parent
O=D.parent/'range_a04_28d'
sys.path[:0]=[str(D),str(O)]
import history_d1 as new
import summary_d1 as report
import history28d as old
import summary28d as prior
from cases_d1 import sample
DIST=('nearest_last','nearest_min')
W=((None,1.),(12.,1.),(None,None),(5.,5.),(None,None),(20.,10.))
N=((5.,0.),(5.,0.),(0.,0.),(5.,5.),(None,None),(20.,10.))
CELLS=[('WOMD',k) for k in ('AutoBot','Wayformer','NDPNet','DenseTNT','MTR')]
CELLS+=[('nuPlan_dev',k) for k in ('AutoBot','Wayformer','MTR')]
def ck(name,x,y):
    print(name,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def enc(x):return json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
def sha(x):return hashlib.sha256(x).hexdigest()
def same_numbers(xs,ys):
    if len(xs)!=len(ys):return False
    return all(x is None if y is None else type(x) in (float,int) and abs(x-y)<=1.e-9 for x,y in zip(xs,ys))
def scrub(tree,allow):
    # The paths are enumerated, never a recursive deletion by matching a key.
    z=deepcopy(tree)
    if allow:
        branches=[z[k] for k in ('all','all_eligible','near','near_eligible')]
        branches+=[g[k] for g in z['by_womd_count'] for k in ('all','eligible')]
        for branch in branches:
            for col in DIST:branch['metrics'].pop(col)
    return enc(z)
def sig(b):
    return enc([[asdict(a) for a in items] for items in ((b[0],),b[1],b[2])])
def one(domain,model):
    name=domain+' '+model
    w=domain=='WOMD'
    before=sample(old,domain,model);after=sample(new,domain,model)
    snap=sig(before)
    ck(name+' same object inputs',snap==sig(after),True)
    expect=W if w else N
    got=tuple(tuple(r[0][5:7]) for r in new.rows(*after))
    ck(name+' hand pairs (matched,total)',(sum(a==b for a,b in zip(got,expect)),len(got)),(6,6))
    ck(name+' separates all fixed vs paired cases',got==(N if w else W),False)
    x=prior.aggregate(*before);y=report.aggregate(*after)
    ck(name+' immutable fixtures',sig(before)==sig(after)==snap,True)
    z=json.loads(y)
    meta=z.pop('distance_definition')
    ck(name+' definition',meta,{'unit':'m','cross_dataset_comparable':False,
       'nearest_last':'paired_centres_anchor_only' if w else 'object_last_valid_to_fixed_origin',
       'nearest_min':'paired_centres_history_including_anchor' if w else 'object_valid_to_fixed_origin'})
    a=scrub(json.loads(x),w);b=scrub(z,w)
    ck(name+' exact retained canonical bytes',b==a,True)
    ck(name+' retained sha',sha(b),sha(a))
    if not w:ck(name+' dev exact incl both distances',enc(z)==x,True)
    if w and model=='AutoBot':
        backfill=list(got);backfill[0]=(5.,got[0][1])
        ck('1.backfill A last fits hand table',tuple(backfill)==W,False)
        omitted=list(got);omitted[1]=(None,got[1][1])
        ck('1.ignore B anchor replacement fits',tuple(omitted)==W,False)
        gap=list(got);gap[2]=(got[2][0],0.)
        ck('1.use ego gap fits',tuple(gap)==W,False)
        ends=list(got);ends[3]=(got[3][0],6.)
        ck('1.exclude anchor from D historical minimum fits',tuple(ends)==W,False)
        swapped=deepcopy(z);swapped['all']['metrics']['speed']['valid']-=1
        ck('2.changed speed survives comparator',scrub(swapped,w)==a,False)
    if not w and model=='AutoBot':
        swapped=deepcopy(z);swapped['all']['metrics']['nearest_last']['valid']-=1
        ck('2.changed dev distance survives comparator',scrub(swapped,w)==a,False)
    return z
def supports(z):
    ck('2.total',z['all']['n'],6)
    last,hist=[z['all']['metrics'][key] for key in DIST]
    for col,m,n,counts,q in [
        ('last',last,3,[0,1,1,3],[5.,5.14,5.7,8.5,12.,16.,19.2,19.84,20.]),
        ('history',hist,4,[2,3,4,4],[1.,1.,1.,1.,3.,6.25,9.25,9.85,10.])]:
        ck('2.'+col+' support',(m['valid'],m['missing']),(n,6-n))
        ck('2.'+col+' <= thresholds',m['threshold_n'],counts)
        ck('2.'+col+' fractions',m['threshold_share'],[a/n for a in counts])
        ck('2.'+col+' quantile match',same_numbers(m['q'],q),True)
        print('2.'+col+' quantiles observed',m['q'],'expected',q)
    ck('2.near total',z['near']['n'],2)
    for k in DIST:
        v=z['near']['metrics'][k]
        ck('2.undefined '+k,(v['valid'],v['missing'],v['q'],v['threshold_share']),
           (0,2,[None]*9,[None]*4))
    varied=last['threshold_share'][:];varied[1]=1./4.
    ck('2.history denominator in last fits',same_numbers(varied,[0.,1./3.,1./3.,1.]),False)
    varied=hist['threshold_share'][:];varied[0]=2./3.
    ck('2.anchor denominator in history fits',same_numbers(varied,[.5,.75,1.,1.]),False)
    varied=z['near']['metrics']['nearest_last']['q'][:];varied[0]=0.
    ck('2.zero imputation fits',same_numbers(varied,[None]*9),False)
    ck('2.switchable total',z['all_eligible']['n'],1)
    ck('2.only B anchors',z['all_eligible']['metrics']['nearest_last']['q'],[12.]*9)
    ck('2.only B history',z['all_eligible']['metrics']['nearest_min']['q'],[1.]*9)
if __name__=='__main__':
    for mod,root in [(new,D),(report,D),(old,O),(prior,O)]:
        ck(mod.__name__+' location',Path(mod.__file__).resolve().parent==root,True)
    for domain,model in CELLS:
        result=one(domain,model)
        if domain=='WOMD':supports(result)
    print('increment 1 RESULT: PASS')
    print('increment 2 RESULT: PASS')
