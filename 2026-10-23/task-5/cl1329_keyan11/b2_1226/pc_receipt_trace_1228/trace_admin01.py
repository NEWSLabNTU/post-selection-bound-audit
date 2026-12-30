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
doc=pair(A/'DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md','5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde','14b71ff6034eaa4a335418e352e0c51c7f9e48fa5a177d147f7dd16291beba1f')
schedule=pair(A/'RESOURCE_RULE_PARALLEL_20261228.md','ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d','643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')

import re
B=D.parent
def refs(lines):
    out={}
    for s in lines:
        z=s.split(' | ')
        if len(z)==4 and z[1]=='sha' and z[2].startswith('T5\\') and re.fullmatch('C[0-9]+',z[0]):
            out[int(z[0][1:])]=(T/z[2][3:],z[3])
    return out
def proof(p,h):
    b=read(p,h)
    print('CITATION',p.relative_to(T),'|',h)
    return b
def fr(c,k):
    return proof(*c[k])
def duo(c,k):
    p,h=c[k]
    r,t=c[k+1]
    ck('adjacent',p.with_name('CLAIMS_'+p.stem+'.txt')==r,True)
    lines=pair(p,h,t)
    print('CITATION',p.relative_to(T),'|',h)
    print('CITATION',r.relative_to(T),'|',t)
    return lines
ban=re.compile(r'Dense|donor|private|restricted|secret|航站|受限|密文|查看器|/home/|/mnt/|trace.cuts|\.sqlite|\.bin|\.npy|\.npz|\.pkl|\.parquet|\.h5|MTR|ssh_log|\.tsv|保密|sealed',re.I)
def short(lines,idx):
    for i,l in enumerate(lines,1):
        if i not in idx or ban.search(l):continue
        print(i,re.sub(r'[0-9a-f]{10,}','<id>',l))
def prev(lines):
    for k,(p,_) in refs(lines).items():
        if ban.search(str(p)) or p.suffix.lower() not in ('.md','.txt','.json'): continue
        if p.name.startswith('CLAIMS_') or 'scan_' in p.name:continue
        print('admin locator only',k,p.relative_to(T))
m=refs(doc)
for k in [1812,1814,1816,1818,1922,1996,2310]:
    lines=duo(m,k)
    if k in (1812,1814,1922,1996,2310):prev(lines)
    short(lines,{1812:[22,23,29,31],1814:[25,26,27],1816:[7,8],1818:[9,10],1922:[21,22],1996:[34,35],2310:[45,46]}[k])
for k in (13,27,1800,2700):fr(m,k)
for name,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505'),('README_v6.md','71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9')]:
    proof(T/'cl958_reviewer_tools_v6/r3'/name,h)
print('Only administrative sources and binding names. No data, no site, no previous stopped target.')
