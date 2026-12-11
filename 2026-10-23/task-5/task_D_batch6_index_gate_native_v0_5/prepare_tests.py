"""Copy final wrapper modules into new package and freeze local test inputs."""
import hashlib,json,shutil
from pathlib import Path
from budget_inventory import registration_from_bytes,policy_gaps
H=Path(__file__).resolve().parent;P=H/'package'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if (P/'FILES.json').exists():raise RuntimeError('manifest already created')
for n in ('budget_inventory.py','preflight.py','shared_budget.py','frozen_bindings.py'):
    if (P/n).exists():raise RuntimeError('package module already exists: '+n)
    shutil.copyfile(H/n,P/n)
raw=(P/'inputs/BUDGET_INVENTORY_EFFECTIVE.json').read_bytes()
reg=registration_from_bytes(raw);inv=json.loads(raw);gaps=policy_gaps(inv['entries'],reg)
assert not gaps
with (H/'delivery/CLASSIFICATION_BINDING.json').open('x',encoding='utf-8') as f:
    json.dump({'registered_inventory_sha256':reg['inventory_sha256'],'entries':len(inv['entries']),
      'policy_gaps':gaps,'exclusions':[{'path':e['path'],'kind':e['kind'],'entry_sha256':reg['entries'][e['path']],
        'evidence':e['evidence'],'reason':e['reason'],'existing_main_sha256':e.get('frozen_binding',{}).get('main_sha256'),
        'current_content_verified':False} for e in inv['entries'] if e['kind'] not in ('AUTHORITY','WORKING_COPY')]},f,indent=2,ensure_ascii=False)
manifest={p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()}
with (P/'FILES.json').open('x',encoding='utf-8') as f:json.dump(manifest,f,indent=2,sort_keys=True);f.write('\n')
print(json.dumps({'files':len(manifest),'package_sha256':sha(P/'FILES.json'),'registered_entries':len(inv['entries']),'policy_gaps':len(gaps)}))
