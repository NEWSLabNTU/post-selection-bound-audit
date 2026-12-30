"""Run the bound v6 gate once per new file. Copy the entire raw output to the local record."""
from pathlib import Path
from hashlib import sha256
import sys,subprocess,os
from datetime import datetime

src=Path(__file__).resolve()
here=src.parent
root=here.parents[3]
gate=root/'cl958_reviewer_tools_v6/r3/gate_all.py'
gate_sha='9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'
def digest(p):return sha256(p.read_bytes()).hexdigest()
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)

selfsha,name,want=sys.argv[1:]
print('PC document',datetime.now().astimezone().isoformat())
eq('script before',digest(src),selfsha)
eq('gate before',digest(gate),gate_sha)
eq('document name',name in ('PLAN_MTR_ROUTE_28H_r2.md','HANDOFF_MTR_28H.md'),True)
doc=here/name
receipt=here/('CLAIMS_'+doc.stem+'.txt')
eq('draft',digest(doc),want)
eq('receipt occupied',receipt.exists(),False)
cmd=[sys.executable,'-B',str(gate),str(doc),'--t5',str(root),'--expect-sha',want]
print(cmd,flush=True)
p=subprocess.run(cmd,cwd=root,env={**os.environ,'PYTHONIOENCODING':'utf-8'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
sys.stdout.buffer.write(p.stdout)
sys.stdout.buffer.flush()
eq('script after',digest(src),selfsha)
eq('gate after',digest(gate),gate_sha)
eq('gate_all exit',p.returncode,0)
eq('filled unchanged',digest(doc),want)
eq('adjacent receipt',receipt.is_file(),True)
lines=receipt.read_text('utf-8-sig').splitlines()
eq('receipt end',lines[-1],'RESULT: PASS')
eq('receipt binding',[s for s in lines if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+want])
print('DELIVERED',doc.name,digest(doc))
print('RECEIPT',receipt.name,digest(receipt))
