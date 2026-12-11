"""Local integrity checks only; never loads torch or runs a model."""
from pathlib import Path
import json,hashlib,zipfile,time
ROOT=Path(__file__).absolute().parent
expected=json.loads((ROOT/'DELIVERY_MANIFEST.json').read_text(encoding='utf-8'));archive=ROOT.parent/'cross_backbone_selection_conditioned_validation_v1.zip'
assert archive.stat().st_size==expected['bytes'];h=hashlib.sha256()
with archive.open('rb') as f:
    while b:=f.read(4*1024*1024):h.update(b)
assert h.hexdigest()==expected['sha256'];start=time.time();count=0
with zipfile.ZipFile(archive) as z:
    manifest=json.loads(z.read('BUNDLE_SHA256_MANIFEST.json'));assert len(manifest)==expected['files']
    assert len(z.namelist())==len(set(z.namelist()))==len(manifest)+1
    for name,digest in manifest.items():
        assert not name.startswith(('/','\\')) and '..' not in name.replace('\\','/').split('/') and ':' not in name
        assert hashlib.sha256(z.read(name)).hexdigest()==digest;count+=1
        if count%20000==0:print('MEMBER_HASHES_VERIFIED',count,flush=True)
    prefix='selector_selection_conditioned_v1/';main=json.loads(z.read(prefix+'results/final_audit.json'));post=json.loads(z.read(prefix+'results/postfit_complete.json'));dev=json.loads(z.read(prefix+'development/final_audit.json'))
    assert main['passed'] and post['passed'] and dev['passed'] and main['outer_decisions']==4200
    assert not dev['new_confirmation_consumed'] and dev['additional_training_scenes_this_round']==0
    old=ROOT.parent/expected['dependency_archive'];oh=hashlib.sha256()
    with old.open('rb') as f:
        while b:=f.read(4*1024*1024):oh.update(b)
    assert oh.hexdigest()==expected['dependency_sha256']
result=dict(completed=True,main_training_complete=True,postfit_complete=True,main_audit_passed=True,development_audit_passed=True,archive=str(archive),bytes=expected['bytes'],sha256=expected['sha256'],members_verified=count,previous_dependency_sha_verified=True,validation_elapsed_s=time.time()-start,local_model_training=False,GPU_used_for_new_native_labels=True,GPU_used_for_main_risk_training=False,new_confirmation_used=False)
(ROOT/'BUNDLE_MANIFEST.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print('FULL_BUNDLE_VERIFIED',count,flush=True)
