from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[22]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import ast,json,re
root=T/'cl1329_keyan11/ndp_s5_port'
L=root/'l241'
code=root/'nl04/code'
rel='tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'
parent=raw(7896)
print('handover correspondence',[(n,l.split(' | ')[0],l.split(' | ')[-1]==ref['7896'][1]) for n,l in enumerate(raw(7888),1) if 'parent30.py' in l and ' | sha | ' in l])
def sha(b):return hashlib.sha256(b).hexdigest()
def adm(path):
    b=path.read_bytes()
    print('administrative',path.name,sha(b))
    return b.decode('utf-8-sig')
def mask(s):
    s=re.sub(r'(?i)\b[a-f0-9]{32,}\b','<held>',s)
    s=re.sub(r'(?i)(?:[a-z]:[\\/]|/(?:root|mnt|data|home|tmp|opt|scratch|var|srv|dev|proc|usr)/)[^\s;\'"]*','<root>',s)
    return re.sub(r'(?i)(?:[a-z0-9_.-]+[\\/]){2,}[a-z0-9_./\\-]+','<relative>',s)[:280]
pin=next(ast.literal_eval(e.value) for e in ast.parse('\n'.join(parent)).body if isinstance(e,ast.Assign) and e.targets[0].id=='REF_SHA')
f=adm(code/'FILES.json')
a=json.loads(f)
print('manifest shape',type(a).__name__,len(a))
for leaf,h in (('ledger_refs.json',pin),('parent30.py',ref['7896'][1])):
    r=rel+leaf
    print('entry',leaf,'count',f.count(r),'bound digest occurrences',f.count(h),'context shape')
    m=f.find(r)
    if m>=0:
        print('shape',leaf,re.sub(r'(?i)[a-z0-9_/.-]{6,}','#',f[max(0,m-48):m+len(r)+95]))
for name in ['build241.py','build_p01_run01.txt','p01_SHA256SUMS.txt','run_p01.template.sh','p01_call01.txt','p01b_call01.txt','run_p01b.sh']:
    p=L/name
    print('named file',name,'at l241',p.is_file())
    if not p.is_file():continue
    li=adm(p).splitlines()
    if name=='build241.py':
        for n,s in enumerate(li,1):
            if n==11 or 22<=n<=31:print('build',n,mask(s))
    elif name.startswith('run_'):
        for n,s in enumerate(li,1):
            if (name=='run_p01.template.sh' and n in (8,39,44)) or re.search(r'^(?:export )?R=|SUMS_OK|[ /]python[0-9. ]|^\s*cd |[$][{]?R[}]?/code',s):
                print('script',name,n,mask(s))
    elif name.endswith('_call01.txt'):
        for n,s in enumerate(li,1):
            if 'SUMS_OK' in s or re.match(r'(?i)^(?:R|root|cwd|workdir|same_root)(?:\b|[:=])',s.strip()):
                print('admin marker',name,n,'SUMS_OK' if 'SUMS_OK' in s else 'root field')
    elif name=='build_p01_run01.txt':
        for n,s in enumerate(li,1):
            if n<=18:print('build output shape',n,re.sub(r'\S{14,}','<str>',mask(s)))
    else:
        for n,s in enumerate(li,1):
            if any(x in s for x in ('ledger_refs.json','parent30.py','FILES.json','code.','run_p01')): print('sums line',n,[x for x in ('ledger_refs.json','parent30.py','FILES.json','code.','run_p01') if x in s],r'code/' in s)
        print('sums structure',len(li),[re.sub(r'\S{12,}','<str>',mask(s)) for s in li[:3]])
print('Format and line locations only; no extraction, ledger or execution. Restricted paths and component pins not printed.')
print('RESULT: PASS')
