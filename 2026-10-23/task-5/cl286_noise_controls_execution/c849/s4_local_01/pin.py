from pathlib import Path
import hashlib,json,sys,datetime
D=Path(__file__).resolve().parent
files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [D/n for n in ('PLAN.md','observe_full.py','instrumentation.py','run_approved.py','preserve.py','OBSERVATION.diff','before.json')]}
value=dict(at=datetime.datetime.now().astimezone().isoformat(),interpreter=sys.executable,files=files)
with (D/'PIN.json').open('x') as f:json.dump(value,f,indent=2)
print(json.dumps(value,indent=2))
