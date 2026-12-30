from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='PREP_CARDS_AND_NONLABEL_ID_20261227'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
import subprocess
tool=root/'cl958_reviewer_tools_v6/r3/gate_all.py'
ck('tool',sha(tool.read_bytes()),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
doc=home/'CARD27_MT139_DESK_1227.md'
proof=home/('CLAIMS_'+doc.stem+'.txt')
ck('draft',sha(doc.read_bytes()),sys.argv[2])
ck('unissued',proof.exists(),False)
r=subprocess.run([sys.executable,'-B',str(tool),str(doc),'--t5',str(root),'--expect-sha',sys.argv[2]],cwd=root,env=dict(os.environ,PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
say(r.stdout.decode('utf-8','replace'))
say('rc observed',r.returncode,'expected',0)
ck('after',sha(src.read_bytes()),sys.argv[1])
ck('tool after',sha(tool.read_bytes()),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
if r.returncode:raise SystemExit(r.returncode)
h=sha(doc.read_bytes());x=proof.read_bytes();v=x.decode('utf-8-sig').splitlines()
ck('last',v[-1],'RESULT: PASS')
ck('sha in receipt',[l.split()[-1] for l in v if l.lower().startswith('draft sha256 after fill:')],[h])
say('final',h,'claims',sha(x))
