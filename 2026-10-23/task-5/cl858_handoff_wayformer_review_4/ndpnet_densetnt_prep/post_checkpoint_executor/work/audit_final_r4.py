import hashlib,json
from pathlib import Path
w=Path(__file__).parent
p=w/'final_evidence_r4/native/readback_118_r3.jsonl'
rows=[json.loads(x) for x in p.read_text().splitlines()]
assert len(rows)==5858 and len({r['window_id'] for r in rows})==5858
changed=[dict(window_id=r['window_id'],changed_slots=r['diagnostic']['changed_slots'],crossing=r['diagnostic']['baseline_membership_changed']) for r in rows if r['diagnostic']['changed_slots']]
assert len(changed)==2 and not any(r['crossing'] for r in changed)
print('CHANGED_WINDOWS',json.dumps(changed))
names=['records/tie_readback_118.txt','records/tie_rehearsal_118.txt','records/tie_rejections_118.txt','records/finish_recovery_118_r4.txt','final_evidence_r4/native/readback_118_r3.jsonl','final_evidence_r4/native/readback_118_r3_summary.json','final_evidence_r4/manifest.json']
for name in names:print('EVIDENCE_SHA',name,hashlib.sha256((w/name).read_bytes()).hexdigest())
