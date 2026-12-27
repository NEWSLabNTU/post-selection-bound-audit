from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md','c95318e24ace7d6f66d39abbd3c8c3a1443919ac5ab6b089a7ae5b9edb0e0db7','592b6932cec6fc8113efd79a2eb5fa06a09937283ea21c75b130da377b4c78bc')

import re
pins={}
for line in doc:
    if ' | sha | ' in line:
        key,_,p,h=line.split(' | ')
        pins[key]=(T/p[3:],h)
P=D.parent/'pc_fallback_1226'

import difflib
old=read(*pins['C42'])
new=read(D/'columns_ab02.py','6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066')
print('\n'.join(difflib.unified_diff(old,new,'columns.py','columns_ab02.py',lineterm='')))
paper=read(*pins['C06'])
for n,keep in [(244,((210,232),(274,302),(348,379))), (251,((73,76),(225,243),(327,347),(397,417)))]:
    s=next(x for x in paper if x.startswith('C'+str(n)+' | sha |'))
    print('C06',s)
    k,_,f,h=s.split(' | ')
    code=read(T/f[3:],h)
    for lo,hi in keep:
        for i in range(lo,hi+1): print(k,i,code[i-1])
ev=read(*pins['C49'])
for n in (341,343,345,347,380):
    s=next(x for x in ev if x.startswith('C'+str(n)+' | line |'))
    print('C49 quote only',s)
for k,pat in [('C53',r'CENSUS_SEED|SEEDS|read_json\(|read_npz\(|sigs = census'),('C44',r'MATRIX|order_folds_sha|canonical_proof|sealed\('),('C04',r'cs\[0\]|S4.fold_of|canon =|c.gate|acted_counts'),('C08',r'TOL =|N6_abstain|c\.extra\[[^\]]+act_kind|against the total')]:
    code=read(*pins[k])
    for i,x in enumerate(code,1):
        if re.search(pat,x): print(k,i,x.strip())
print('Scope: named sources only, no source metadata or data files opened, no site identity inference.')
