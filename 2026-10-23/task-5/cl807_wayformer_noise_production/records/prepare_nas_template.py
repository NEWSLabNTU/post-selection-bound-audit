"""Bind the prepared NAS locator and candidate; retain a non-approved release."""
from hashlib import sha256
import json
from pathlib import Path

task=Path(__file__).resolve().parents[1]
old=task/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06_MTR_r2.json'
if sha256(old.read_bytes()).hexdigest()!='159395f5407aa20898a86b4f5b99ba5361c0a2b66ae2e19022ae2562c6c67537':raise ValueError('old release template changed')
doc=json.loads(old.read_bytes())
doc['entry_sha256']='07e312a884b2d03f65f1dacaa4e26d0569560f6434ca1698b442962bbf8ac9dc'
doc['nas_input']=dict(binding_path='/tmp3/thsxw_wf/cl807/s06_nas_input_prep/NAS_INPUT_BINDING_S06_r1.json',
    binding_sha256='623a916e127b23997522e5463b2441dc1a54faa0ddf8bbaa46250585025ef485',
    module_sha256='e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1')
assert doc['status']=='DRAFT_NOT_RELEASED' and doc['approval_record'] is None and doc['approval_record_sha256'] is None
out=task/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06_NAS_r3.json'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(json.dumps(doc,sort_keys=True,indent=2)+'\n')
print('CL807_NAS_TEMPLATE_SHA',sha256(out.read_bytes()).hexdigest())
files=['code/run_cl807_production_nas_r3.py','code/cl807_nas_input_r1.py','code/cl807_mtr_control_r1.py',
       'NAS_INPUT_BINDING_S06_r1.json',out.name]
with (task/'records/s06_nas_upload.sftp').open('x',encoding='utf-8',newline='\n') as f:
    for name in files:f.write('put "'+(task/name).as_posix()+'" /tmp3/thsxw_wf/cl807/s06_nas_input_prep/'+Path(name).name+'\n')
