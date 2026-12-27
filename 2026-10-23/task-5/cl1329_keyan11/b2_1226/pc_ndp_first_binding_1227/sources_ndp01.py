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
doc=pair(A/'DISPATCH_NDP_FIRST_BINDING_PC_20261227.md','20dd18416efa7cd12e81b108c5fd5ad0745f79500e36504f0c84a8dc24fc0560','467c938f56000bf3a449d9554b5e74ff4fb3ddbd5119a832e4adbd038fa14777')
import json
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
names='C463 C480 C481 C13004 C13044 C13098 C13117 C13119 C13120 C13152 C216 C225 C337 C201'.split()
parts={k:read(*pins[k]) for k in names}
for k,c in [('C480','C481'),('C13119','C13120')]:
    ck(c+' binding',parts[c][1],'draft sha256 after fill: '+pins[k][1])
    ck(c+' tail',parts[c][-1],'RESULT: PASS')
manifest=json.loads('\n'.join(parts['C463']))
for k in ('C13044','C13152','C216'):
    p,h=pins[k]
    ck(k+' assembly',manifest['software_assembly'][p.name]['sha256'],h)
inventory=json.loads('\n'.join(parts['C13117']))
ck('columns provenance',manifest['base_column_checklist_sha256'],pins['C13117'][1])
ck('fold source reference',manifest['original_controls']['fold_function'],inventory['fold_program_from_C04'])
ck('draw reference',manifest['original_controls']['matrix'],inventory['matrix'])
ck('reference cited in producer of old table',inventory['fold_program_from_C04'] in parts['C13004'][67],True)
for key,lo,hi in [('C13098',227,249),('C13098',327,350),('C13098',393,415),('C13004',617,636),('C13004',921,925),('C13044',16,33),('C13044',75,113),('C13152',1,32),('C13152',149,175)]:
    for i in range(lo,hi+1):
        s=parts[key][i-1]
        if key=='C13152' and 'DenseTNT' in s: continue
        print(key,i,s)
print('NDPNet first references only',manifest['NDPNet']['20261006'])
print('first paths cited only',next(r['files_for_review'] for r in inventory['rows'] if r['model']=='NDPNet' and str(r['seed'])=='20261006'))
print('No imports of old software. Nothing resolved from historical citations.')
