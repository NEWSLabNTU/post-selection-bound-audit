from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import subprocess
tool=root/'cl958_reviewer_tools_v6/r3/gate_all.py'
ck('tool',sha(tool.read_bytes()),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
doc=rec/'HANDOFF_241_RESUME_12749.md'
proof=rec/('CLAIMS_'+doc.stem+'.txt')
ck('draft',sha(doc.read_bytes()),sys.argv[2])
ck('unissued',proof.exists(),False)
r=subprocess.run([sys.executable,'-B',str(tool),str(doc),'--t5',str(root),'--expect-sha',sys.argv[2]],
        cwd=root,env=dict(os.environ,PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'),
        stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
say(r.stdout.decode('utf-8','replace'))
say('rc observed',r.returncode,'expected',0)
ck('after',sha(src.read_bytes()),sys.argv[1])
if r.returncode:raise SystemExit(r.returncode)
h=sha(doc.read_bytes())
x=proof.read_bytes()
v=x.decode('utf-8-sig').splitlines()
ck('last',v[-1],'RESULT: PASS')
ck('sha in receipt',any(h in line.lower() for line in v),True)
say('final',h,'claims',sha(x))
