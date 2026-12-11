"""Read-only fixed isolated E2E status; run through a new SSH stdin pipe."""
import json
from pathlib import Path
root=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d26_e2e_a2')
report={}
for rel in ('supervisor.exit.json','bootstrap/RESULT.json','run/FINAL.json','run/FAILED.json'):
    p=root/rel
    if p.is_file():report[rel]=json.loads(p.read_text())
for bid in ('isolated-tiny-01','isolated-tiny-02'):
    work=root/'run'/bid;one={}
    for label in ('dispatch','e_native'):
        p=work/(label+'.exit.json')
        if p.is_file():one[label+'_exit']=json.loads(p.read_text())
    p=work/'e_native_receipt.json'
    if p.is_file():
        x=json.loads(p.read_text());g=x.get('checker') or {}
        one['E']={k:x.get(k) for k in ('status','error','commit','actual_bytes','cohort_binding')}
        one['gate']={k:g.get(k) for k in ('targets_expected','targets_actual','missing_count','unexpected_count','duplicate_identity_count','unmapped_count','expected_ego_training_targets_present','scene_sdc_mappings_passed')}
    report[bid]=one
print(json.dumps(report,sort_keys=True))
