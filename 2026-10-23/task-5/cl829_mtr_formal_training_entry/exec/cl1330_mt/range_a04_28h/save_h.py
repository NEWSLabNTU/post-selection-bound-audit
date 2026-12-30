"""One exclusive output per authorized local action. No shell."""
from pathlib import Path
import os,sys,subprocess
from hashlib import sha256
from datetime import datetime
src=Path(__file__).resolve()
here=src.parent
root=here.parents[3]
gate=root/'cl958_reviewer_tools_v6/r3/gate_all.py'
selfhash,phase,arg=sys.argv[1:]
target={'plan':'plan_gate_r2.txt','first':'check_projection_h.txt','delivery':'delivery_gate_h.txt'}[phase]
out=(here/'records'/target).open('xb')
def log(*a):
    line=' '.join(map(str,a))
    out.write((line+'\n').encode('utf-8'));out.flush()
    print(line,flush=True)
def sha(p):return sha256(p.read_bytes()).hexdigest()
def eq(k,a,b):
    log(k,'observed=',a,'expected=',b)
    if a!=b:raise SystemExit(1)

log('phase',phase,datetime.now().astimezone().isoformat())
eq('recorder before',sha(src),selfhash)
if phase=='plan':
    file=here/'receipt_h_r2.py'
    expected='e305fc503ee9ea67bfb4368e5e677ae02d9099d627ba9a75e5ee1a6d45cb5547'
    args=[expected,'PLAN_MTR_ROUTE_28H_r2.md',arg]
elif phase=='first':
    file=here/'check_projection_h_r2.py'
    expected='cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65'
    args=[expected,'85dbb1c461028c9ccfa2ea258162fc6b9ca7ecd7964e12408463b2afa518ae58',arg]
else:
    file=gate
    expected='9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'
    doc=here/'DELIVERY_MTR_WOMD_28H.md'
    receipt=here/('CLAIMS_'+doc.stem+'.txt')
    eq('draft before',sha(doc),arg)
    eq('new receipt occupied',receipt.exists(),False)
    args=[str(doc),'--t5',str(root),'--expect-sha',arg]
eq('entry before',sha(file),expected)
command=[sys.executable,'-B','-X','utf8',str(file),*args]
log('argv',command)
p=subprocess.run(command,env={**os.environ,'PYTHONIOENCODING':'utf-8'},cwd=root,stdout=out,stderr=subprocess.STDOUT)
log('exit observed=',p.returncode,'expected=',0)
eq('entry after',sha(file),expected)
eq('recorder after',sha(src),selfhash)
if p.returncode:raise SystemExit(p.returncode)
if phase=='delivery':
    eq('filled unchanged',sha(doc),arg)
    eq('adjacent',receipt.is_file(),True)
    lines=receipt.read_text('utf-8-sig').splitlines()
    eq('binding',[line for line in lines if line.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+arg])
    eq('tail',lines[-1],'RESULT: PASS')
    log('document',doc.name,sha(doc))
    log('receipt',receipt.name,sha(receipt))
log('end',datetime.now().astimezone().isoformat())
out.close()
print(target,sha(here/'records'/target))
