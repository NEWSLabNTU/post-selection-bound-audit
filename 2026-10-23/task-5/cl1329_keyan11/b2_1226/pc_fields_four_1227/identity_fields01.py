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
doc=pair(A/'DISPATCH_WOMD_FOUR_FIELDS_PC_20261227.md','d8a3c643781cbd3e06669b2147f6bb9ea42314d9104a1131a4e1a020a91931f6','10061f52143297c279d459be5430ad90d612c05c81e835c8c31249b92709e301')
import re
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked_bytes(k):
    path,h=pins[k]
    ck('present '+k+' '+str(path.relative_to(T)),path.is_file(),True)
    b=path.read_bytes()
    ck(k+' sha',hashlib.sha256(b).hexdigest(),h)
    return b
import json
ck("named",len(pins),37)
for k in pins:
    raw=checked_bytes(k)
    if k in {'C'+str(n) for n in range(1803,1820,2)}:
        rows=raw.splitlines()
        ck(k+' body',rows[1].decode('utf8'),'draft sha256 after fill: '+pins['C'+str(int(k[1:])-1)][1])
        ck(k+' last',rows[-1].decode('utf8'),'RESULT: PASS')
    if k=='C1801':
        admin=json.loads(raw)
        if type(admin) is dict:print('Owner record fields',list(admin))
        for w in ('同意','只读','清点','代转','查列'):
            print('admin literal',w,w in str(admin),'expected context only')
    if k in ('C1808','C1810','C1812','C1814'):
        for i,b in enumerate(raw.splitlines(),1):
            if b.startswith(b'## '): print(k,i,b.decode('utf8'))
    if pins[k][0].suffix=='.py':
        print(k,'definitions',[(i,b.split(b'(')[0].decode('utf8')) for i,b in enumerate(raw.splitlines(),1) if b.startswith(b'def ')])
print('Administrative and software identity only. No references followed.')
