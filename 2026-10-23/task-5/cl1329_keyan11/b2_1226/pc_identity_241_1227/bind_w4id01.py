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
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_WOMD_FIRST_ID_241_20261227.md','1ef4ca4fc18c7b98cefce59a918c163a22f4e6d7f1f1d1b19784e600cb867106','bf77a18b00d9e2b874d374cd5c6ea2eb18bbd4aa458b5cc41f7c41ff9886ed12')
import re
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked_bytes(k):
    path,h=pins[k]
    ck('present '+k+' '+str(path.relative_to(T)),path.is_file(),True)
    b=path.read_bytes()
    ck(k+' sha',hashlib.sha256(b).hexdigest(),h)
    return b

ck("dispatch file count",len(pins),23)
for key in pins:
    b=checked_bytes(key)
    if key in ('C1805','C1809','C1817','C1856','C1921','C1923','C1927'):
        r=b.splitlines()
        ck(key+' body',r[1].decode('utf8'),'draft sha256 after fill: '+pins['C'+str(int(key[1:])-1)][1])
        ck(key+' last',r[-1].decode('utf8'),'RESULT: PASS')
    if key == 'C1924':
        import json
        a=json.loads(b)
        print('owner field names',sorted(a))
    if key in ('C1808','C1926','C1922'):
        for i,t in enumerate(b.splitlines(),1):
            if t.startswith(b'## '):print(key,i,t.decode('utf8'))
print('Bound receipts and software only, no file opened from citations')
