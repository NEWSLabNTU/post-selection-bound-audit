"""Local static audit. Does not import, execute or exercise the supplied workflow."""
import ast,hashlib,json,re,zipfile
from pathlib import Path as P
D=P(__file__).resolve().parent
T=D.parent
sources={}
def h(b):return hashlib.sha256(b).hexdigest()
def check(k,x,y):
 print(k,'observed',x,'expected',y,flush=True)
 if x!=y:raise ValueError(k)
def original(name,pin):
 b=(T/name).read_bytes()
 check(name,h(b),pin)
 sources[name]=pin
 return b
def vals(raw):
 return {n.targets[0].id:n.value.value for n in ast.parse(raw).body if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)}
n='cl_mainline_next_after1314_20261217/'
r=original(n+'CLAIMS_NEXT_KEYAN10_AFTER_CL1314_r2.txt','1c0dbf0351b8c1333fafa80258357f5f18f754dc3b9012cd3c431c3eb07cef87').decode().splitlines()
check('receipt',r[-1],'RESULT: PASS')
body=original(n+'NEXT_KEYAN10_AFTER_CL1314_r2.md','8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36')
check('receipt digest',r[1].split()[-1],h(body))
a='cl1315_wf_first/'
old=json.loads(original(a+'CHAIN.json','d0d3621c6d580032b0ddeec32c377e97cea9f5aead458a624bb715211cbe1230'))
for k in ('C08','C10','C18','C41','C42','C43','C44'):
 b=original(*old['inputs'][k])
 if k=='C10':complete=json.loads(b)['complete']
for name in ('site_calls.py','adapter.py','native_provider.py','physical.py','same_pass.py','native_link.py','receipts.py'):
 original(a+name,old['files'][name])
base='cl1314_wf9_parent/'
files=json.loads(original(base+'CHAIN.json','908b246bdbf105f45b2199c6fef5707621d3556a2494ee7b1e3b6acabd89f9d8'))['files']
op=vals(original(base+'wf9/operator9.py',files['wf9/operator9.py']))
parent=vals(original(base+'wf9/parent.py',files['wf9/parent.py']))
c=vals((D/'cursor.py').read_bytes())
p=vals((D/'p5_cpu.py').read_bytes())
for k in ('PY','EXE','MANIFEST','WLIST'):check(k,p[k],op[k])
for k in ('STAGE','EXCLUDED'):check(k,c[k],op[k])
check('locator metadata',c['RELEASE'],parent['RH'])
check('WF9',c['WF9_START'],complete['start'])
check('P5',c['BUILD'],complete['build'])
pins={'cursor.py':'79433edbd7ef58c3bfc53df7100384238c7f0d4f2bb45c1cb540df0672b6f57c','origin.py':'690bc4b6fcf1d5e73652ac11e5045a00238fe92dc353b69c698bce49e7f8df0e','p5_cpu.py':'9261691b7544c8d4ba63df90c5eeeed52f845bf315e1af3784dd542f984d3061'}
first='cl1315_wf_cursor/'
original(first+'records/static.txt','6e9af94fd9d14a3128023bc9e8666edb1d08386db0f53744b5b8399a44b83372')
original(first+'audit.py','dc7a18eb1f4634ff34582f2f870760ee44114eb6ce67e0fae5e6d6dacd5b9b63')
before=original(first+'origin.py','552ee33d717c323842144b3b788b4241c5594f230d7c2b94d0706fc60f117dca')
after=(D/'origin.py').read_bytes()
prior=after.replace(b'def match_prenative_projection(self,t,rows):',b'def match_prenative_projection(self,t,rows,b):').replace(b'        b=t.seals[t.seed]'+bytes([10]),b'')
check('reverse exact two-line change',h(prior),h(before))
for k in ('__init__.py','cursor.py','p5_cpu.py'):
 original(first+k,h((D/k).read_bytes()))
check('diagnosis',h((D/'records/diagnose.txt').read_bytes()),'35246c950f5a662fec802ee1ee072d5a0bc578b86a0bebd73e29ca7e4ad355f1')
check('scope',h((D/'SCOPE.txt').read_bytes()),'d95c1d3a2ba18dc5f5cd49b1c4a9d8f4ce0314fe102094a36e5e6ca5deddaa11')
consumer=ast.parse((T/a/'site_calls.py').read_bytes())
defs={}
for name,digest in pins.items():
 b=(D/name).read_bytes()
 check(name,h(b),digest)
 tree=ast.parse(b,feature_version=(3,10))
 check(name+' static syntax',isinstance(tree,ast.Module),True)
 for node in ast.walk(tree):
  if isinstance(node,ast.FunctionDef):defs[node.name]=len(node.args.args)-1
for k in ['match_prenative_projection','claim_bound_scan_once','scene_once','sdc_validity_once','finish_exact']:
 sites=[x for x in ast.walk(consumer) if isinstance(x,ast.Call) and isinstance(x.func,ast.Attribute) and x.func.attr==k]
 check(k+' caller arity',[len(x.args) for x in sites],[defs[k]])
for name in ('__init__.py','INTERFACE.txt','audit.py','SCOPE.txt','diagnose.py','records/diagnose.txt','DELTA.diff','AUDIT.diff'):pins[name]=h((D/name).read_bytes())
log=next((P.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
on=False
print('own transcript',log.name,'first cursor request through audit invocation, tool text only, no nested expansions')
for i,line in enumerate(log.open(encoding='utf8'),1):
 if not on and 'Implement actual compatible cursor' in line:on=True;print('from',i)
 if not on:continue
 q=json.loads(line).get('payload',{})
 if q.get('type') not in ('custom_tool_call','function_call'):continue
 s=str(q.get('input',q.get('arguments','')))
 print(i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',s),'expected [] except scanner literals')
with (D/'CHAIN.json').open('xb') as f:
 f.write((json.dumps(dict(status='PC_ONLY_STATIC',files=pins,inputs=sources,authority=False),sort_keys=True,indent=1)+'\n').encode())
with zipfile.ZipFile(D/'REVIEW.zip','x',zipfile.ZIP_DEFLATED) as z:
 for name in ['CHAIN.json',*pins]:z.write(D/name,name)
with zipfile.ZipFile(D/'REVIEW.zip') as z:
 for name,d in pins.items():check('packed '+name,h(z.read(name)),d)
for name in ('CHAIN.json','REVIEW.zip','audit.py'):print(name,h((D/name).read_bytes()))
