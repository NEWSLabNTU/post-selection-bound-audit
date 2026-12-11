from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=json.loads((R/'records/STEP0.json').read_bytes())
rows=[dict(path=r['path'],expected=r['observed'],observed=sha(Path(r['path']))) for r in before['candidate_members']]
for row in rows:row['match']=row['expected']==row['observed']
original=json.loads((R.parent/'s6_f4_01/records/STOP_DIAGNOSIS.json').read_bytes())
preserved=[]
for row in original['files']:
    p=R.parent/'s6_f4_01'/row['path']
    preserved.append(dict(path=str(p),expected=row['sha256'],observed=sha(p),match=sha(p)==row['sha256']))
pins=json.loads((R/'records/EXECUTION_PINS.json').read_bytes())['pins']
pin_rows=[dict(path=n,expected=s,observed=sha(R/n),match=sha(R/n)==s) for n,s in pins.items()]
controls=json.loads((R/'records/DESKTOP_CONTROLS.json').read_bytes())
contract=[json.loads(line) for line in (R/'records/CONTRACT.stdout.txt').read_text(encoding='utf-8-sig').splitlines() if line.strip()]
summary=dict(candidate_unchanged=all(r['match'] for r in rows),candidate_members=rows,s6_preserved=preserved,execution_pins=pin_rows,
    desktop_checks=sum('check' in r for r in controls['rows']),desktop_passed=controls['passed'],
    contract_checks=sum('check' in r for r in contract),contract_dispositions=[r for r in contract if 'full_disposition' in r],
    python_returns={n:(R/'records'/(n+'.exit.txt')).read_text(encoding='utf-8-sig').strip() for n in ('STEP0','PREPARE_DESKTOP','DESKTOP_CONTROLS','BUILD_PAYLOAD','CONTRACT','PIN_EXECUTION','RUN_S7')},
    ssh_before=json.loads((R/'ssh_records/00_nvidia_smi.before.json').read_bytes()),ssh_after=json.loads((R/'ssh_records/00_nvidia_smi.after.json').read_bytes()),
    ssh_stderr=(R/'ssh_records/00_nvidia_smi.stderr.txt').read_text(),ssh_record_files=sorted(p.name for p in (R/'ssh_records').iterdir()))
with (R/'records/CLOSEOUT.json').open('x',encoding='utf-8') as f:json.dump(summary,f,indent=2)
print(json.dumps({k:summary[k] for k in ('candidate_unchanged','desktop_checks','desktop_passed','contract_checks','contract_dispositions','python_returns','ssh_after','ssh_stderr','ssh_record_files')},indent=2))
assert all(r['match'] for r in rows+preserved+pin_rows)
