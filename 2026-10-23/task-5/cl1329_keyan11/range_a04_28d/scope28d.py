from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md','d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c','5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3')
refs={r.split(' | ')[0]:r.split(' | ')[2:] for r in doc if r.startswith('C') and ' | sha | ' in r}
def get(k):
    path,h=refs['C'+str(k)]
    return read(T/path[3:],h)
def tw(k,n):
    c=get(n);ck(str(n)+' tail',c[-1],'RESULT: PASS')
    ck(str(n)+' pin',c[1],'draft sha256 after fill: '+refs['C'+str(k)][1])
    return get(k)
import re
for k,z in [(570,tw(570,571)),(572,get(572)),(173,tw(173,174)),(274,tw(274,275))]:
    for i,l in enumerate(z,1):
        if l.startswith('```claims'):break
        if k in (570,572) or re.search(r'\bAN\b|A04|科研（11）',l):
            print(k,i,l)
for n in (181,183,185,187,189,272,506,520):get(n)
f=T/'cl162_policy_pipeline_code/code/cl162/features_v1.py'
b=f.read_bytes()
print('CL162',hashlib.sha256(b).hexdigest())
for i,l in enumerate(b.decode('utf8').splitlines(),1):
    if re.search('^def |last_|dist|hist|valid|ego|speed|heading',l,re.I):print('source',i,l)
print('RESULT: PASS')
