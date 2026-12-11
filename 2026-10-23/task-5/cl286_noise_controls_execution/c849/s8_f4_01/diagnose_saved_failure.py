"""Extract the first failure's existing evidence without invoking any acceptance or remote code."""
from pathlib import Path
import ast,hashlib,json,collections
here=Path(__file__).resolve().parent
case=here.parents[1]/'c849F4aS8'
rec=case/'records'
raw=(rec/'witness_g1.stdout.txt').read_text(encoding='utf8')
rows=[json.loads(x[len('F4_WITNESS '):]) for x in raw.splitlines() if x.startswith('F4_WITNESS ')]
assert len(rows)==1
w=rows[0]
source=here.parents[1]/'amendment04_revision12_candidate/amendment04/cl286_truth.py'
tree=ast.parse(source.read_text(encoding='utf8'))
fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run_truth_stage')
identity=next(n for n in ast.walk(fn) if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='identity')
calls=json.loads((rec/'native_calls.json').read_bytes())
out=dict(terminal=w['terminal'],spawns=w['spawns'],exit_checks=w['exit_checks'],source_identity_line=identity.lineno,
         source_identity_keys=[x.arg for x in identity.value.keywords],
         checker_identity_keys=['run_id','freeze_sha256','bindings_sha256','mode'],
         error=json.loads((rec/'native.after.json').read_bytes())['error'],
         native_calls=dict(collections.Counter(c['label'] for c in calls)),
         role_records={})
for role in ('A1','A2'):
    e=w['roles'][role]
    out['role_records'][role]=dict(durable_keys=sorted(e['acknowledged_record']),
        envelope_keys=sorted(e['envelope_record']),response_keys=sorted(e['ack_record']),
        acknowledgement_number=e['ack_record']['acknowledgement']['number'],
        receipt_status=e['status'],opens=e['opens'],closes=e['closes'],
        missing_durable_identity_keys=[k for k in out['checker_identity_keys'] if k not in e['acknowledged_record']])
out['first_unopened_role']=dict(role='A3',evidence=w['roles']['A3'])
out['source_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
out['witness_sha256']=hashlib.sha256((rec/'witness_g1.stdout.txt').read_bytes()).hexdigest()
with (here/'records/FIRST_FAILURE_DIAGNOSIS.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps({k:v for k,v in out.items() if k not in ('error','first_unopened_role')},indent=2))
