from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[4]
mt=home.parent.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'_'+sys.argv[2]+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os,subprocess
name,pin=sys.argv[2:4]
target=home/(name+'.md')
tool=root/'cl958_reviewer_tools_v6/r3/gate_all.py'
code='9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'
ck('gate',sha(tool.read_bytes()),code)
ck('draft',sha(target.read_bytes()),pin)
args=[sys.executable,'-B',str(tool),str(target),'--t5',str(root),'--expect-sha',pin]
say('args',args)
r=subprocess.run(args,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
    env=dict(os.environ,PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'))
say(r.stdout.decode('utf8',errors='replace'))
say('returncode observed',r.returncode,'expected 0')
ck('gate after',sha(tool.read_bytes()),code)
ck('after',sha(src.read_bytes()),sys.argv[1])
if r.returncode: raise SystemExit(r.returncode)
a=target.with_name('CLAIMS_'+name+'.txt')
body=sha(target.read_bytes())
x=a.read_bytes()
lines=x.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('filled reference',[q for q in lines if q.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+body])
say('final',body,'claims',sha(x))
