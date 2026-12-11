import ast, hashlib, json, re, subprocess, sys
from pathlib import Path
G=Path(__file__).resolve().parent
T5=G.parents[2]
P=T5/'cl770_cl417_eval_implementation/cl770_production_binding_fix_01'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p): return json.loads(p.read_bytes())
lock=load(P/'PRODUCTION_SOURCE_LOCK_r3.json')
manifest=load(P/'DELIVERY_MANIFEST_PRODUCTION_RECOVERY_01.json')
baseline=load(P/'records/baseline.json')['copies']
checked=[]
for kind, rows in [('sources',lock['sources']),('tools',lock['tools']),('manifest',manifest['files'])]:
 for name,row in rows.items():
  wanted=row['sha256'] if isinstance(row,dict) else row
  actual=digest(P/name)
  assert actual==wanted,(name,actual,wanted)
  checked.append([kind,name,actual])
changed=[]
for name,row in baseline.items():
 assert digest(T5/row['path'])==row['sha256']
 if digest(P/name)!=row['sha256']: changed.append(name)
assert sorted(changed)==['formal_contract.py','formal_phases.py']
receipts=[]
for name in manifest['files']:
 if name.startswith('CLAIMS_'):
  stem=re.sub(r'_\d+$','',name[7:-4])
  lines=(P/name).read_text(encoding='utf-8-sig').splitlines()
  assert lines[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+digest(P/(stem+'.md')) in lines
  receipts.append(name)
rows=(P/'records/diagnostic.stdout.txt').read_text().splitlines()
cases=[r for r in rows if ' observed=' in r]
assert len(cases)==15
for line in cases:
 m=re.fullmatch(r'(\w+) observed=(.*?) expected=(.*?) preserved=True no_formal_outputs=True',line)
 assert m and m[2]==m[3],line
# Run exact fault_worker under the declared isolated interpreter mode, without
# admit(), target I/O, production imports or the parent process.
code='''import ast,json,sys
from pathlib import Path
p=Path(sys.argv[1]);t=ast.parse(p.read_bytes())
n=next(x for x in t.body if isinstance(x,ast.FunctionDef) and x.name=="fault_worker")
scope={};exec(compile(ast.Module(body=[n],type_ignores=[]),str(p),"exec"),scope)
try: scope["fault_worker"](None,None,None,None)
except ModuleNotFoundError as e:
 print(json.dumps({"exception":type(e).__name__,"module":e.name,"isolated":sys.flags.isolated}));sys.exit(0 if e.name=="formal_phases" else 2)
raise AssertionError("unexpectedly imported production code")
'''
probe=subprocess.run([sys.executable,'-I','-B','-X','utf8','-c',code,str(P/'target_recovery_cases.py')],capture_output=True,text=True,cwd=P)
assert probe.returncode==0,(probe.stdout,probe.stderr)
result={'status':'BYTE_AUDIT_PASS_TARGET_IMPORT_DEFECT_REPRODUCED','source_count':len(lock['sources']),
 'manifest_count':len(manifest['files']),'changed':changed,'diagnostic_cases':len(cases),
 'receipts':receipts,'isolation_probe':json.loads(probe.stdout),'checked':checked,
 'probe_scope':'Exact fault_worker AST first import on local Python -I; no claim of 241 execution.'}
(G/'AUDIT_RECOVERY.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
# Fresh copy: never rerun the harness in the delivered evidence directory.
clone=G/'diagnostic_copy'
for name in [*lock['sources'],'diagnose_reentry.py','records/baseline.json','records/diagnostic_plan.json']:
 dst=clone/name;dst.parent.mkdir(parents=True,exist_ok=True)
 with dst.open('xb') as f:f.write((P/name).read_bytes())
cmd=[sys.executable,'-I','-B','-X','utf8',str(clone/'diagnose_reentry.py'),'--plan',str(clone/'records/diagnostic_plan.json'),
 '--plan-sha','4fd2afd73a1c3b99f9d8ad2465fea4842fc12e52f5b3c6f9e377307a6a835495']
r=subprocess.run(cmd,capture_output=True,text=True)
(G/'DIAGNOSTIC_RERUN.stdout.txt').write_text(r.stdout,encoding='utf-8')
(G/'DIAGNOSTIC_RERUN.stderr.txt').write_text(r.stderr,encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='checked'},indent=2))
print('diagnostic_rerun_rc',r.returncode)
assert r.returncode==0,r.stderr
