from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3203": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3374": [
  "cl_mainline_coord_resume_20261226/takeover/P12_SUPERVISOR_29I.md",
  "6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa"
 ],
 "3375": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SUPERVISOR_29I.txt",
  "af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516"
 ],
 "3390": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py",
  "1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad"
 ],
 "3404": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

import ast
doc(3374)
for i in (3202,3203,3390,3404):
    l=raw(i)
    if i==3390:
        for j,s in enumerate(l,1):
            if 'owner(run)' in s or 'fdopen(' in s or 'os.dup' in s:print(i,j,s)
    if i==3404:
        nodes=ast.parse('\n'.join(l))
        for fn in nodes.body:
            if isinstance(fn,(ast.ClassDef,ast.FunctionDef)):
                print('interface',fn.name,fn.lineno,fn.end_lineno)
                if fn.name=='_audit':
                    for j in range(fn.lineno,fn.end_lineno+1):print(i,j,l[j-1])
        for j,s in enumerate(l,1):
            if any(a in s for a in ('addaudithook','_audit(', 'def owner(', 'run(origin', 'def _audit','supervis')):print('owner',j,s)
print('RESULT: PASS')
