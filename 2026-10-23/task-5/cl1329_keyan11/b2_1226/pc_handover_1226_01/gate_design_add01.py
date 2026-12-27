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

import os, sys, subprocess
tools=[["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]
draft=D/'ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md'
expected='df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4'
dest=draft.with_name('CLAIMS_'+draft.stem+'.txt')
for path,h in tools: read(T/path,h)
rows=read(draft,expected)
check('new adjacent receipt already present',dest.exists(),False)
check('number of plan rows for original properties',[line.split('|')[1].strip() for line in rows if '| checks/p' in line],['2','3','4','15'])
check('n of source claims',sum(' | sha | T5' in line for line in rows),21)
check('scope of action',[line for line in rows if line.startswith('Action:')],['Action: none'])
x=subprocess.run([sys.executable,'-B','-X','utf8',str(T/tools[0][0]),str(draft),'--expect-sha',expected],cwd=T,env=dict(os.environ,T5_ROOT=str(T),PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
print(x.stdout.decode('utf8','replace'),end='',flush=True)
for path,h in tools: read(T/path,h)
read(draft,expected)
check('v6 rc',x.returncode,0)
check('receipt created',dest.is_file(),True)
r=dest.read_text(encoding='utf8').splitlines()
check('receipt first line',r[0],'commit_gate v6 on '+str(draft))
check('receipt hash binding',r[1],'draft sha256 after fill: '+expected)
check('receipt claim total',r[2],'claims: 22 (deferred to executor: 0)')
check('receipt matched file claims',sum(l.startswith('C') and ' sha ' in l and l.endswith('| MATCH') for l in r),21)
check('receipt flag count',r[-2],'flags: 0')
check('receipt tail',r[-1],'RESULT: PASS')
print('new adjacent receipt SHA256',dest.relative_to(T),hashlib.sha256(dest.read_bytes()).hexdigest())
