"""Independent member verifier for a later authorized release; no imports from the production package."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import tarfile
def sha(body):return hashlib.sha256(body).hexdigest()
def main():
    ap=argparse.ArgumentParser()
    for name in ('release','approval','approval-sha','snapshot','snapshot-sha','v2','v2-sha'):ap.add_argument('--'+name,required=True)
    ap.add_argument('--extract-new');ap.add_argument('--tree')
    a=ap.parse_args();release=Path(a.release)
    approval_bytes=Path(a.approval).read_bytes();assert sha(approval_bytes)==a.approval_sha,'independently pinned approval differs'
    approval=json.loads(approval_bytes)
    assert approval['approved'] is True and approval['source_snapshot_sha256']==a.snapshot_sha
    assert all(approval.get(k) for k in ('builder','reviewer','approved_by','review_reference','signed_at'))
    approval_time=datetime.fromisoformat(approval['signed_at'].replace('Z','+00:00'))
    assert approval_time.tzinfo is not None
    snapshot_bytes=Path(a.snapshot).read_bytes();assert sha(snapshot_bytes)==a.snapshot_sha
    snapshot=json.loads(snapshot_bytes);members=dict(snapshot['deployed_sources'])
    assert snapshot['verifier_script_sha256']==sha(Path(__file__).read_bytes()),'verifier changed after review'
    for key in ('builder_script_sha256','verifier_script_sha256'):assert snapshot[key]==approval[key],key
    manifest=json.loads((release/'manifest.json').read_bytes())
    assert manifest=={k.split('/',1)[1]:v for k,v in members.items() if k.startswith('amendment04/')}
    members['amendment04/manifest.json']=sha((release/'manifest.json').read_bytes())
    archive=release/'amendment04_deploy.tar';bodies={}
    with tarfile.open(archive) as tar:
        rows=tar.getmembers();assert len(rows)==len(members) and {r.name for r in rows}==set(members)
        for row in rows:
            p=PurePosixPath(row.name)
            assert row.isfile() and not p.is_absolute() and '..' not in p.parts and '\\' not in row.name
            body=tar.extractfile(row).read();assert sha(body)==members[row.name];bodies[row.name]=body
    freeze=(release/'CODE_FREEZE_CL286_AMENDMENT_04.md').read_bytes()
    assert freeze.decode().count('\n```json\n')==1
    identity=json.loads(freeze.decode().split('\n```json\n')[1].split('\n```')[0])
    signed=datetime.fromisoformat(identity['signed_at'].replace('Z','+00:00'))
    assert signed.tzinfo is not None and approval_time<=signed<=datetime.now(timezone.utc),'invalid actual freeze time'
    expected=dict(manifest_sha256=members['amendment04/manifest.json'],package_sha256=sha(archive.read_bytes()),
                  signed_at=identity['signed_at'],source_approved_at=approval['signed_at'],builder=approval['builder'],
                  reviewer=approval['reviewer'],approved_by=approval['approved_by'],review_reference=approval['review_reference'],
                  approval_sha256=a.approval_sha,source_snapshot_sha256=a.snapshot_sha,
                  builder_script_sha256=approval['builder_script_sha256'],verifier_script_sha256=approval['verifier_script_sha256'])
    assert identity==expected,'freeze identity/provenance differs from pinned approval'
    expected_prose=(f"# CL286 Amendment 04 signed code freeze\n\nBuilder: {approval['builder']}\nReviewer: {approval['reviewer']}\n"
                   f"Approved by: {approval['approved_by']}\nSigned at: {identity['signed_at']}\nSource approved at: {approval['signed_at']}\nReview reference: {approval['review_reference']}\n"
                   f"Approval SHA-256: {a.approval_sha}\nApproved source snapshot SHA-256: {a.snapshot_sha}\n"
                   f"Builder script SHA-256: {approval['builder_script_sha256']}\nVerifier script SHA-256: {approval['verifier_script_sha256']}\n")
    assert freeze.decode().split('\n```json\n')[0]==expected_prose,'freeze prose provenance differs'
    inputs=json.loads((release/'RELEASE_INPUTS.json').read_bytes())
    assert inputs==dict(approval_sha256=a.approval_sha,snapshot_sha256=a.snapshot_sha,v2_sha256=a.v2_sha,
                       builder=approval['builder'],reviewer=approval['reviewer'],freeze_identity=identity,members=members)
    old=Path(a.v2).read_bytes();assert sha(old)==a.v2_sha
    old=json.loads(old);new=json.loads((release/'BINDINGS_CL286_TRUTH_v3.json').read_bytes())
    assert new.pop('freeze_sha256')==sha(freeze);old.pop('freeze_sha256')
    cfg=json.loads(bodies['amendment04/config.json'])
    for key,authority in zip(('authority_amendment04_dispatch','authority_amendment04_transport'),cfg['access_authorities'][-2:]):
        assert new['files'].pop(key)=={k:authority[k] for k in ('path','sha256')}
        assert members['amendment04_authority/'+PurePosixPath(authority['path']).name]==authority['sha256']
    assert new==old,'non-version/source binding values changed'
    if a.extract_new:
        task=Path(__file__).resolve().parents[2];target=Path(a.extract_new).resolve()
        assert target.is_relative_to(task.resolve());target.mkdir(parents=True,exist_ok=False)
        for name,body in bodies.items():
            p=target/name;assert p.resolve().is_relative_to(target);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(body)
    if a.tree:
        tree=Path(a.tree)
        for name,want in members.items():assert sha((tree/name).read_bytes())==want,name
        for sub in ('amendment04','amendment04_authority'):
            assert {p.relative_to(tree).as_posix() for p in (tree/sub).rglob('*') if p.is_file()}=={n for n in members if n.startswith(sub+'/')}
    print(json.dumps(dict(passed=True,members=len(members),archive_sha256=sha(archive.read_bytes()),freeze_sha256=sha(freeze))))
if __name__=='__main__':main()
