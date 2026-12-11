"""Exercise exact target drive judge with a deliberately unrelated early refusal."""
import ast, hashlib, io, json, subprocess, sys
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
G=Path(__file__).resolve().parent
P=G.parents[2]/'cl770_cl417_eval_implementation/cl770_production_binding_fix_01'
tree=ast.parse((P/'target_recovery_cases.py').read_bytes())
names={'check','sha','ref','load','entry_arguments','drive'}
body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
case=G/'negative_judge_fixture'
for name in ['observations','registry','work']:(case/name).mkdir(parents=True,exist_ok=False)
marker=case/'original.txt';marker.write_text('preserve',encoding='utf-8')
calls=[]
def unrelated_failure(cmd,**kwargs):
 calls.append('unrelated preflight refusal; no scientific guard executed')
 kwargs['stdout'].write(b'{"status":"integrity_stop"}\n')
 kwargs['stderr'].write(b'UNRELATED_PREFLIGHT_FAILURE\n')
 return SimpleNamespace(returncode=2)
scope=dict(ROOT=P,sys=sys,Path=Path,json=json,hashlib=hashlib,redirect_stdout=redirect_stdout,
 subprocess=SimpleNamespace(run=unrelated_failure,DEVNULL=subprocess.DEVNULL),
 CASES={'bad_identity':('offline_reconcile',2,'integrity_stop')})
exec(compile(ast.Module(body=body,type_ignores=[]),str(P/'target_recovery_cases.py'),'exec'),scope)
manifest={'site':{'path':'generated-site','sha256':'a'*64},'operation':{'path':'generated-op','sha256':'b'*64},
 'source_lock_sha256':'c'*64,'preserve':[{'path':str(marker),'sha256':hashlib.sha256(marker.read_bytes()).hexdigest()}]}
capture=io.StringIO()
with redirect_stdout(capture):
 rc=scope['drive'](SimpleNamespace(case='bad_identity'),manifest,case,case/'work',{'operation_id':'never_reached'})
assert rc==0 and calls
result={'status':'FALSE_POSITIVE_REPRODUCED','driver_return':rc,'driver_output':capture.getvalue(),
 'substituted_process':calls,'scope':'Exact drive AST; subprocess result substituted, synthetic files only; no production or server run.'}
(G/'NEGATIVE_JUDGE_PROBE.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
