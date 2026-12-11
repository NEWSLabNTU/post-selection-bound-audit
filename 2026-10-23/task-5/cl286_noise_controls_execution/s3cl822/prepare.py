"""S3 F2-only preparation, with an unchanged CL822 driver and unchanged candidate."""
from pathlib import Path
import base64, datetime as dt, hashlib, json, shutil
D=Path(__file__).resolve().parent;B=D.parent;O=B/'amendment04_revision10_cl822_small'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def get(p):return json.loads(p.read_bytes())
def put(p,x):
    with p.open('x',encoding='utf8') as f:json.dump(x,f,indent=2,sort_keys=True)
def main():
    src=O/'p14_small_payload_cl562';dst=D/src.name;shutil.copytree(src,dst)
    old=get(src/'PLAN.json');new=dict(old,remote_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_02',local_roots={'F1':str(D/'unused_F1'),'F2':str(B/'s3cl822F2')})
    assert not any(Path(p).exists() for p in new['local_roots'].values())
    (dst/'PLAN.json').write_text(json.dumps(new,indent=2),encoding='utf8')
    manifest={p.relative_to(dst).as_posix():h(p) for p in dst.rglob('*') if p.is_file() and p!=dst/'PAYLOAD_MANIFEST.json'}
    assert {k for k in manifest if manifest[k]!=get(src/'PAYLOAD_MANIFEST.json')[k]}=={'PLAN.json'}
    (dst/'PAYLOAD_MANIFEST.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
    for name in ['p14_small_native_cl562.py','p14_lock_small_cl562.py','cl822_scope.py']:
        shutil.copyfile(O/name,D/name);assert h(O/name)==h(D/name)
    assert h(D/'p14_small_native_cl562.py')=='7d172642f3780caea4e343856512076d9cdee84462200e823e2c4f6e1309129c'
    data={p.relative_to(dst).as_posix():base64.b64encode(p.read_bytes()).decode() for p in sorted(dst.rglob('*')) if p.is_file()}
    lines=(O/'p14_upload_small_cl562.py').read_text(encoding='ascii').splitlines()
    def update(l):
        if l.startswith('MEMBERS='):return 'MEMBERS='+repr(data)
        if l.startswith('ROOT=Path('):return 'ROOT=Path('+repr(new['remote_root'])+')'
        return l
    (D/'p14_upload_small_cl562.py').write_text('\n'.join(map(update,lines))+'\n',encoding='ascii')
    approval=get(O/'APPROVAL.json');now=dt.datetime.now(dt.timezone.utc)
    approval.update(not_before_utc=now.isoformat(),expires_at_utc=(now+dt.timedelta(hours=8)).isoformat(),payload_manifest_sha256=h(dst/'PAYLOAD_MANIFEST.json'),uploader_sha256=h(D/'p14_upload_small_cl562.py'),scope_S3='F2 only; resume requires real native rejection and a pre-continue fault read',s3_sha256='454315f1e616484926f337f8aa3ea50d489d29c95dc52b9a824bb456177621f5')
    put(D/'APPROVAL.json',approval)
    (D/'records').mkdir()
    put(D/'records/PLAN_DIFF.json',dict(old=old,new=new,changed_manifest_members=['PLAN.json'],driver_sha256=h(D/'p14_small_native_cl562.py')))
if __name__=='__main__':main()
