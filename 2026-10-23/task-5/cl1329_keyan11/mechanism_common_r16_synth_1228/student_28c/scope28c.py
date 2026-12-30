from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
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

import re
doc=read(A/'DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md','12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d')
bind={}
for line in doc:
    if not line.startswith('C'):continue
    k,_,path,h=line.split(' | ')
    bind[k]=read(T/path[3:],h)
for a,b in [('C181','C182'),('C183','C184'),('C189','C190'),('C260','C261')]:
    ck(b+' receipt',bind[b][-1],'RESULT: PASS')
    ck(a+' recorded',bind[b][1],'draft sha256 after fill: '+next(v for v in doc if v.startswith(a+' |')).split(' | ')[-1])
for k in ('C181','C183','C185','C186','C187','C260'):
    for j,l in enumerate(bind[k],1):
        if l.startswith('C') and ' | ' in l:
            if '.py |' in l and re.search(r'C(03|04|05|09|10|11|12|13|14|16|18) ',l) and not re.search('private|restricted|truth|sealed',l,re.I):
                print(k,j,l)
            continue
        if (k=='C187' and (37<=j<=61 or 107<=j<=110)) or (k=='C181' and j in (70,71,72,74,324,328)) or (k=='C260' and '学生' in l) or (k=='C183' and j==24) or ('岭' in l and '网格' in l):
            print(k,j,l)
print('RESULT: PASS')
