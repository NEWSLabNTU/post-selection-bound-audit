"""Explicit engineering correction receipt before any new label query."""
from pathlib import Path
import json,hashlib,time
r=Path(__file__).absolute().parent.parent/'outputs/wf_risk_cd_gpu_v3';p=r/'REGISTRATION.json';old=json.loads(p.read_text());oldpath=r/'REGISTRATION_PRE_LABEL_V3_0.json'
assert not oldpath.exists();oldpath.write_text(json.dumps(old,indent=2))
sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest();new={n:sha(r/n) for n in old['files']};changed=[n for n in new if new[n]!=old['files'][n]];assert set(changed)=={'frontend.py','run.py'}
stamp=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime());receipt=dict(parent_registration_sha256=sha(oldpath),changed_files=changed,registered_UTC=stamp,before_new_native_extraction=True,before_new_GPU_labels=True,reason='Structural N=K no-op must not depend on SF frontend success; halt an all-WF-extraction-failed batch instead of reporting scientific exhaustion',no_scientific_hyperparameter_change=True,queue_changed=False,checkpoint_or_labels_changed=False)
(r/'PRE_LABEL_ENGINEERING_REPAIR.json').write_text(json.dumps(receipt,indent=2));p.write_text(json.dumps(dict(old,files=new,registered_UTC=stamp,engineering_repair=receipt),indent=2));print('PRE_LABEL_REPAIR_REGISTERED',changed)
