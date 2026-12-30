from pathlib import Path
import sys,hashlib,re,json,traceback
from datetime import datetime,timezone,timedelta
src=Path(__file__).resolve()
rec=src.parent
base=rec.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
desk=root/'cl_mainline_coord_resume_20261226/takeover'
mt=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
record=(rec/(src.stem+'.txt')).open('x',encoding='utf-8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=record)
def out(*x):print(*x,file=record,flush=True)
def sha(data):return hashlib.sha256(data).hexdigest()
def check(key,observed,expected):
    out(key,'observed',observed,'expected',expected)
    if observed!=expected:raise SystemExit(2)
def bound(f,h):
    check(f.name+' present',f.is_file(),True)
    data=f.read_bytes()
    check(f.name+' digest',sha(data),h)
    return data.decode('utf-8-sig').splitlines()
def receipt(f,h,docsha):
    v=bound(f,h)
    check(f.name+' last',v[-1] if v else None,'RESULT: PASS')
    selected=[line for line in v if re.search(r'(?<![a-f0-9])'+docsha+r'(?![a-f0-9])',line,re.I)]
    check(f.name+' binds dispatch',bool(selected),True)
    for line in selected:out('receipt field',re.sub(r'(?:[A-Z]:[\\/]|/home/|/mnt/)\S+','[path]',line,re.I)[:200])
def end():check('script after',sha(src.read_bytes()),sys.argv[1])
check('script before',sha(src.read_bytes()),sys.argv[1])
out('PC Taipei',datetime.now(timezone(timedelta(hours=8))).isoformat())

import os,subprocess
gate=root/'cl958_reviewer_tools_v6/r3/gate_all.py'
doc=base/'HANDOFF_MTR_WOMD_A04_28D.md'
want='de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9'
check("draft before",sha(doc.read_bytes()),want)
check("gate_all before",sha(gate.read_bytes()),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
claims=base/('CLAIMS_'+doc.stem+'.txt')
check('new receipt path clear',claims.exists(),False)
cmd=[sys.executable,'-B',str(gate),str(doc),'--t5',str(root),'--expect-sha',want]
out('command',cmd)
res=subprocess.run(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env={**os.environ,'PYTHONIOENCODING':'utf-8'})
out('raw gate output follows')
record.flush()
record.buffer.write(res.stdout);record.buffer.flush()
out('gate_all exit observed',res.returncode,'expected',0)
if res.returncode: 
    end()
    raise SystemExit(res.returncode)
check('gate_all after',sha(gate.read_bytes()),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
check('delivered no time substitution',sha(doc.read_bytes()),want)
check('adjacent receipt present',claims.is_file(),True)
b=claims.read_bytes()
lines=b.decode('utf-8-sig').splitlines()
check('receipt last',lines[-1],'RESULT: PASS')
check('bind filled',('draft sha256 after fill: '+want) in lines,True)
out('ADMIN',doc.name,sha(doc.read_bytes()))
out('ADMIN',claims.name,sha(b))
end()
