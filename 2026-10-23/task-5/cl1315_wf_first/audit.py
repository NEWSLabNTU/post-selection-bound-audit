"""PC-only static provenance and syntax. No importing or running a candidate."""
from pathlib import Path as P
import json,ast,hashlib,sys,re,zipfile,difflib
D=P(__file__).resolve().parent
T=D.parent
def pin(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,v,w):
 print(k,'observed',v,'expected',w,flush=True)
 if v!=w:raise ValueError(k)
def new(n,b):
 with (D/n).open('xb') as f:f.write(b)
N=T/'cl_mainline_next_after1314_20261217'
doc=N/'NEXT_KEYAN10_AFTER_CL1314_r2.md'
rec=N/'CLAIMS_NEXT_KEYAN10_AFTER_CL1314_r2.txt'
check('claims',pin(rec),'1c0dbf0351b8c1333fafa80258357f5f18f754dc3b9012cd3c431c3eb07cef87')
check('dispatch',pin(doc),'8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36')
lines=rec.read_text(encoding='utf8').splitlines()
check('status',lines[-1],'RESULT: PASS')
check('receipt binding',lines[1].split()[-1],pin(doc))
inputs={}
for line in doc.read_text(encoding='utf8').splitlines():
 if re.match(r'C(0[89]|1[0-8]|4[1-46]|49) \| sha \|',line):
  k,_,f,d=line.split(' | ')
  p=T/f[3:]
  check(k,pin(p),d)
  inputs[k]=[p.relative_to(T).as_posix(),d]
old=T/'cl1314_wf_first'
j=T/'cl1314_keyan10'
base={n:old/n for n in ('adapter.py','physical.py','native_provider.py','receipts.py')}
base.update({'native_link.py':j/'r4/native_link.py','same_pass.py':T/'cl1311_keyan10/reading/r2/same_pass.py'})
pins={s.split('\t')[1]:s.split('\t')[0] for s in (j/'r4/READS.tsv').read_text(encoding='utf8').splitlines() if '\t' in s}
patch=[]
for n,p in base.items():
 ref=p.relative_to(T).as_posix()
 check(ref,pin(p),inputs['C12'][1] if n=='native_link.py' else pins[ref])
 patch.extend(difflib.unified_diff(p.read_text(encoding='utf8').splitlines(True),(D/n).read_text(encoding='utf8').splitlines(True),fromfile=ref,tofile='cl1315_wf_first/'+n))
new('DELTA.diff',''.join(patch).encode())
names=[*base,'site_calls.py','__init__.py']
for n in names:
 check('static syntax '+n,isinstance(ast.parse((D/n).read_bytes(),feature_version=(3,9)),ast.Module),True)
check('receipt code unchanged',pin(D/'receipts.py'),pin(old/'receipts.py'))
for n in ('native_link.py','physical.py'):
 check('no validity field in '+n,"'valid'" in (D/n).read_text(encoding='utf8'),False)
log=next((P.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
calls=[]
with log.open(encoding='utf8') as f:
 for i,line in enumerate(f,1):
  obj=json.loads(line);q=obj.get('payload',{})
  if 'Implement exact qualification order' in line and q.get('type') not in ('custom_tool_call','function_call'):calls=[]
  if q.get('type') in ('custom_tool_call','function_call'):
   s=q.get('input',q.get('arguments',''))
   calls.append([i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',str(s))])
print('own session tool text only, lexical scan through audit invocation, not nested tool expansion',log.name,calls)
new('CHAIN.json',(json.dumps(dict(inputs=inputs,files={n:pin(D/n) for n in names+['DELTA.diff','audit.py']},mode='PC static only, no authorization',excluded='use.py draft superseded by coordinator',pending='Actual authenticated per-seed issuer, nine validity-only cursor and permissions, coordinator use/bridge and pooling bindings; no site verification or candidate execution'),sort_keys=True,indent=1)+'\n').encode())
with zipfile.ZipFile(D/'REVIEW.zip','x',zipfile.ZIP_DEFLATED) as z:
 for n in names+['DELTA.diff','CHAIN.json','audit.py']:z.write(D/n,n)
for n in names+['CHAIN.json','REVIEW.zip','audit.py']:print(n,pin(D/n))
