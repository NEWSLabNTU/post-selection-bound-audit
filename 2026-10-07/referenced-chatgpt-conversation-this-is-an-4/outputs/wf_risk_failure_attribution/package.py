"""Portable cached diagnosis delivery with per-member byte verification."""
from pathlib import Path
import json,zipfile,hashlib
r=Path(__file__).absolute().parent;destination=r.parent/'wf_risk_failure_attribution_v1.zip'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert json.loads((r/'results/delivery_audit.json').read_text())['passed']
files=[p for p in r.iterdir() if p.is_file() and p.suffix in ['.py','.md','.json','.html'] and p.name not in ['A_preview.json','B_preview.json']]
files += [r/'C_inputs.zip',r/'SOURCE_MANIFEST.json.gz']+list((r/'results').rglob('*.json'))+list((r/'results').rglob('*.csv'))
# Extra immutable query-inventory source tables omitted from the CPU packet.
extra={r.parent/'selection_conditioned/results/tables/risk_OOF_Top1.csv':'frozen_supplement/results/tables/risk_OOF_Top1.csv',r.parent/'selection_conditioned/development/WF_screening.json':'frozen_supplement/development/WF_screening.json'}
members={};total=0
with zipfile.ZipFile(destination,'w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
 for p in sorted(set(files)):
  n='wf_risk_failure_attribution/'+p.relative_to(r).as_posix();data=p.read_bytes();members[n]=hashlib.sha256(data).hexdigest();z.writestr(n,data,compress_type=zipfile.ZIP_STORED if p.name in ['C_inputs.zip','SOURCE_MANIFEST.json.gz'] else zipfile.ZIP_DEFLATED)
 for p,n in extra.items():
  n='wf_risk_failure_attribution/'+n;data=p.read_bytes();members[n]=hashlib.sha256(data).hexdigest();z.writestr(n,data)
 z.writestr('BUNDLE_SHA256_MANIFEST.json',json.dumps(members,indent=2))
with zipfile.ZipFile(destination) as z:
 assert len(z.namelist())==len(set(z.namelist()))
 for n,h in members.items():assert hashlib.sha256(z.read(n)).hexdigest()==h
delivery=dict(completed_cached_phase=True,D_pending_GPU=True,archive=str(destination),bytes=destination.stat().st_size,sha256=sha(destination),member_files=len(members),every_member_hash_verified=True,C_input_packet_byte_verified=True,original_registration_preserved=True,CPU_threads=1,no_model_refits=True,new_dangerous_supervision=0,confirmation_used=False,dependencies=['cross_backbone_risk_veto_validation_v1.zip','cross_backbone_selection_conditioned_validation_v1.zip'])
(r/'DELIVERY_MANIFEST.json').write_text(json.dumps(delivery,indent=2));print('DELIVERY_ARCHIVE_VERIFIED',delivery['bytes'],delivery['member_files'],delivery['sha256'])
