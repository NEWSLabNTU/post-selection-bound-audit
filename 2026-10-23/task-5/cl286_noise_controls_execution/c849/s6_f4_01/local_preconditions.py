from pathlib import Path
import json,shutil,sys
D=Path(__file__).resolve().parent
free=shutil.disk_usage(D).free
step=json.loads((D/'records/STEP0.json').read_bytes())
row=dict(desktop_free_bytes=free,required_minimum_bytes=80000000000,passed=free>=80000000000,python=sys.executable,version=sys.version,bindings=len(step['bindings']),candidate_identities=len(step['candidate_members']),step0_passed=step['passed'])
with (D/'records/LOCAL_PRECONDITIONS.json').open('x') as f:json.dump(row,f,indent=2)
print(json.dumps(row));raise SystemExit(not row['passed'])
