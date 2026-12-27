"""Raw source lines only. T5 PC, no imports of candidate code."""
from pathlib import Path
import json
files=["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py","cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\compose.py","cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\01_s06_f3.in","cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\02_s06_score.in","cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\03_s07_f3.in","cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\04_s07_score.in"]
for p in files[:2]:
    print(p)
    for i,s in enumerate(Path(p).read_text('utf-8-sig').splitlines(),1):
        if '@REQUEST_SHA@' in s or 'set +e' in s:
            print(i,repr(s))
for name in files[2:]:
    body=json.loads(Path(name).read_bytes())
    print(name)
    original=Path(name).parent.parent/'review'/(Path(name).stem+'.worker.in')
    fields=[('old',json.loads(original.read_bytes())['UNISSUED_SCRIPT']),
            ('new',body['worker_template']),('launcher',body['launch_template'])]
    for label,raw in fields:
        for i,s in enumerate(raw.splitlines(),1):
            if '@REQUEST_SHA@' in s or 'set +e' in s:
                print(label,i,repr(s))
