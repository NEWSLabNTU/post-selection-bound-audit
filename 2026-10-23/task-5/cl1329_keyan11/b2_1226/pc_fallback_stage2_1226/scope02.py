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

# Preserve the two scope-discovery artifacts at their original paths and echo exact copies here.
for name,h in [('zero_columns01.py','7ab113397cfd242f9d627353963316a21aaa447c4d28b9eb7f62a849b3df2f08'),('records/zero_columns01.txt','4ff85fff3faaca545a5c157e8bc7f7f7095ddf177170e910ec312fe09a0e63c1')]:
    read(P/name,h)
    ck('copy slot '+name,(D/name).exists(),False)
    with (D/name).open('xb') as f:f.write((P/name).read_bytes())
    read(D/name,h)
lines={}
for k in 'C01 C02 C04 C06 C07 C08 C23 C24 C41 C42 C43 C44 C48 C49 C53 C54 C55 C58 C82 C83 C84 C85'.split():
    lines[k]=read(*pins[k])
for p,c in [('C01','C02'),('C06','C55'),('C23','C24'),('C82','C83')]:
    ck(c+' last',lines[c][-1],'RESULT: PASS')
    ck(c+' bound',lines[c][1],'draft sha256 after fill: '+pins[p][1])
print('Count of full checks of named software and papers',len(lines))
for f,nums in [('C51',(77,110,206)),('C52',(4,))]:
    print('Selected lines only, identity per dispatch, no whole-file hash',f)
    with pins[f][0].open('rb') as fp:
        for i in range(1,max(nums)+1):
            s=fp.readline()
            if i not in nums:continue
            ck(f+' line '+str(i)+' present',bool(s),True)
            line=s.decode('utf-8-sig').strip()
            if f=='C51' and i==206:
                for arm in ('CG','S','Sdonor','N6'):
                    for suffix in ('_F0_total_mm','_F0_increment_mm'):
                        name=arm+suffix
                        ck('first AutoBot '+name,name in line,True)
                print('header names',line)
            else:
                print(f,i,'names and structure only',re.sub(r'(?<![a-zA-Z])[-+]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\b','*',line)[:3000])
for n in (362,363,367):
    s=next(s for s in lines['C49'] if s.startswith('C'+str(n)+' | sha |'))
    k,_,f,h=s.split(' | ')
    code=read(T/f[3:],h)
    print('C49',s)
    for i,x in enumerate(code,1):
        if re.search(r'acted|S_size|^def |outer_fold|per_fold|choice|chosen|thresholds|\.agg3\(|_increment_mm|_total_mm',x):
            print(k,i,x.strip())
print('C56 not reopened. No jobs, no deployed-identity conclusion.')
