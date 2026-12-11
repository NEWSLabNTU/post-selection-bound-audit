"""Future authorized release only. Not executed by CL391 and never included in deployment."""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import tarfile

TASK=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def encoded(value):return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
def checked(p,want):
    if sha(p)!=want:raise ValueError('unreviewed/different bytes: '+str(p))
    return Path(p)
def deployed_sources():
    files={}
    for p in (TASK/'amendment04').rglob('*'):
        rel=p.relative_to(TASK/'amendment04')
        if p.is_file() and rel.parts[0] not in ('tests','__pycache__') and p.name!='manifest.json' and p.suffix!='.pyc':
            files[p.relative_to(TASK).as_posix()]=sha(p)
    for p in sorted((TASK/'amendment04_authority').glob('*.md')):files[p.relative_to(TASK).as_posix()]=sha(p)
    return files
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('approval','approval-sha','snapshot','snapshot-sha','v2','v2-sha','output'):ap.add_argument('--'+name,required=True)
    a=ap.parse_args()
    approval=json.loads(checked(a.approval,a.approval_sha).read_text(encoding='utf-8'))
    snapshot=json.loads(checked(a.snapshot,a.snapshot_sha).read_text(encoding='utf-8'))
    if (approval.get('approved') is not True or approval.get('source_snapshot_sha256')!=a.snapshot_sha or
        approval.get('builder_script_sha256')!=sha(__file__) or
        approval.get('verifier_script_sha256')!=sha(Path(__file__).with_name('verify_release_revision01.py')) or
        not all(approval.get(k) for k in ('builder','reviewer','approved_by','review_reference','signed_at'))):
        raise ValueError('missing independent signed release approval or wrong builder identity')
    approval_time = datetime.fromisoformat(approval['signed_at'].replace('Z', '+00:00'))
    if approval_time.tzinfo is None or approval_time > datetime.now(timezone.utc):
        raise ValueError('source approval time is not a valid past timezone-aware time')
    if snapshot['builder_script_sha256']!=sha(__file__):
        raise ValueError('builder changed after source review')
    if deployed_sources()!=snapshot['deployed_sources']:
        raise ValueError('source set or bytes changed after review')
    if snapshot['verifier_script_sha256']!=sha(Path(__file__).with_name('verify_release_revision01.py')):
        raise ValueError('release verifier changed after review')
    v2=json.loads(checked(a.v2,a.v2_sha).read_text(encoding='utf-8'))
    out=Path(a.output).resolve()
    if not out.is_relative_to(TASK.resolve()):raise ValueError('release output outside this task')
    out.mkdir(parents=True,exist_ok=False)
    manifest={name[len('amendment04/'):]:value for name,value in snapshot['deployed_sources'].items() if name.startswith('amendment04/')}
    manifest_bytes=encoded(manifest)
    members={name:(TASK/name).read_bytes() for name in snapshot['deployed_sources']}
    members['amendment04/manifest.json']=manifest_bytes
    (out/'manifest.json').write_bytes(manifest_bytes)
    archive=out/'amendment04_deploy.tar'
    with tarfile.open(archive,'w',format=tarfile.USTAR_FORMAT) as tar:
        for name,body in sorted(members.items()):
            if PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts:raise ValueError(name)
            info=tarfile.TarInfo(name);info.size=len(body);info.mode=0o644;info.mtime=0;info.uid=info.gid=0;info.uname=info.gname=''
            tar.addfile(info,io.BytesIO(body))
    # Independently reopen before recording the signed freeze; no extraction in the builder.
    with tarfile.open(archive) as tar:
        rows=tar.getmembers()
        if len(rows)!=len(members) or {r.name for r in rows}!=set(members):raise ValueError('tar membership differs')
        for row in rows:
            if not row.isfile() or tar.extractfile(row).read()!=members[row.name]:raise ValueError('tar bytes differ')
    identity=dict(manifest_sha256=sha(out/'manifest.json'),package_sha256=sha(archive),
                  signed_at=datetime.now(timezone.utc).isoformat(),source_approved_at=approval['signed_at'],
                  builder=approval['builder'],reviewer=approval['reviewer'],approved_by=approval['approved_by'],
                  review_reference=approval['review_reference'],approval_sha256=a.approval_sha,
                  source_snapshot_sha256=a.snapshot_sha,builder_script_sha256=sha(__file__),
                  verifier_script_sha256=snapshot['verifier_script_sha256'])
    freeze=(f"# CL286 Amendment 04 signed code freeze\n\nBuilder: {approval['builder']}\nReviewer: {approval['reviewer']}\n"
            f"Approved by: {approval['approved_by']}\nSigned at: {identity['signed_at']}\nSource approved at: {approval['signed_at']}\nReview reference: {approval['review_reference']}\n"
            f"Approval SHA-256: {a.approval_sha}\nApproved source snapshot SHA-256: {a.snapshot_sha}\n"
            f"Builder script SHA-256: {sha(__file__)}\nVerifier script SHA-256: {snapshot['verifier_script_sha256']}\n"
            "\n```json\n"+json.dumps(identity,sort_keys=True,indent=2)+"\n```\n").encode()
    freeze_path=out/'CODE_FREEZE_CL286_AMENDMENT_04.md';freeze_path.write_bytes(freeze)
    v3=copy.deepcopy(v2);v3['freeze_sha256']=sha(freeze_path)
    cfg=json.loads((TASK/'amendment04/config.json').read_text(encoding='utf-8'))
    for key,row in zip(('authority_amendment04_dispatch','authority_amendment04_transport'),cfg['access_authorities'][-2:]):
        local=TASK/'amendment04_authority'/Path(row['path']).name
        checked(local,row['sha256'])
        if key in v3['files']:raise ValueError('v3 authority key unexpectedly exists')
        v3['files'][key]={k:row[k] for k in ('path','sha256')}
    (out/'BINDINGS_CL286_TRUTH_v3.json').write_bytes(encoded(v3))
    (out/'RELEASE_INPUTS.json').write_bytes(encoded(dict(approval_sha256=a.approval_sha,snapshot_sha256=a.snapshot_sha,v2_sha256=a.v2_sha,builder=approval['builder'],reviewer=approval['reviewer'],freeze_identity=identity,members={n:hashlib.sha256(b).hexdigest() for n,b in members.items()})))
    print(json.dumps({p.name:sha(p) for p in sorted(out.iterdir())},sort_keys=True))
if __name__=='__main__':main()
