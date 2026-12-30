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
for n,h in [(11469,'ce8099e299af3432e0bd253cc9c67cd805eea72af813804245c2364363dfd5e8'),(11473,'86bc116d645d7906a258144ca3e9c892265f2bb9241ff624921304055dc3c8a1')]:
    p=T/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')/'meta.json'
    a=json.loads('\n'.join(read(p,h)))
    ck('number, machine, administrative exit',[a['n'],a['host'],a['rc']],[n,'10.4.42.241',0])
    for k in ('request_sha256','stdout_sha256','stderr_sha256'):
        ck('only metadata '+str(n)+' '+k, bool(re.fullmatch('[a-f0-9]{64}',a[k])), True)
    print('empty stderr indicated by metadata only',n,a['stderr_sha256']==hashlib.sha256(b'').hexdigest())
for k in (2817,2819):
    j=cite(k)
    for i,s in enumerate(j,1):
        if re.search(r'\bpin\b|configuration digest|配置.*(摘要|标识)|session_sha|\.py \| (?:33|34|36) \||\.py \| sha|^C16[1234] \||\.py \| .*"def .*product|^C0[3-7] \||^C44 \|',s,re.I):
            if ' | ' in s and s.startswith('C'):
                print(k,i,s.split(' | ')[0],s.split(' | ')[2].split('\\')[-1])
            else:print('possible administrative binding',k,i,'digest count',len(re.findall('[0-9a-f]{64}',s)))
r=refs(cite(1814))
main=cite(13098,r)
print('codec imports',main[0:14])
for i in (13004,13152,13044,216):
    program=cite(i,r)
    for n,l in enumerate(program,1):
        if re.search(r'product[s_]|entry\.py|deployment|matrix_sha|MATRIX_SEED|fold_function|ids_digest|order_sha|ordered_ids|bootstrap|deployed|fold_of|day_order|day_sequence|day_key',l,re.I):
            if not re.search('private|/home/|restricted|dense|trace.cuts|SSH',l,re.I):print('source',i,n,re.sub(r'[0-9a-f]{20,}','<h>',l)[:200])
f=refs(cite(2819))
inv=json.loads('\n'.join(cite(8,f)))
print('kit software names',[k for k in inv if k.endswith('.py')])
for n in range(10,21):
    p,h=f[n]
    ck('release manifest '+p.name,inv.get(p.name),h)
z=refs(cite(1996))
req=cite(1940,z)
admin=json.loads('\n'.join(cite(3029)))
ab=admin['AutoBot']
ck('three products',sorted(ab),['20261006','20261007','20261008'])
for i,(seed,p) in enumerate(sorted(ab.items())):
    ck('seed historical lines '+seed,p['cited_at'],[112+2*i,122+5*i,123+5*i,124+5*i])
    for k,target_line in [('entry',10),('environment',11)]:
        ck(seed+' '+k+' path and version',p[k] in req[target_line-1] and p[k+'_sha256'] in req[target_line-1],True)
ck('three distinct historical tokens',len({v['products_sha256'] for v in ab.values()}),3)
for k,i in (('columns.py',13152),('fallback.py',216),('run_fb.py',13044)):
    ck('version '+k,admin['software_assembly'][k]['sha256'],r[i][1])
source=cite(13044,r)
ck('matrix pin at original consumer',admin['original_controls']['matrix'] in source[11],True)
kit_paths=[(l.split(' | ')[2],i) for i,l in enumerate(j,1) if l.startswith('C') and ' | line | ' in l and l.split(' | ')[2].endswith('main.py')]
print('release main references',[(i,Path(k).name,Path(k[3:])==r[13098][0].relative_to(T)) for k,i in kit_paths])
for k,i in kit_paths[:1]:
    if not re.search('private|dense|restricted|trace.cut|held|[.][.]',k,re.I):print('release main index',k)
for k in (2827,2828):
    lines=cite(k)
    for i,l in enumerate(lines,1):
        if k==2827 and (130<=i<=177 or 350<=i<=358 or 405<=i<=438):
            print('worker',i,re.sub(r'[0-9a-f]{20,}|/home/\S+','[hidden]',l))
print('No raw SSH body or research input.')
