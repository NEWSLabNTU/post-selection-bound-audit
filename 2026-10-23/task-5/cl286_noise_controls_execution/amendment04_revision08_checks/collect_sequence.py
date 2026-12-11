"""Read only completed synthetic case metadata; prove production sequence order."""
from pathlib import Path
import hashlib,json,time
ROOT=Path(__file__).resolve().parent
rows={}
for version,fixture in (('before','old'),('before','distinct'),('after','old'),('after','distinct')):
    case=ROOT/'cases'/(version+'_'+fixture)
    result=json.loads((case/'FIRST_RESULT.json').read_bytes())
    passed=json.loads((case/'PASSED.json').read_bytes())
    assert passed['expected_behavior_verified'] and passed['all_truth_related_counts_zero']
    events=[dict(at=row['at'],event=row['role'],sys_path_sha256=row['sys_path_sha256']) for row in result['spawns']]
    crosses=[]
    for checkpoint in sorted((case/'fixture/run').glob('cross_*.completed.json')):
        index=int(checkpoint.name.split('_')[1].split('.')[0])
        attempt=checkpoint.parent/('cross_'+str(index)+'.attempts/0001.json')
        row=dict(index=index,attempt=json.loads(attempt.read_bytes()),completed_file=str(checkpoint),completed_mtime_ns=checkpoint.stat().st_mtime_ns,completed_sha256=hashlib.sha256(checkpoint.read_bytes()).hexdigest())
        crosses.append(row)
        events.append(dict(at=row['completed_mtime_ns']/1e9,event='CL168_'+str(index)))
    events.sort(key=lambda row:row['at'])
    expected=['A1','A2','A3']+[event for i in range(1,7) for event in ('B'+str(i),'C'+str(i),'CL168_'+str(i))]
    actual=[row['event'] for row in events]
    if version=='before' and fixture=='distinct':
        expected=expected[:7]
    assert actual==expected,dict(case=case.name,expected=expected,actual=actual)
    if version=='after' and fixture=='distinct':
        assert any(row['role']=='B3' for row in result['first_synthetic_gets'])
    rows[case.name]=dict(expected_behavior_verified=True,sequence=events,crosses=crosses,first_result_sha256=hashlib.sha256((case/'FIRST_RESULT.json').read_bytes()).hexdigest(),passed_sha256=hashlib.sha256((case/'PASSED.json').read_bytes()).hexdigest(),first_synthetic_gets=result['first_synthetic_gets'])
print(json.dumps(dict(at=time.time(),cases=rows,sequence_source='Production run_truth_stage spawn events and cross_transaction checkpoint filesystem timestamps; no replacement ordering code executed',all_expected_orders_match=True)))
