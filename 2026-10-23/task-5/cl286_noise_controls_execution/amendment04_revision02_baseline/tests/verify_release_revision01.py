"""Independent member verifier for a later authorized release; no imports from the production package."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import tarfile
def sha(body):return hashlib.sha256(body).hexdigest()
def main():
    ap=argparse.ArgumentParser()
    for name in ('release','snapshot','snapshot-sha','v2','v2-sha'):ap.add_argument('--'+name,required=True)
    ap.add_argument('--extract-new');ap.add_argument('--tree')
    a=ap.parse_args();release=Path(a.release)
    snapshot_bytes=Path(a.snapshot).read_bytes();assert sha(snapshot_bytes)==a.snapshot_sha
    snapshot=json.loads(snapshot_bytes);members=dict(snapshot['deployed_sources'])
    assert snapshot['verifier_script_sha256']==sha(Path(__file__).read_bytes()),'verifier changed after review'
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
    identity=json.loads(freeze.decode().split('\n```json\n')[1].split('\n```')[0])
    assert identity==dict(manifest_sha256=members['amendment04/manifest.json'],package_sha256=sha(archive.read_bytes()))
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
