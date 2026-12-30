"""Only the new seams. Synthetic columns and artificial metadata, no site call."""
from pathlib import Path
from copy import deepcopy
import hashlib,io,json,sys,ast,inspect
from dataclasses import replace
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
def ck(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(label)
def reject(reason,fn):
    got='accepted'
    try:fn()
    except ValueError as e:got=str(e)
    ck(reason,got,reason)

import owner_n2 as o
import locate_n2 as locator
import reader_n as q
import preflight_n as pf
import ndp_m as m
import numpy as np
ck('R9 isolated',o.job.f.ndp.r9 is m.r9 and Path(m.r9.__file__).resolve()==o.load_n2.R/'r9_input.py',True)
reject('interpreter-not-empty',lambda:o.load_n2.empty({'r9_input':object()}))
ck('job seam',tuple(inspect.signature(o.job.workload).parameters),('name','read','teacher','report'))
ck('no production teacher default',inspect.signature(o.job.workload).parameters['teacher'].default is inspect.Parameter.empty,True)

# Import only the in-memory builder definitions. No old tests or old CLI actions.
path=D.parent/'29n/verify_n.py'
raw=path.read_bytes()
ck('builder',hashlib.sha256(raw).hexdigest(),'79b88ba489b4f70a037f10d79282b37b29cd083e8fd6d07a656f7e1ac9af3e6b')
nodes=[n for n in ast.parse(raw).body if isinstance(n,(ast.ClassDef,ast.FunctionDef))
       and n.name in ('sha','enc','pin','body','Handle','fixture')]
ck('only builder',len(nodes),6)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),globals())
seen,handles,trace=[],[],[]
f,land,e,view,fetch,ref=fixture('',seen,handles,trace)
ref['INPUTS']['train_sha']=pin('toy-training')
first=dict(model='NDPNet',scope='T1',view='F0-29',refs_sha=ref['REF_SHA'],**ref['INPUTS'])
refs=e['refs']
proof=dict(members=e['members'],support_sha=e['support_sha'])
members=o.bind(first,refs,land,view,proof,ref)
ck('no deployment chain',len(members),9)
reject('first-reference',lambda:o.bind(dict(first,refs_sha=pin('other')),refs,land,view,proof,ref))
reject('first-inputs',lambda:o.bind(dict(first,order_sha=pin('different')),refs,land,view,proof,ref))
alt=deepcopy(land)
alt[2]['sha256']=pin('another')
reject('seed-pair',lambda:o.bind(first,refs,alt,view,proof,ref))
bad=deepcopy(proof)
bad['members']['cache']['isolated_no_label']=None
reject('member',lambda:o.bind(first,refs,land,view,bad,ref))
reject('support',lambda:o.bind(first,refs,land,view,dict(proof,support_sha=pin('different')),ref))
ck('preflight opens',len(seen),0)

class Cap:
    def __init__(self):self.extra=0
    def open_member(self,k,h):return fetch(k,h)
    def counts(self):
        return dict(members={k:seen.count(k) for k in seen},unlisted=self.extra,
                    label_calls=0,reservations=0,usage_delta=0)
cap=Cap()
audit=o.Opens(members,cap)
proj,actual=o.project(refs,land,view,audit,proof['support_sha'],ref)
ck('distinct started / closed',(len(audit.started),len(audit.closed)),(9,9))
ck('read pair',actual is view and proj.view==view,True)
src=o.job.f.prepare(proj,actual,'NDPNet')
bank=o.job.f.bank_for(src,'AB')
ck('shared target ready',(len(src.cell.records),len(bank),tuple(t[0] for t in bank)==actual.axis,
                           all(not v.flags.writeable for _,_,v in bank)),(3,2,True,True))
reject('view',lambda:o.job.f.prepare(proj,replace(view,name='F0'),'NDPNet'))
def again():
    with audit.open('native',members['native']):raise AssertionError('duplicate')
reject('open-scope',again)
cap.extra=1
reject('external-counts',audit.check)
ck('no second open',len(seen),9)
# Validate only the fit descriptor, without running fits, emitting results or scoring.
def forbidden(*args):raise AssertionError('no fitting in PC test')
fit=o.Fit('NDPNet','F0-29',o.KEYS,ref['INPUTS']['train_sha'],forbidden)
ck('fit descriptor',o.fit_check(fit,ref),None)
reject('fit-binding',lambda:o.fit_check(replace(fit,seeds=o.KEYS[::-1]),ref))
reject('fit-binding',lambda:o.fit_check(replace(fit,teacher=None),ref))
reject('fit-binding',lambda:o.fit_check(replace(fit,train_sha=pin('foreign')),ref))
index={str(j):(str(j),100+j) for j in range(9)}
def meta(x):return 1,int(x),100+int(x),0
ck('metadata only',locator.validate(index,meta),9)
reject('member-size',lambda:locator.validate(index,lambda x:(1,int(x),99+int(x),0)))
reject('member-alias',lambda:locator.validate(index,lambda x:(1,1,100+int(x),0)))
reject('not-admin',lambda:locator.administrative(Path('not-in-list')))
print('RESULT: PASS')
