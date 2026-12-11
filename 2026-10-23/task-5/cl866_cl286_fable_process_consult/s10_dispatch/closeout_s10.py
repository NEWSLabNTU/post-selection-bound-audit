"""Compare the stopped pre-process attempt with its saved baseline."""
import ast,hashlib,json,stat
from pathlib import Path
R=Path(__file__).resolve().parent
T5=R.parents[1]
S9=T5/'cl286_noise_controls_execution/c849/s9_ack_contract_01'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
node=next(n for n in ast.parse((S9/'step0.py').read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name=='inventory')
exec(compile(ast.Module(body=[node],type_ignores=[]),str(S9/'step0.py'),'exec'))
old=json.loads((R/'local_records/STEP0.json').read_bytes())
rows=[]
for path,want in old['snapshots'].items():
    got=inventory(Path(path));rows.append(dict(property=path,expected=want,observed=got,match=want==got))
for item in old['candidate_members']:
    got=sha(item['path']);rows.append(dict(property=item['path'],expected=item['expected'],observed=got,match=got==item['expected']))
for path in (R/'AUTHORIZATION_S10_ACTIVE.json',R/'execution_records',S9/'future_records',S9/'future_ssh_records'):
    got=path.exists();rows.append(dict(property=str(path),expected=False,observed=got,match=not got))
out=dict(passed=all(x['match'] for x in rows),checks=rows,wrapper_process_created=False,remote_continuation_executed=False,reason='execution tool rejected before CreateProcess; no session returned')
with (R/'local_records/CLOSEOUT.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps(dict(passed=out['passed'],checks=len(rows),mismatches=[r['property'] for r in rows if not r['match']])))
raise SystemExit(not out['passed'])
