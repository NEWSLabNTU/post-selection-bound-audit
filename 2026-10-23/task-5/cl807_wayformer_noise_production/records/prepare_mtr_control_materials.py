"""Bind the observed production/control bytes and preserve their complete diffs."""
from hashlib import sha256
from pathlib import Path
import difflib,json

t=Path(__file__).resolve().parents[1]
entry=t/'code/run_cl807_production_mtr_r2.py'
module=t/'code/cl807_mtr_control_r1.py'
binding=t/'MTR_WATCH_BINDING_S06_r2.json'
for p,want in [(entry,'490dac7602460a5f9175df1c69b3d56fc6ea1d21917de1538778597d28843d13'),
    (module,'d914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0'),
    (binding,'619ee3b0c2f68121bc756e53e2241444b52cfa55a28a3c69369579e795719614')]:
    if sha256(p.read_bytes()).hexdigest()!=want:raise ValueError('candidate bytes changed')
doc=json.loads((t/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json').read_bytes())
doc['entry_sha256']='490dac7602460a5f9175df1c69b3d56fc6ea1d21917de1538778597d28843d13'
doc['training_control']=dict(binding_path='/tmp3/thsxw_wf/cl807/s06_admission_prep/MTR_WATCH_BINDING_S06_r2.json',
    binding_sha256='619ee3b0c2f68121bc756e53e2241444b52cfa55a28a3c69369579e795719614',
    module_sha256='d914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0')
dest=t/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06_MTR_r2.json'
with dest.open('x',encoding='utf-8') as f:json.dump(doc,f,sort_keys=True,indent=2);f.write('\n')
before=t/'code/run_cl807_production_candidate.py'
diff=''.join(difflib.unified_diff(before.read_text().splitlines(True),entry.read_text().splitlines(True),
    fromfile=before.name,tofile=entry.name))
delta=t/'records/PRODUCTION_MTR_CONTROL_R1_TO_R2.diff'
with delta.open('x',encoding='utf-8',newline='\n') as f:f.write(diff)
for p in (dest,delta):print(p.name,sha256(p.read_bytes()).hexdigest())
