"""Summarize the original, read-only observation of the existing 08 controller."""
from pathlib import Path
import json
D=Path(__file__).parent
lines=(D/'S08_STATUS_20261205_03_RAW.txt').read_text(encoding='utf-8-sig').splitlines()
rows=[json.loads(s.split(' ',1)[1]) for s in lines if s.startswith('CL788_S08_SEGMENTED_PROGRESS ')]
if len(rows)!=1:raise ValueError('one original 08 observation required')
r=rows[0];records=r['records'];f=r['formal'];marker=f.get('complete')
summary=dict(observed_at=r['at'],controller_alive=r['controller_alive'],initial_alive=r['initial_alive'],formal=f,
    formal_step=records.get('formal.step.json'),initial_terminal=records.get('initial.terminal.json'),formal_ready=records.get('S08_FORMAL_READY.json'),
    controller_terminal=records.get('S08_SCOPE.terminal.json'),delivery=records.get('DELIVERY.json'),seed07=r['seed07'],
    formal_index_matches_complete=bool(marker and f.get('INDEX.json',{}).get('sha256')==marker['ledger_sha256']))
with (D/'S08_STATUS_20261205_03_SUMMARY.json').open('x',encoding='utf-8') as out:json.dump(summary,out,indent=2,sort_keys=True);out.write('\n')
print(json.dumps(summary,sort_keys=True))
