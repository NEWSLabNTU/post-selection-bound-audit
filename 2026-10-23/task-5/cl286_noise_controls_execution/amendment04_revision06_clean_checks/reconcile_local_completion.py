"""Validate completed remote receipts against the disposable desktop evidence only."""
from pathlib import Path
import hashlib,json,sys

C=Path(__file__).resolve().parent
identity=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
root=Path(identity['task_root']).resolve()
expected_root=Path('D:/Codex/r242/cl286_noise_controls_execution').resolve()
assert root==expected_root
source=Path(sys.argv[1]).resolve()
assert source.is_relative_to(C)
remote=json.loads(source.read_bytes())
assert remote['root']==identity['remote_work']
log=Path(identity['derived_log']).resolve()
assert log.is_relative_to(root.parent) and log.parent.name=='cl149_seed2_usability_gate'
log_sha=hashlib.sha256(log.read_bytes()).hexdigest()
assert log_sha=='17cdd0cb6a0513e22fea101d31ab3b22be3ce7cb77ab1d72ca07c4574aa91d95'
pending=root/'access_log_pending'
pending_files=[str(p) for p in pending.rglob('*') if p.is_file()] if pending.exists() else []
assert not pending_files
records=[]
for run in remote['runs']:
    run_id=run['run_id']
    ack=run['acknowledgement']
    ack_sha=run['acknowledgements'][0]['sha256']
    sessions=[]
    for path in (root/'preflight_runs').rglob('controller_session.json'):
        session=json.loads(path.read_bytes())
        if session['run_id']!=run_id:continue
        directory=path.parent
        assert directory.resolve().is_relative_to(root)
        start=json.loads((directory/'access_start.json').read_bytes())
        assert start['sha256']==log_sha
        end_path=directory/'access_end.json'
        end=json.loads(end_path.read_bytes()) if end_path.exists() else None
        if end is not None:assert end['sha256']==log_sha
        proof_path=directory/'001_PREFLIGHT.ack_confirmed.json'
        proof=json.loads(proof_path.read_bytes()) if proof_path.exists() else None
        if proof:
            assert proof['ack']==ack and proof['sha256']==ack_sha
            assert json.loads((directory/'preflight_ack.json').read_bytes())==ack['acknowledgement']
        calls=[]
        for call in (directory/'connections').glob('*/ack.exit.json'):
            value=json.loads(call.read_bytes());assert value['rc'] in (0,255,None)
            calls.append(dict(path=str(call),exit=value))
        report=directory/'PREFLIGHT_REPORT_CL286.md'
        report_sha=hashlib.sha256(report.read_bytes()).hexdigest() if report.exists() else None
        if report_sha:assert report_sha==run['report_sha256']
        sessions.append(dict(path=str(directory),session=session,ack_confirmed=bool(proof),
                             ack_calls=calls,access_end_present=end is not None,report_sha256=report_sha))
    assert len([s for s in sessions if s['ack_confirmed']])==1
    attempts=[call for session in sessions for call in session['ack_calls']]
    assert sum(call['exit']['rc']==0 for call in attempts)==1
    assert len([s for s in sessions if s['report_sha256']])==1
    assert all(s['access_end_present'] for s in sessions if s['ack_confirmed'])
    records.append(dict(run_id=run_id,remote_receipts=1,remote_acknowledgements=1,
                        local_ack_attempts=len(attempts),local_successful_ack_calls=1,
                        local_transport_retry_attempts=sum(call['exit']['rc']!=0 for call in attempts),
                        local_durable_confirmations=1,sessions=sessions))
result=dict(remote_evidence=str(source),remote_evidence_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
            synthetic_log=str(log),synthetic_log_sha256=log_sha,synthetic_pending_files=pending_files,runs=records)
target=C/'LOCAL_COMPLETION_RECONCILIATION.json'
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(runs=len(records),receipts=len(records),acknowledgements=len(records),
                     synthetic_log_unchanged=True,synthetic_pending_empty=True,
                     evidence=str(target),sha256=hashlib.sha256(target.read_bytes()).hexdigest())))
