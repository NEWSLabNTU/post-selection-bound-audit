"""Check complete 15-role payload equivalence, or the one-role stop."""
from pathlib import Path
import hashlib,json
from p14_common import approval,install_io_guard,load
ROOT=Path(__file__).resolve().parent
def main():
    _,plan=approval()
    install_io_guard(ROOT)
    run=ROOT/'truth_run_01'
    case=ROOT.name
    evidence=load(run/'CL822_FAULT.json')
    journal=load(run/'journal/001_A1.receipt.json')
    payload=journal['payload']
    status='completed' if case=='F1' else 'stopped'
    assert evidence['delivered'] and evidence['changed_bytes']==(0 if case=='F1' else 1)
    assert (evidence['original_sha256']==evidence['disk_sha256'])==(case=='F1')
    assert payload['status']==status and payload['child_exitcode']==1
    spawns=[json.loads(l)['role'] for l in (ROOT/'ROLE_SPAWNS.jsonl').read_text().splitlines()]
    old=Path(plan['small_reference_root'])/'truth_run_01'
    order=['A1','A2','A3']+[r+str(i) for i in range(1,7) for r in ('B','C')]
    assert spawns==(order if case=='F1' else ['A1'])
    comparisons=[]
    if case=='F1':
        for role in order:
            left=load(run/(role+'.result.json'));right=load(old/(role+'.result.json'))
            a=Path(left['path']).read_bytes();b=Path(right['path']).read_bytes()
            actual=hashlib.sha256(a).hexdigest();expected=hashlib.sha256(b).hexdigest()
            print('CL822_PAYLOAD '+json.dumps(dict(role=role,actual=actual,expected=expected,actual_bytes=len(a),expected_bytes=len(b))),flush=True)
            assert actual==left['sha256'] and expected==right['sha256'] and a==b
            comparisons.append(role)
    print('CL822_RESULT '+json.dumps(dict(case=case,status=status,spawns=spawns,compared=len(comparisons),fault=evidence)),flush=True)
if __name__=='__main__':main()
