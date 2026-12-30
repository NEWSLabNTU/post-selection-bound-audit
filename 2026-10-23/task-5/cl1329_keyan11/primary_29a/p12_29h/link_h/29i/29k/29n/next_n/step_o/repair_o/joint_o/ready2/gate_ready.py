from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[11]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
import os,sys,subprocess
gate=T/'cl958_reviewer_tools_v6/r3/commit_gate.py'
rules=gate.with_name('review_rules.py')
gh='784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'
rh='1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505'
name,h=sys.argv[1:]
ck('local draft',Path(name).name,name)
draft=D/name
receipt=D/('CLAIMS_'+draft.stem+'.txt')
ck('new receipt slot',receipt.exists(),False)
read(draft,h)
read(gate,gh)
read(rules,rh)
env=dict(os.environ,T5_ROOT=str(T),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
cmd=[sys.executable,'-B','-X','utf8',str(gate),str(draft),'--expect-sha',h]
print('command',cmd,flush=True)
ret=subprocess.run(cmd,env=env,cwd=gate.parent)
read(gate,gh)
read(rules,rh)
read(draft,h)
ck('v6 exit',ret.returncode,0)
data=receipt.read_bytes()
rec=data.decode('utf-8-sig').splitlines()
ck('binding',rec[1],'draft sha256 after fill: '+h)
ck('tail',rec[-1],'RESULT: PASS')
print('receipt SHA256',hashlib.sha256(data).hexdigest())
