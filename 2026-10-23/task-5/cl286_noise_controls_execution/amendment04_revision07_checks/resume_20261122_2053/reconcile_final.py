"""Exactly-once receipt/ack and unchanged completed a-h; no mutation of the journals."""
from ops import *
from datetime import datetime
data=json.loads((R/'COMPLETED_COLLECTION.json').read_bytes());ref=json.loads((C/'reference.json').read_bytes())
assert data['root']==I['remote_work'] and len(data['runs'])==1
run=data['runs'][0];rid=ref['facts']['run_id'];assert run['run_id']==rid
assert run['launch_history']==[ref['launch']]
assert not any(run['live'].values())
for key,digest in ref['steps'].items():assert run['steps'][key]['sha256']==digest,key
assert len(run['receipts'])==len(run['acknowledgements'])==1
assert run['receipts'][0]['sha256']==ref['receipt_sha']
ack=run['acknowledgement'];ack_sha=run['acknowledgements'][0]['sha256']
log=Path(I['derived_log']);log_sha=sha(log);assert log_sha==ref['launch']['journal_sha256']
pending=root/'access_log_pending';pending_files=[str(p) for p in pending.rglob('*') if p.is_file()]
assert not pending_files
sessions=[]
for path in sorted((root/'preflight_runs').rglob('controller_session.json')):
    session=json.loads(path.read_bytes())
    if session['run_id']!=rid:continue
    folder=path.parent;start=json.loads((folder/'access_start.json').read_bytes())
    assert start['sha256']==log_sha
    ep=folder/'access_end.json';end=json.loads(ep.read_bytes()) if ep.exists() else None
    if end is not None:assert end['sha256']==log_sha
    pp=folder/'001_PREFLIGHT.ack_confirmed.json';proof=json.loads(pp.read_bytes()) if pp.exists() else None
    if proof:
        assert proof['ack']==ack and proof['sha256']==ack_sha
        assert json.loads((folder/'preflight_ack.json').read_bytes())==ack['acknowledgement']
        assert sha(folder/'desktop.json')==ack['acknowledgement']['desktop_sha256']
    calls=[]
    for call in sorted((folder/'connections').glob('*/ack.exit.json')):
        value=json.loads(call.read_bytes());assert value['rc'] in (0,255,None)
        calls.append(dict(path=str(call),exit=value))
    report=folder/'PREFLIGHT_REPORT_CL286.md';report_sha=sha(report) if report.exists() else None
    if report_sha:assert report_sha==run['report_sha256']
    sessions.append(dict(path=str(folder),session=session,ack_confirmed=bool(proof),ack_calls=calls,access_end_present=end is not None,report_sha256=report_sha))
assert sum(s['ack_confirmed'] for s in sessions)==1
calls=[call for s in sessions for call in s['ack_calls']]
assert sum(c['exit']['rc']==0 for c in calls)==1
assert sum(bool(s['report_sha256']) for s in sessions)==1
assert all(s['access_end_present'] for s in sessions if s['ack_confirmed'])
success=next(c for c in calls if c['exit']['rc']==0)
assert datetime.fromisoformat(success['exit']['at']).timestamp()<run['receipt_envelope']['expires_epoch']
for role,item in run['synthetic_roles'].items():
    assert item['status']=='completed' and item['opens']==item['closes']==1
    assert item['gets']==item['unique_windows']==(cfg['replaceable'] if role=='A1' else cfg['windows'])
result=dict(at=time.time(),run_id=rid,remote_receipts=1,remote_acks=1,local_successful_ack_calls=1,local_durable_confirmations=1,local_transport_retry_attempts=sum(c['exit']['rc']!=0 for c in calls),ack_confirmed_at=success['exit']['at'],receipt_deadline=run['receipt_envelope']['expires_epoch'],a_h_digests_unchanged=True,generation_unchanged=True,synthetic_log_sha256=log_sha,synthetic_pending_files=pending_files,sessions=sessions,note='Preflight writes a nonce/id acknowledgement proof, not a true-access entry into the synthetic access log; that log must remain unchanged.')
save(R/'LOCAL_COMPLETION_RECONCILIATION.json',result)
print(json.dumps({k:v for k,v in result.items() if k!='sessions'}))
