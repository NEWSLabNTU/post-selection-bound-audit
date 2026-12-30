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
    print('index name only',k,p.name if not re.search(r'private|donor|held|secret|trace.cuts',p.name,re.I) else 'omitted')
    print('location category',k,[part for part in p.relative_to(T).parts if re.fullmatch(r'cl\d+_\w+|records|pc_\w+|review|receipt\w+',part) and not re.search(r'private|held|secret',part,re.I)])
start=cite(2817)
for n,l in enumerate(start,1):
    if re.search(r'^(C0?[1-9]|C4[4-7]) \|',l):
        print('start pointer',n,re.sub(r'(?<=\| ).{10,}(?= \| [0-9]+ \| )','<file>',l)[:100] if 'ssh_log' not in l and 'restricted' not in l else l[:6]+'indexed wrapper')
    if re.search(r'11469|11473',l) and 'ssh_log' in l:
        print('administrative path reference only',n,re.findall(r'cl131_post_seed2_tools.phase_b.ssh_log.114(?:69|73)_10\.4\.42\.241',l))
for r in (refs(cite(1814)),refs(cite(1922)),refs(cite(1812))):
    for k,(p,h) in r.items():
        if p.suffix.lower() in ('.py','.sh') and not re.search('privat|donor|held|secret|trace.cuts',str(p),re.I):
            print('source index only',k,p.name)
r=refs(cite(1814))
ck('administrative manifest from custody',r[463]==m[3029],True)
admin=json.loads('\n'.join(cite(3029)))
def shape(x,at):
    if type(x)==dict:
        for name,value in list(x.items())[:36]:
            if not re.fullmatch('[a-zA-Z0-9._-]{1,55}',name) or re.search('dense|privat|secret|donor|held|restricted',name,re.I):continue
            shape(value,at+'/'+name)
    elif type(x)==list:
        print('list',at,len(x))
        if x:shape(x[0],at+'/*')
    else:print('field',at,type(x).__name__)
shape(admin,'')
for k,pattern in [(13098,r'\bidentity\b|def code|ids_digest|fold_of|order_sha|rows|accept\(|seed.json|commit|SEEDS|bind\('),(13152,r'AutoBot|acted|action_row|gate|ARM_GAIN|product|fold|names|seed_aggregate|seed\.json|eligib|\.csv|policy|deploy|donor'),(13044,r'AutoBot|order_folds|policy|review|fold|draw|names|input|Control|passes|boot|deploy')]:
    t=cite(k,r)
    show(t,pattern,r'/home/|/mnt/|[\\/]private|密钥|trace.cuts|Dense|[\\/]restricted')
f=refs(cite(2819))
for k in (11,14):
    t=cite(k,f)
    show(t,r'accept|commit|meta|seed|rows|time|exit|session|sha|finish|record|formal',r'/home/|/mnt/|密钥|trace.cuts|[\\/]restricted')
for k in (2827,2828):
    show(cite(k),r'FORMAL\.|formal|SEEDS =|kind =|identity\(|\.commit\(|configured|session digest|\.done',r'/home/|/mnt/|密钥|trace.cuts|[\\/]restricted')
t=cite(3026)
show(t,r'^C2127 [0-9]+ C09 (112|114|116|123|128|133|139|188) ')
print('No provenance outside enumerated sources checked.')
