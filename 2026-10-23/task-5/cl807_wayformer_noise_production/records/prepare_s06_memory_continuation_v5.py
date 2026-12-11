"""Prepare a new continuation release while preserving the original prediction identity."""
from hashlib import sha256
import json
from pathlib import Path

task=Path(__file__).resolve().parents[1]
raw=(task/'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json').read_bytes()
assert sha256(raw).hexdigest()=='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'
old=json.loads(raw)
lines=(task/'records/CL807_S06_RESUME_MEMORY_PREFLIGHT_01_RAW.txt').read_text(encoding='utf-8-sig').splitlines()
site=json.loads(next(s.split(' ',1)[1] for s in lines if s.startswith('CL807_S06_RESUME_MEMORY_PREFLIGHT_01 ')))
assert site['eligible'] and site['partial_committed_pairs']==524 and len(site['finished_shares'])==9
stage='/tmp3/thsxw_wf/cl807/s06_resume_memory_v5'
remaining=[r for r in old['shares'] if r[0]+'_a'+str(r[1])+'_'+r[2] not in site['finished_shares']]
assert len(remaining)==11 and remaining[0]==['N1b',0,'S']
doc=dict(schema='cl807-continuation-v5',seed=20261006,status='owner_authorized',
    prediction_release='/tmp3/thsxw_wf/cl807/s06_production_r4/PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json',
    prediction_release_sha256='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23',
    prediction_entry='/tmp3/thsxw_wf/cl807/s06_production_r4/run_cl807_production_nas_r4.py',
    prediction_entry_sha256='a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c',
    wrapper_sha256='951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1',
    admission_sha256='a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449',
    authorization_source_sha256='4bf233f648d0b40872379061fc62cdc2308b5516fd36bb9029ef63921ba04b1b',
    fixed_baseline_sha256='07b257758b49a2c3ed771a6bb164e4e11f7f59ca317d88748c13e82d404675eb',
    minimum_free_bytes=28414312448,attempt_directory=stage+'/attempt01',
    already_completed=site['finished_shares'],reuse_partial_share='N1b_a0_S',reuse_partial_windows=524,
    remaining_shares=remaining,NAS_input=old['nas_input'],mtr_excess_action='record_only',
    lineage_rule='Original r4 prediction headers identify unchanged scientific input/output identity; this new release and per-operation execution records identify the v5 caller and memory-admission overlay. Old code/release/header digests are not rewritten.')
path=task/'CONTINUATION_S06_MIG_MEMORY_v5.json'
with path.open('x',encoding='utf-8',newline='\n') as f:f.write(json.dumps(doc,sort_keys=True,indent=2)+'\n')
print('CL807_MEMORY_CONTINUATION_SHA',sha256(path.read_bytes()).hexdigest())
files=['code/run_cl807_resume_memory_v5.py','code/cl807_mig_memory_admission_v5.py',path.name,
       'records/INCOMING_S06_MEMORY_ADMISSION_AUTHORIZATION.txt']
with (task/'records/s06_resume_memory_v5_upload.sftp').open('x',encoding='utf-8',newline='\n') as f:
    f.write('mkdir '+stage+'\n')
    for name in files:f.write('put "'+(task/name).as_posix()+'" '+stage+'/'+Path(name).name+'\n')
