"""Create a superseding source snapshot and release procedure; never release."""
from pathlib import Path
import difflib,hashlib,json,time
C=Path(__file__).resolve().parent;T=C.parent;R=C/'records';D=T/'amendment04_revision08_candidate'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def encode(value):return (json.dumps(value,ensure_ascii=True,sort_keys=True,indent=2)+'\n').encode('utf-8')
def save(path,value):
    with path.open('xb') as stream:stream.write(encode(value))

if __name__=='__main__':
    matrix=json.loads((R/'fixture_matrix.after.json').read_bytes())
    sequence=json.loads((R/'PRODUCTION_SEQUENCE.json').read_bytes())
    assert matrix['rc']==0 and matrix['unchanged'] and sequence['all_expected_orders_match']
    old_snapshot=T/'amendment04_revision02_checks/SOURCE_REVIEW_CANDIDATE.json'
    old_procedure=T/'RELEASE_PROCEDURE_AMENDMENT_04.md'
    inputs={str(path):sha(path) for path in (Path(__file__),C/'RELEASE_REV08_PREAMBLE.md',old_snapshot,old_procedure)}
    save(R/'release_artifacts.before.json',dict(at=time.time(),inputs=inputs))
    scope=json.loads((R/'CANDIDATE_SCOPE.json').read_bytes())
    current={name:sha(D/name) for name in scope['after']}
    assert current==scope['after']
    assert {name:sha(T/name) for name in scope['before']}==scope['before']
    old=json.loads(old_snapshot.read_bytes())
    builder=D/'amendment04/tests/release_revision01.py'
    verifier=D/'amendment04/tests/verify_release_revision01.py'
    assert sha(builder)==old['builder_script_sha256']
    assert sha(verifier)==old['verifier_script_sha256']
    snapshot=dict(builder_script_sha256=sha(builder),verifier_script_sha256=sha(verifier),deployed_sources=current,status='revision08 candidate; not approved; not a release manifest',candidate_task_root=str(D),supersedes_source_snapshot=str(old_snapshot),supersedes_source_snapshot_sha256=sha(old_snapshot))
    snapshot_path=C/'SOURCE_REVIEW_CANDIDATE_REV08.json'
    snapshot_bytes=encode(snapshot);snapshot_sha=hashlib.sha256(snapshot_bytes).hexdigest()
    body=old_procedure.read_text(encoding='utf-8')
    body=body[body.index('\n## ')+1:]
    for name,old_sha in old['deployed_sources'].items():
        if old_sha!=current[name]:
            assert old_sha in body,name
            body=body.replace(old_sha,current[name])
    replacements=[
        (str(old_snapshot),str(snapshot_path)),
        (sha(old_snapshot),snapshot_sha),
        (str(T/'amendment04/tests/release_revision01.py'),str(builder)),
        (str(T/'amendment04/tests/verify_release_revision01.py'),str(verifier)),
        (str(T/'amendment04_release_reviewed_01'),str(D/'amendment04_release_reviewed_rev08')),
        (str(T/'amendment04_release_verify_01'),str(D/'amendment04_release_verify_rev08')),
        (str(T/'RELEASE_APPROVAL.json'),str(D/'RELEASE_APPROVAL_REV08.json'))
    ]
    for old_text,new_text in replacements:
        assert old_text in body,old_text
        body=body.replace(old_text,new_text)
    body=body.replace('CL401 \u7b2c 12\u201317 \u6761\u6d88\u89e3\u901a\u8fc7','CL519 \u4fee\u8ba2 08 \u72ec\u7acb\u6700\u7ec8\u5dee\u5f02\u590d\u5ba1\u901a\u8fc7')
    preamble=(C/'RELEASE_REV08_PREAMBLE.md').read_text(encoding='utf-8')
    identities='\n\nSource snapshot: '+str(snapshot_path)+'; SHA-256 '+snapshot_sha+'\n\nBuilder: '+str(builder)+'; SHA-256 '+sha(builder)+'\n\nIndependent verifier: '+str(verifier)+'; SHA-256 '+sha(verifier)+'\n\nCandidate task root: '+str(D)+'\n\nNo RELEASE_APPROVAL_REV08.json has been generated. A later independent approval must pin source_snapshot_sha256, builder_script_sha256, verifier_script_sha256, approved_by, builder, reviewer, review_reference and signed_at; the release scripts enforce these fields.\n'
    rendered=preamble+identities+'\n\n'+body
    procedure=T/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08.md'
    difference=''.join(difflib.unified_diff(old_procedure.read_text(encoding='utf-8').splitlines(keepends=True),rendered.splitlines(keepends=True),fromfile=old_procedure.name,tofile=procedure.name)).encode('utf-8')
    outputs={snapshot_path:snapshot_bytes,procedure:rendered.encode('utf-8'),R/'RELEASE_PROCEDURE_REV08.diff':difference}
    for path in outputs:assert not path.exists(),str(path)
    for path,data in outputs.items():
        with path.open('xb') as stream:stream.write(data)
    assert {path:sha(path) for path in inputs}==inputs
    result=dict(snapshot=str(snapshot_path),snapshot_sha256=sha(snapshot_path),procedure=str(procedure),procedure_sha256=sha(procedure),builder_path=str(builder),builder_sha256=sha(builder),verifier_path=str(verifier),verifier_sha256=sha(verifier),member_count=len(current),freeze_created=False,release_executed=False)
    save(R/'RELEASE_ARTIFACTS_REV08.json',result)
    save(R/'release_artifacts.after.json',dict(at=time.time(),rc=0,inputs={path:sha(path) for path in inputs},unchanged=True,outputs={str(path):sha(path) for path in outputs}))
    print(json.dumps(result))
