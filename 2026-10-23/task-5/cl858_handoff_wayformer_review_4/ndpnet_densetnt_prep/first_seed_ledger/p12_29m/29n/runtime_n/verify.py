import sys,ast,hashlib,io,json
from copy import deepcopy
from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace as NS
D=Path(__file__).resolve().parent
def check(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise ValueError(k)
def reject(k,fn):
    try:fn()
    except ValueError as e:check(k,str(e),k)
    else:raise AssertionError(k)
sys.path.insert(0,str(D))
import runtime_n as rt
o,link,ctx,teacher=rt.s.load()
import numpy as np
import preflight_n as pf
import ndp_m as m
path=D.parent/'verify_n.py'
raw=path.read_bytes()
check('builder',hashlib.sha256(raw).hexdigest(),'79b88ba489b4f70a037f10d79282b37b29cd083e8fd6d07a656f7e1ac9af3e6b')
nodes=[n for n in ast.parse(raw).body if isinstance(n,(ast.ClassDef,ast.FunctionDef))
       and n.name in ('sha','enc','pin','body','Handle','fixture')]
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),globals())
seen,handles,trace=[],[],[]
_,land,e,view,fetch,ref=fixture('',seen,handles,trace)
pairs=tuple(zip(view.axis,view.pins))
budget=rt.Budget('NDPNet',1,1)
b=enc(e['refs'])
ref['REF_SHA']=sha(b)
# The synthetic receipt needs the positive manifest size field checked by pair.
a=enc(dict(model='ndpnet',verified=True,files=[dict(z,manifest_bytes=1) for z in land]))
class Source:
    enforced_budget=budget
    reference_bytes=b
    landing_bytes=a
    final_pairs=pairs
    members=deepcopy(e['members'])
    def open_member(self,k,h):return fetch(k,h)
    def counts(self):
        return dict(members={k:seen.count(k) for k in seen},unlisted=0,label_calls=0,reservations=0,usage_delta=0)
    def retain_in_domain(self,x):self.kept=tuple(x)
source=Source()
test=NS(REF=ref,PIN=sha(a),KEYS=o.KEYS,BASE=o.BASE,Opens=o.Opens,pair=o.pair,
        identity=o.identity,load_n2=o.load_n2,project=lambda *args:o.project(*args,ref))
def once():
    def consume(read):
        proj,expected=read()
        check('independent', (expected==view,expected is not proj.view,expected is not view), (True,True,True))
        check('contract',(expected.cell,expected.name,len(expected.columns)),('NDPNet','F0-29',29))
        check('axis',expected.axis,('Y','X'))
        check('folds',tuple(tuple(z.fold for z in row) for row in proj.cell.records),
              ((m.r.fold('Y'),m.r.fold('X')),)*3)
        return dict.fromkeys(('AB','none','A','B'))
    rt.owner_call(test,ctx,teacher,lambda _:nullcontext(source),budget)(consume)
source.members['native']['sha256']=pin('wrong')
reject('member',once)
source.members['native']=e['members']['native']
source.members['cache']['isolated_no_label']=False
reject('member',once)
source.members['cache']=e['members']['cache']
source.final_pairs=(pairs[0],(pairs[1][0],pairs[0][1]))
reject('support-unique',once)
source.final_pairs=()
reject('support-pairs',once)
check('before',len(seen),0)
source.final_pairs=pairs
once()
check('read counts',(len(seen),len(set(seen)),sum(h.closed for h in handles)),(9,9,9))
check('external fields absent',any(hasattr(source,k) for k in ('first','expected_view','train_sha','support_sha')),False)
check('no calibration receipt field','train_sha' in ref['INPUTS'],False)
check('teacher',teacher.__module__,'fit_n_r3')
print('RESULT: PASS')
