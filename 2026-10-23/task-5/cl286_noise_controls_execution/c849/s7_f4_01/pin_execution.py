from pathlib import Path
import hashlib,json,datetime
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=['native_driver.py','f4_guard.py','cl822_scope.py','f4_check.py','f4_predicates.py','run_s7.py','remote_readonly_probe.py','p14_upload_small_cl562.py','PLAN.json','SYNTHETIC_BASELINE.md','payload/PAYLOAD_MANIFEST.json','payload/RESOURCE_CONFIG.json']
pins={name:sha(R/name) for name in files}
members=json.loads((R/'payload/PAYLOAD_MANIFEST.json').read_bytes())
for name,expected in members.items():
    actual=sha(R/'payload'/name)
    if actual!=expected:raise ValueError('payload bytes differ: '+name)
    pins['payload/'+name]=actual
for name in pins:
    if name.endswith('.py'):compile((R/name).read_bytes(),str(R/name),'exec')
out=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pins=pins,compiled_python=sum(n.endswith('.py') for n in pins),manifest_members=len(members))
with (R/'records/EXECUTION_PINS.json').open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps(dict(pins={n:pins[n] for n in files},compiled_python=out['compiled_python'],manifest_members=len(members)),indent=2))
