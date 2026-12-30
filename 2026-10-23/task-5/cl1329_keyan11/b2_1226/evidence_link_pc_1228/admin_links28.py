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

for n in (11469,11473):
    p=T/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')/'meta.json'
    print('numbered metadata in known own wrapper',n,p.is_file())
    if p.is_file():
        b=p.read_bytes()
        a=json.loads(b)
        print('administrative metadata only',n,sorted(a.keys()))
        for k in ('id','number','target','host','returncode','rc','exit_code','started','finished','start','end','duration','elapsed_sec','start_time','end_time','start_iso','end_iso','timestamp'):
            if k in a and re.fullmatch('[0-9+:.T _Z-]+',str(a[k])):print(n,k,a[k])
        print('identity fields present',n,[k for k in a if 'sha' in k.lower()])
        print('PIN',str(n),str(p.relative_to(T)),'|',hashlib.sha256(b).hexdigest())
j=cite(2817)
for n,l in enumerate(j,1):
    if re.match(r'^C(?:0[3567]|44|45|46|47) \|',l):print('administrative source label',n,l.split(' | ')[2].split('\\')[-1])
    if 'C42 | sha' in l:ck('C42 release',refs(j)[42],m[2819])
r=refs(cite(1814));z=refs(cite(1996))
for k in (13098,13152,13044):
    t=cite(k,r)
    if k==13044:t_run=t
    for i,line in enumerate(t,1):
        if (k==13098 and (15<=i<=33 or 326<=i<=345 or 396<=i<=409)) or (k==13152 and (79<=i<=122 or 195<=i<=223 or 248<=i<=254)) or (k==13044 and ('MATRIX' in line or 'FOLD' in line or 'SEEDS' in line)):
            print(i,re.sub(r'([0-9a-f]{24,}|/home/\S+)','[hidden]',line))
w=refs(cite(1922))
for i in (1808,1810,1855):
    t=cite(i,w)
    for k,(p,h) in refs(t).items():
        if p.suffix in ('.py','.sh') and not re.search(r'private|held|secret|donor|trace.cuts',str(p),re.I):print('program name only',i,k,p.name)
adm=json.loads('\n'.join(cite(3029)))
ab=adm['AutoBot']
request=cite(1940,z)
for i,l in enumerate(request,1):
    if 'entry.py' in l or 'environment.py' in l: print('target software names',i,re.findall(r'entry.py|environment.py|A1|A2',l))
for name,e in ab.items():
    print('AutoBot',name,'citations',e['cited_at'])
    for role in ('entry','environment'):
        col=e[role+'_sha256']
        print('AutoBot',name,role,'path and digest match request lines',[i for i,l in enumerate(request,1) if col in l and e[role] in l])
    ck('AutoBot historical product token '+name,bool(re.fullmatch('[0-9a-f]{64}',e['products_sha256'])),True)
print('distinct historical product identities',len({e['products_sha256'] for e in ab.values()}))
print('controls comparison only')
for k,h in adm['original_controls'].items():
    if type(h) is str:print(k,'hash shape',bool(re.fullmatch('[0-9a-f]{64}',h)),'run_fb line',[n for n,l in enumerate(t_run,1) if h in l])
print('program links',[(k,v['sha256']==r[i][1]) for k,i in (('columns.py',13152),('fallback.py',216),('run_fb.py',13044)) for v in [adm['software_assembly'][k]]])
for k in (2839,2840):
    p,h=m[k]
    print('role pointer only',k,'selected role', 'NDP' if 'ndp' in str(p).lower() else 'other', 'file',p.name,'other custodian', 'cl858' in str(p))
