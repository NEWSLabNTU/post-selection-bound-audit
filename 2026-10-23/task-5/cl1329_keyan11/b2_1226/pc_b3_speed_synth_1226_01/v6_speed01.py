from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit(1)
def read(p,h):
    check('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    check(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(rel,h,hc):
    p=T/rel
    c=read(p.with_name('CLAIMS_'+p.stem+'.txt'),hc)
    check('last line',c[-1],'RESULT: PASS')
    check('signed body',c[1],'draft sha256 after fill: '+h)
    return read(p,h)

import sys, subprocess,os
tools=[["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]
name, h, total = sys.argv[1:]
draft=D/name
dest=draft.with_name('CLAIMS_'+draft.stem+'.txt')
for p,s in tools:read(T/p,s)
read(draft,h)
check('occupied',dest.exists(),False)
x=subprocess.run([sys.executable,'-B','-X','utf8',str(T/tools[0][0]),str(draft),'--expect-sha',h],cwd=T,env=dict(os.environ,T5_ROOT=str(T),PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
print(x.stdout.decode('utf8','replace').rstrip(),flush=True)
for p,s in tools:read(T/p,s)
read(draft,h)
check('v6 rc',x.returncode,0)
check('receipt created',dest.is_file(),True)
r=dest.read_text(encoding='utf8').splitlines()
check('receipt first',r[0],'commit_gate v6 on '+str(draft))
check('receipt binds',r[1],'draft sha256 after fill: '+h)
check('file matches',sum(l.startswith('C') and ' sha ' in l and l.endswith('| MATCH') for l in r),int(total))
check('flags',r[-2],'flags: 0')
check('tail',r[-1],'RESULT: PASS')
print('new adjacent receipt SHA256',dest.relative_to(T),hashlib.sha256(dest.read_bytes()).hexdigest())
