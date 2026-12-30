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
doc=pair(A/'OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md','31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd','1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4')

import re,json
def refs(lines):
    out={}
    for s in lines:
        z=s.split(' | ')
        if len(z)==4 and z[1]=='sha' and z[2].startswith('T5\\') and re.fullmatch('C[0-9]+',z[0]):
            out[int(z[0][1:])]=(T/z[2][3:],z[3])
    return out
m=refs(doc)
def cite(k,r=m):
    p,h=r[k]
    print('PIN',k,str(p.relative_to(T)),'|',h)
    return read(p,h)
old=refs(pair(*m[3030],m[3031][1]))
for i in (13,27,1800,1816,1922,1996,2310,2591,2592,2707,2717,2824,3000):
    ck('prior source '+str(i),m[i]==old[i],True)
for i in (3079,3080):
    body=cite(i)
    print(i,'owner administrative receipt',len(body),'lines')
    for n,s in enumerate(body,1):
        if len(s)<=600 and not re.search(r'/home/|/mnt/|restricted|私有|保密|Dense|[a-f0-9]{48,}|[0-9][.][0-9]',s,re.I):
            print('admin',i,n,s)
print('No other role materials.')
