from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "3700": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "3701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "3725": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "3726": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "5126": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast
for i in (3700,3725):
    p,h=ref[str(i)]
    pair(T/p,h,ref[str(i+1)][1])
raw(3202)
raw(5126)
for leaf in ('job_g.py','old_g.py','pack_g_r2.py','receive_g_resume.py'):
    p=T/'cl1329_keyan11/four_tables_28g'/leaf
    ck('named program '+leaf,p.is_file(),True)
    b=p.read_bytes()
    print('snapshot',leaf,hashlib.sha256(b).hexdigest())
    t=ast.parse(b.decode('utf-8-sig'))
    print(leaf,[(a.name,a.lineno,a.end_lineno) for a in t.body if isinstance(a,(ast.ClassDef,ast.FunctionDef))])
print('ordinary candidate directory names only')
d=T/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l'
if d.is_dir():
    for p in d.iterdir():
        if p.suffix in ('.py','.md') or p.name.startswith('CLAIMS_'):print('candidate',p.name)
print('RESULT: PASS')
