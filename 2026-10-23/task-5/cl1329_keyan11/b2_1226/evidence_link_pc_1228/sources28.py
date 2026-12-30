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

for k in (13,27,1800,2591,2592,2700 if 2700 in m else 3000,2785,2817,2819,2824,2825,1812,1814,1816,1817,1922,1996,2310,2707,2717,2856,3026,3029,2839,2840):
    if k in (2839,2840):
        p,h=m[k]
        print('administrative target type',k,p.name if p.name in ('meta.json','request.txt','stdout.txt','stderr.txt') else p.suffix, re.findall(r'114(?:69|73)',str(p)))
        continue
    if k==3029:print('C3029 deferred until format confirmed');continue
    t=cite(k)
    if k in (1817,2592,2825):
        ck('binding',t[1],'draft sha256 after fill: '+m[k-1][1])
        ck('tail',t[-1],'RESULT: PASS')
    if k in (2817,2819,1814,1812,1922,1996,2310,2717,2856):
        targets(refs(t))
    if k in (1812,1814,2856,2717,2707,2310,1922,1996):
        show(t,r'assembly_and_admin|产品|products_sha|AutoBot|NDP|四合计|门|切点|重抽|抽号|绑定|受理|部署|首颗')
for k in (2826,2827,2828,2829):
    t=cite(k)
    show(t,r'^ *(?:from |import |def |class )|accept|closed|commit|seed_|\.sha|digest|save|identity|session|runtime|config|write|encode|signature|receipt|fold|order|key_order|admin|bundle|deploy|product',r'/home/|/mnt/|密钥|trace.cuts')
