"""Local file-integrity verification only; no model inference or training."""
from pathlib import Path
import hashlib,json,zipfile,time
ROOT=Path(__file__).absolute().parent
q=ROOT.parent/'cross_backbone_risk_veto_validation_v1.zip';expected=json.loads((ROOT/'DELIVERY_MANIFEST.json').read_text())
assert q.stat().st_size==expected['bytes'];h=hashlib.sha256()
with q.open('rb') as f:
    while data:=f.read(4*1024*1024):h.update(data)
assert h.hexdigest()==expected['sha256'];count=0;start=time.time()
with zipfile.ZipFile(q) as z:
    manifest=json.loads(z.read('BUNDLE_SHA256_MANIFEST.json'));assert len(manifest)==expected['files']
    for name,digest in manifest.items():
        assert not name.startswith(('/','\\')) and '..' not in name.replace('\\','/').split('/') and ':' not in name
        assert hashlib.sha256(z.read(name)).hexdigest()==digest;count+=1
        if count%20000==0:print('MEMBER_HASHES_VERIFIED',count,flush=True)
    audit=json.loads(z.read('selector_risk_veto_v1/results/final_audit.json'));assert audit['passed'] and audit['outer_decisions']==1800
    membership=json.loads(z.read('selector_risk_veto_v1/results/membership_audit.json'));assert membership['passed']
result=dict(completed=True,training_complete=True,audit_passed=True,local_full_archive_verified=True,archive=str(q),bytes=expected['bytes'],sha256=expected['sha256'],members_verified=count,validation_elapsed_s=time.time()-start,GPU_used=False,local_model_training=False,dual_backbone_success=False)
(ROOT/'BUNDLE_MANIFEST.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print('FULL_BUNDLE_VERIFIED',count,flush=True)
