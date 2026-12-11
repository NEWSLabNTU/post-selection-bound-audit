from pathlib import Path
import ast,json,hashlib
D=Path(__file__).resolve().parent
load=lambda n:json.loads((D/n).read_bytes())
old_path=D.parent.parent/'amendment04_revision12_candidate/amendment04/tests/test_capacity_revision12.py'
old=ast.parse(old_path.read_text());new=ast.parse((D/'observe_full.py').read_text())
def normalize(function):
    if function.name=='exercise_child':
        function.body=[n for n in function.body if not(isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='record_receipt')]
    return ast.dump(function,include_attributes=False)
old_functions={n.name:normalize(n) for n in old.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
new_functions={n.name:normalize(n) for n in new.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
old_main=[n for n in old.body if isinstance(n,ast.If)][-1].body
new_main=[n for n in new.body if isinstance(n,ast.If)][-1].body[-1].body
same_main=ast.dump(ast.Module(body=old_main,type_ignores=[]))==ast.dump(ast.Module(body=new_main,type_ignores=[]))
checks=[]
for line in (D/'stdout.txt').read_text(encoding='utf-8',errors='replace').splitlines():
    if line.startswith('{"case":'):
        r=json.loads(line);checks.append(r)
loaded=load('loaded.json');before=load('before.json');pins=load('PIN.json')
identities=[dict(path=r['path'],expected=before[r['path']],observed=r['sha256']) for r in loaded['modules']]
pin_matches={n:hashlib.sha256((D/n).read_bytes()).hexdigest()==v for n,v in pins['files'].items()}
ops=load('operations.json')
receipts={n:load('ipc_'+n+'.json') for n in ('C_low','C_over_budget','C_ENOSPC','C_dual_failure')}
result=dict(comparisons=len(checks),mismatches=[r for r in checks if r['observed']!=r['expected']],functions_identical=old_functions==new_functions,main_cases_identical=same_main,identities=identities,pins_unchanged=pin_matches,returncode=load('RETURN.json')['returncode'],stderr_bytes=(D/'stderr.txt').stat().st_size,case_status={n:r['status'] for n,r in receipts.items()},real_link_successes=sum(r['operation']=='os.link' and r['outcome']=='returned' for r in ops),operation_exceptions=[r for r in ops if r['outcome']=='raised'],preservation=load('after.json'),checks=checks)
result['passed']=bool(checks) and not result['mismatches'] and result['functions_identical'] and same_main and all(pin_matches.values()) and all(r['expected']==r['observed'] for r in identities) and result['returncode']==0 and result['stderr_bytes']==0 and result['preservation']['passed']
with (D/'VERIFICATION.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps({k:v for k,v in result.items() if k not in ('checks','operation_exceptions')},indent=2))
raise SystemExit(0 if result['passed'] else 1)
