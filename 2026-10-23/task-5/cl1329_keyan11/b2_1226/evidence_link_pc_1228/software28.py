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
doc=pair(A/'BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md','71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4','786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032')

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
def show(lines,pattern,omit=r'Dense|donor|/home/|/mnt/|trace.cuts|受限|MTR|\.sqlite|保密|ssh_log|密钥|受保护|封存'):
    for i,l in enumerate(lines,1):
        if re.search(omit,l,re.I) or not re.search(pattern,l,re.I):continue
        print(i,re.sub('[0-9a-fA-F]{24,}','[digest]',l)[:380])
def targets(index):
    for k,(p,h) in index.items():
        if p.suffix.lower() not in ('.py','.md','.json','.sh','.diff','.txt'):continue
        if re.search(r'private|dense|held|restricted|sealed|donor|mtr|trace.cut|secret|ssh_log|wrong|session|risk|diagnostic|error',str(p),re.I):continue
        if p.name.startswith(('CLAIMS_','scan_')):continue
        print('index only',k,p.name)

import ast
rel=cite(2819)
kit=refs(rel)
p,h=kit[8]
inv=json.loads('\n'.join(cite(8,kit)))
for key in ('bind_pc.py','env_link_pc.py'):
    # Module names explicitly listed by release L31 and manifest C08.
    t=cite(3110 if key=='bind_pc.py' else 3111,{3110:(p.parent/key,inv[key]),3111:(p.parent/key,inv[key])})
    for i,l in enumerate(t,1):
        if re.search(r'fold|order_sha|code\(|main.py|identity\(|cfg|READER|def fields|config',l,re.I) and not re.search(r'private|restricted|secret|\.sqlite|/home/|trace.cuts',l,re.I):
            print('kit',key,i,re.sub(r'[0-9a-f]{10,}|[A-Za-z]+:[\\/]\S+','[identity]',l)[:200])
for i,l in enumerate(rel,1):
    if ' | line | ' in l and ('main.py' in l or 'reader_r2.py' in l) and not re.search('privat|restricted|donor|trace.cuts',l,re.I):
        print('release cite',i,l.split(' | ')[0],l.split(' | ')[2].split('\\')[-1],l.split(' | ')[3])
r=refs(cite(1814))
a=json.loads('\n'.join(cite(3029)))
for i in [13004,13044,13152,216]:
    t=cite(i,r)
    for n,l in enumerate(t,1):
        if re.search('MATRIX|ORDER|SEEDS=|ARMS=|ACTED|FOLD|S4[ =.]|DRAW|AUTOBOT|\\.sha256|gate\\[|input_order|deployment|product|SEED_AGGREGATES|\\bmatrix_digest|cutpoint|quantile|PERCENTILE|SPEED',l,re.I) and not re.search(r'private|restricted|/home/|\\.sqlite|dense|mtr|trace.cuts|scoring|WF_',l,re.I):
            if len(l)<=230: print('code',i,n,re.sub('[0-9a-f]{18,}','<h>',l))
    for k,v in a['original_controls'].items():
        idx=[n for n,l in enumerate(t,1) if v in l]
        if idx:print('control source',k,i,idx)
for k in (1814,2856,2717):
    t=cite(k)
    if k==2717:
        t=cite(1,refs(t))
    for n,l in enumerate(t,1):
        if re.search('折源|键序|折对|分组|切点|门源|原折|原抽',l) and not re.search(r'[0-9]\.[0-9]|门值|密钥|私|受限|Dense|MTR|/home/|trace.cuts|实测|毫米',l,re.I): print('handoff',k,n,l[:210])
req=cite(1940,refs(cite(1996)))
for n,l in enumerate(req,1):
    if n in (10,11):print('request target type',n,Path(re.search(r'[^/]+\.py',l).group(0)).name if re.search(r'[^/]+\.py',l) else 'token')
print('No runtime installation or release asserted.')
