"""PC-only interface test. No official scoring, no model, no real data or control."""
import sys,ast,importlib.util
from pathlib import Path
from types import SimpleNamespace as NS
from itertools import product
import numpy as np
from same_pass import *
T=Path(__file__).resolve().parents[2]
def load(name,path):
    s=importlib.util.spec_from_file_location(name,T/path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m
paper=load('paper','cl1309_keyan10/k31/r2/paper1309.py')
joint=load('joint','cl1308_keyan10/readers/joint.py')
a=load('native','cl1308_keyan10/readers/native.py')
b=load('exceptions','cl1308_keyan10/wf/native_exception.py')
assert tuple(k for k,v in paper.COLUMNS)==COLS
ids=list(map(str,range(5867)))
holes={0,6,13,75,802,1276,4300,5554,5866}
trace={};eligible=[];cache=[]
for i,s in enumerate(ids):
    ex=None
    if i in holes:
        ex=dict(model='Wayformer',build='fixture',phase='dataset.process(dataset.preprocess(scene))',
                exception_type='IndexError',message='index 0 is out of bounds for axis 0 with size 0',
                file='unitraj/datasets/common_utils.py',line=197,function='<listcomp>',original_stack='find_true_segments')
        trace[i,s]=ex
    else:cache.append(s)
    eligible.append(dict(anchor=20,valid=np.ones(51,dtype=bool),sdc_id=2,source_sdc=2,sid=s,native_exception=ex))
cache.reverse()
m=wf_roster(NS(native=a),b,eligible,ids,cache,'fixture',trace)
assert m.store[0]==5857 and m.source[0]==1 and m.lexical[0]==1 and set(m.source)==set(range(5867))-holes
def reject(f):
    try:f()
    except ValueError:return
    raise AssertionError()
reject(lambda:wf_roster(NS(native=a),b,eligible,ids,cache,'fixture',{}))
reject(lambda:wf_roster(NS(native=a),b,eligible,ids,cache,'wrong',trace))
reject(lambda:wf_roster(NS(native=a),b,eligible,ids,cache[:-1]+cache[1:2],'fixture',trace))
def check_groups(passing,model):
    pooled=len(passing)>=2
    cells=dict.fromkeys(COLS,(0.,-1.,1.))
    x=dict(passers=passing,decomposition=dict(per={s:cells for s in passing},joint=cells if pooled else None),
           endpoint={k:dict(per={s:cells[k] for s in passing},joint=cells[k] if pooled else None,
                     state='D' if pooled else None) for k in ('W1','W2','W3','W4')},Delta=2. if pooled else None)
    obj=NS(SEEDS=SEEDS,dual=NS(COLUMNS=COLS),collect=lambda *args,**kw:NS(internal=x))
    rec=[]
    def take(name,seeds,rows):
        assert seeds==passing and name==model
        rec.append(rows);return True
    def once(sink):
        return wf_mtr(obj,None,model,m.ids,m.source,None,None,sink,roster=m if model=='WF' else None,
                       certificate=None if model=='WF' else dict.fromkeys(SEEDS))
    once(take)
    assert len(rec)==1 and len(rec[0])==8*(len(passing)+pooled)
    assert sum(row[-2] is not None for row in rec[0])==4*pooled
    reject(lambda:once(lambda *unused:False))
for mask in product((False,True),repeat=3):
    passing=tuple(x for x,f in zip(SEEDS,mask) if f)
    for model in ('WF','MTR'):check_groups(passing,model)
for model in ('NDPNet','DenseTNT'):
    pin='d'*64;cfg={'model':model};sink=paper.PaperSummary(pin,model)
    r=NS(paper_summary=sink)
    def execute(cfg,pin,r,out):
        r.paper_summary(pin,paper.Table(model,'fixture',(),'F0-29','mm',None,()))
        return {'passing':[]}
    args=NS(identity=lambda c:pin,execute=execute),paper,cfg,pin,r,None,lambda *a:True
    k31(*args);reject(lambda:k31(*args))
print('PASS PC interface only. 5867 artificial keys, 9 holes, reverse cache, 3 refusals.')
print('WF/MTR recipient 16 mask paths, 16 refusal paths. K31 archive-only callback and reuse refusal x2.')
print('No real census, prediction, score, positive-control run or formal acceptance.')
