"""Local S9 preservation and delivery inventory; no network or candidate execution."""
import ast,hashlib,json,stat
from pathlib import Path
R=Path(__file__).resolve().parent
P=R.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source=(R/'step0.py').read_text(encoding='utf8')
node=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='inventory')
exec(compile(ast.Module(body=[node],type_ignores=[]),str(R/'step0.py'),'exec'))
before=json.loads((R/'records/STEP0.json').read_bytes())
rows=[]
for name,old in before['snapshots'].items():
    root=(R.parent/name) if name.startswith('s') else P/name
    current=inventory(root)
    rows.append(dict(property='prior tree '+name,expected=old,observed=current,match=old==current))
for row in before['candidate_members']:
    current=sha(Path(row['path']))
    rows.append(dict(property=row['path'],expected=row['expected'],observed=current,match=row['expected']==current))
frozen=json.loads((R/'ACCEPTANCE_PINS.json').read_bytes())
for name,want in frozen.items():
    current=sha(R/name)
    rows.append(dict(property='acceptance source '+name,expected=want,observed=current,match=want==current))
passed=all(r['match'] for r in rows)
out=dict(preservation_ok=passed,checks=rows,full_F4_completed=False,
         prior_contract=json.loads((R/'records/ACK_CONTRACT_RESULT.json').read_bytes()) if (R/'records/ACK_CONTRACT_RESULT.json').exists() else None,
         acceptance=json.loads((R/'records/ACCEPTANCE_RESULT.json').read_bytes()) if (R/'records/ACCEPTANCE_RESULT.json').exists() else None)
with (R/'records/CLOSEOUT.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps(dict(preservation_ok=passed,checks=len(rows),false=[r['property'] for r in rows if not r['match']])))
raise SystemExit(not passed)
