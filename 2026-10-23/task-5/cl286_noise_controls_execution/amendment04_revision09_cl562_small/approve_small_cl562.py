"""Materialize CL562 explicit small-fixture authorization only after saved package/compile pass."""
from pathlib import Path
import datetime,hashlib,json
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';P=C/'p14_small_payload_cl562'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=True,indent=2);f.write('\n')
ruling=B.parent/'cl562_cl286_full_read_small_bundle/RULING_CL286_FULL_READ_SMALL_BUNDLE_FIRST.md';authority='5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f'
assert sha(ruling)==authority
package=load(R/'SMALL_PACKAGE_RESULT.json');compiled=load(R/'SMALL_STATIC_COMPILE.json');assert package['passed'] and compiled['passed']
for item in compiled['files']:
    observed=sha(item['path']);print(json.dumps(dict(path=item['path'],observed=observed,expected=item['sha256'])),flush=True);assert observed==item['sha256']
for name,key in [('p14_upload_small_cl562.py','uploader_sha256'),('p14_small_native_cl562.py','driver_sha256'),('p14_lock_small_cl562.py','lock_holder_sha256')]:assert sha(C/name)==package[key]
cfg=load(P/'production_config.json');formal=B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';formal_sha='017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416';assert sha(formal)==formal_sha
now=datetime.datetime.now(datetime.timezone.utc)
approved=dict(approved=True,small_fixture_during_cl308_authorized=True,ruling_path=str(ruling),ruling_sha256=authority,not_before_utc=now.isoformat(),expires_at_utc=(now+datetime.timedelta(hours=4)).isoformat(),training_watch=cfg['training_watch'],formal_log_sha256=formal_sha,formal_last_number=46,payload_manifest_sha256=sha(P/'PAYLOAD_MANIFEST.json'),uploader_sha256=package['uploader_sha256'],driver_sha256=package['driver_sha256'],lock_holder_sha256=package['lock_holder_sha256'],cases=['F1','F2'],N_authorized=False,release_authorized=False,formal_truth_authorized=False,reason='CL562 sections 2-4 explicitly authorize executor to materialize this record and run F1/F2 after packaging/compile; this is not a claim CL308 has ended')
save(C/'APPROVAL_SMALL_CL562.json',approved);save(R/'APPROVAL_SMALL_IDENTITY.json',dict(path=str(C/'APPROVAL_SMALL_CL562.json'),sha256=sha(C/'APPROVAL_SMALL_CL562.json'),approval=approved));print('SMALL_APPROVAL '+json.dumps(approved),flush=True)
