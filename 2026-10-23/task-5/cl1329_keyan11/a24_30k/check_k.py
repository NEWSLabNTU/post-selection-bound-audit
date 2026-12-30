from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8973": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/step_30j/read_ab_a04_all_30j.py",
  "d5e76f083409cb4f05fb982a1f0180430fa66795b0e4dec36b528b63ba3f1a22"
 ],
 "9719": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/features.py",
  "3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"
 ],
 "9720": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "9721": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "9748": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py",
  "01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4"
 ],
 "9755": [
  "cl1329_keyan11/a24_30k/ab_all_30k.py",
  "14b2b91f27b1d22d5d95c5e6f5224aaeee82cdf3b22579ce19ce1186d35fe80b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)


import ast
from dataclasses import replace
import ab_all_30k as a
from copy import deepcopy
def reject(name,call,expect):
    try:call()
    except ValueError as e:ck(name,str(e),expect)
    else:ck(name,'accepted',expect)
source='\n'.join(raw(9755))
fn=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='receive')
ck('single r4 call in receiver',sum(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='run' for n in ast.walk(fn)),1)
mods=a.software()
r,c,reader,check=mods
ck('software pins',len(a.SOFTWARE),8)
ck('module identity',r is check.r and reader.validate is r.validate,True)
t=r.Scope('WOMD','AutoBot','@demo_a','F0','@demo_b','@demo_c')
p=r.Proof(True,True,True,True,True,True,False)
pairs=(('demo-x',1),('demo-a',3),('demo-y',6),('demo-b',8))
def known(k):return int(hashlib.sha256(('womd-fold-v1|'+k).encode('utf8')).hexdigest(),16)%5
triples=tuple((k,i,known(k)) for k,i in pairs)
admitted=tuple((reader.PURPOSE,t,role,'symbol-'+role,role[0]*64) for role in ('history','folds'))
def open_plan(rows=pairs,src=t,proof=p,adm=admitted):
    return a.prepare(mods,t,src,proof,rows,adm)
axis,check_pair=open_plan()
ck('derive from independent evaluation order',axis,triples)
ck('r4 existing triple',open_plan(rows=triples)[0],triples)
ck('two exact decisions',[check_pair(*e) for e in admitted],[True,True])
for field,value in ((0,'different'),(1,replace(t,pool='@other')),(2,'foreign'),(3,'different'),(4,'different')):
    entry=list(admitted[0]);entry[field]=value
    ck('one mismatched admission field '+str(field),check_pair(*entry),False)
bad=triples[:1]+((triples[1][0],3,(triples[1][2]+1)%5),)+triples[2:]
reject('wrong registered fold',lambda:open_plan(rows=bad),'fold')
reject('non-increasing index',lambda:open_plan(rows=pairs[:1]+(('demo-a',0),)+pairs[2:]),'index-order')
reject('duplicate key',lambda:open_plan(rows=pairs[:1]+(('demo-x',3),)+pairs[2:]),'key')
reject('missing independent order',lambda:open_plan(rows=()),'missing-axis')
reject('different scope',lambda:open_plan(src=replace(t,batch='@other')),'scope')
reject('missing member',lambda:open_plan(adm=admitted[:1]),'admission-count')
reject('duplicate role',lambda:open_plan(adm=(admitted[0],admitted[0])),'admission-role')
for name in sorted(reader.REQUIRED_PROOF):
    reject('missing '+name,lambda:open_plan(proof=replace(p,**{name:False})),'proof')
# No file-backed run, no operational configuration or credentials.
h=[dict(scenario_id=k,N_w=str(n),v0=v) for (k,i),n,v in zip(pairs,[14,31,32,65],['0','0.5','','5'])]
f=[dict(scenario_id=k,superset_index=str(i),fold=str(fold)) for k,i,fold in triples]
extra=('demo-extra',2)
h.insert(1,dict(scenario_id=extra[0],N_w='50',v0='5'))
f.insert(1,dict(scenario_id=extra[0],superset_index=str(extra[1]),fold=str(known(extra[0]))))
def count(folds=f):
    v=reader.reduce_counts(h,folds,axis,{w for w,i,j in axis})
    return a.checked(mods,v,len(axis))
result=count()
expect={'count.'+key+'.all':values for key,values in (
    ('le14',[1,0,0,0]),('15-31',[0,1,0,0]),('gt31',[0,0,1,1]),
    ('32-44',[0,0,0,1]),('45-64',[0,0,0,0]),('65+',[0,0,1,0]))}
ck('only six all groups, no legal receipt, extra cache window excluded',result,expect)
wf=deepcopy(f)
wf[0]['fold']=str((triples[0][2]+1)%5)
reject('file fold mismatch',lambda:count(wf),'independent-full-axis')
reject('missing output',lambda:a.checked(mods,dict(list(result.items())[1:]),4),'columns')
bad_count=deepcopy(result);bad_count['count.65+.all'][2]=0
reject('gt31 reconciliation',lambda:a.checked(mods,bad_count,4),'children')
reject('different independent total',lambda:a.checked(mods,result,5),'full-window-total')
raw(9755)
print('Local artificial integration only. No business files, station, original command or release.')
print('RESULT: PASS')
