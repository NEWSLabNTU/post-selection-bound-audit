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

for k in (2839,2840):
    p,h=m[k]
    print('pointer only',k,'segments',len(p.relative_to(T).parts),'indicators',re.findall('meta|admin|t1|private|ssh_log|history|restricted|look|deploy|autor|receipt|accept|log|coordinator|held|trace|review|inspect|output|py|NDP|MTR|dense',str(p),re.I))
    if not re.search('private|restricted|donor|dense|held|sealed|MTR|trace.cuts',str(p),re.I):print('safe index',str(p.relative_to(T)))
for k in (2817,2819):
    j=cite(k)
    for n,line in enumerate(j,1):
        if re.search(r'11469|11473|[\\/]meta.json|deploy|session.*json|kit05|FILES.json|配置摘要|configuration',line,re.I):
            if re.search(r'private|restricted|donor|dense|held|sealed|MTR|trace.cuts|受限|密钥|/home/',line,re.I):continue
            print(n,re.sub(r'[a-f0-9]{24,}','[digest]',line)[:220])
    if k==2819:
        f=refs(j)
        for sub,pin in [(10,2826),(12,2827),(13,2828),(19,2829)]:
            ck('release vs named software '+str(sub),f[sub][1],m[pin][1])
        if f[8][0].name=='FILES.json':
            inv=json.loads('\n'.join(cite(8,f)))
            print('inventory size',len(inv))
            for i in (10,11,12,13,14,15,16,17,18,19,20,21):
                p,h=f[i]
                print('inventory index',p.name,'flat name?',p.name in inv)
                if p.name in inv:ck('installed kit list '+p.name,inv[p.name],h)
d=refs(cite(1814))
for i in (507,509):
    for n,line in enumerate(cite(i,d),1): print(n,line)
a=refs(cite(1922))
for i in (1808,1810,1855):
    j=cite(i,a)
    print('index scope',i)
    targets(refs(j))
    show(j,r'AutoBot|\.acted|products_sha|\.py.*(部署|产品|原折|切点)')
b=refs(cite(2310))
if 2097 in b:
    j=cite(2097,b);targets(refs(j))
    show(j,r'AutoBot|products_sha|\.py.*(部署|产品|原折|切点)')
for k in (1996,2717):
    r=refs(cite(k))
    j=cite(1960 if k==1996 else 1,r)
    targets(refs(j))
    show(j,r'AutoBot|products_sha|\.py.*(部署|产品|原折|切点)|切点|同抽|抽号|低层')
for i in (2826,2827,2828):
    t=cite(i)
    for n,l in enumerate(t,1):
        if (i==2826 and 35<=n<=57) or (i==2827 and (293<=n<=327 or 370<=n<=407 or 61<=n<=73 or 222<=n<=231)) or (i==2828 and (63<=n<=99 or 295<=n<=346)):
            print(n,re.sub(r'/home/\S+','[root]',l))
print('no session, product, research payload, log body, private path or remote access')
