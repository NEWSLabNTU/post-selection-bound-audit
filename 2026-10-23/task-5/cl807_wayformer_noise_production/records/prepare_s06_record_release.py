"""Bind the already authorized exact 06 candidate, unchanged NAS source and authority record."""
from hashlib import sha256
import json
from pathlib import Path

task=Path(__file__).resolve().parents[1]
old=task/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06_NAS_r3.json'
assert sha256(old.read_bytes()).hexdigest()=='70e1bf3179990ee8c4b7e05584604203ed30af4f02d5b54b8b6239c90f7a5112'
doc=json.loads(old.read_bytes())
doc.update(status='approved',entry_sha256='a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c',
    approval_record='/tmp3/thsxw_wf/cl807/s06_production_r4/AUTHORITY_CL807_S06_RECORD_ONLY_r2.md',
    approval_record_sha256='c49c30aa304f999e9ec3654338dce94a30934890e1e61433eb86b261fdc23073',mtr_excess_action='record_only')
doc['training_control']=dict(binding_path='/tmp3/thsxw_wf/cl807/s06_production_r4/MTR_WATCH_BINDING_S06_RECORD_r4.json',
    binding_sha256='830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78',
    module_sha256='4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1')
out=task/'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(json.dumps(doc,sort_keys=True,indent=2)+'\n')
print('CL807_S06_APPROVED_RELEASE_SHA',sha256(out.read_bytes()).hexdigest())
files=['code/run_cl807_production_nas_r4.py','code/cl807_mtr_record_r4.py','code/cl807_nas_input_r1.py',
    'MTR_WATCH_BINDING_S06_RECORD_r4.json','AUTHORITY_CL807_S06_RECORD_ONLY_r2.md',
    'CLAIMS_AUTHORITY_CL807_S06_RECORD_ONLY_r2.txt',out.name]
with (task/'records/s06_record_r4_upload.sftp').open('x',encoding='utf-8',newline='\n') as f:
    for name in files:f.write('put "'+(task/name).as_posix()+'" /tmp3/thsxw_wf/cl807/s06_production_r4/'+Path(name).name+'\n')
