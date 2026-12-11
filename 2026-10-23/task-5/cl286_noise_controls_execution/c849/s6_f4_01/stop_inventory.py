"""Save raw cause, original failure, before/after candidate hashes and unfinished scope."""
from pathlib import Path
import hashlib,json,ast
R=Path(__file__).resolve().parent;T5=R.parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for revision in (11,12):
    p=T5/('cl286_noise_controls_execution/amendment04_revision%d_candidate/amendment04/cl286_controller.py'%revision)
    lines=p.read_text(encoding='utf-8').splitlines()
    a=next(i for i,l in enumerate(lines) if l.startswith('def last_number('))
    b=next(i for i in range(a+1,len(lines)) if lines[i].startswith('def '))
    rows.append(dict(revision=revision,path=str(p),sha256=sha(p),start_line=a+1,source='\n'.join(lines[a:b])))
raw=(R/'SYNTHETIC_BASELINE.md').read_bytes()
before=json.loads((R/'records/STEP0.json').read_bytes())
result=dict(status='STOP_BEFORE_SEND',baseline_repr=repr(raw),failure=(R/'records/DESKTOP_CONTROLS.stdout.txt').read_text(encoding='utf-8-sig'),parsers=rows,step0=before,completed_checks=['bound source digests','candidate member identities at step0','desktop free capacity'],unfinished_checks=['desktop path checks (not reached)','remote preconditions','F4a','F4b','F4c','F4d','F4e','F4old','F4main'],ssh_invocations=0)
# Preserve a flat manifest of this round's existing files; no protected paths.
result['files']=[dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(R.rglob('*')) if p.is_file()]
with (R/'records/STOP_DIAGNOSIS.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps(dict(status=result['status'],baseline_repr=result['baseline_repr'],parsers=rows,inventory_files=len(result['files']),ssh_invocations=0),indent=2))
