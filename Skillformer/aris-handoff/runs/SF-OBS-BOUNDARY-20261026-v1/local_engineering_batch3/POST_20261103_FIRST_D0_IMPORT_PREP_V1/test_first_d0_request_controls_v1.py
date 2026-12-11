"""Exercise existing metadata gate approval reader; never init/open policy."""
import copy,hashlib,importlib.util,json,sys,uuid
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4];TOOLS=ROOT/'aris-handoff/tools'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    out=ROOT/'test-evidence'/('FD0P_'+uuid.uuid4().hex[:8]);out.mkdir()
    p=TOOLS/'update_first_d0_metadata_receipt_gate_v3.py';s=importlib.util.spec_from_file_location('metadata_gate_for_local_request_test',p);g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
    cases=[]
    for mode in ('WK_RUNNING_TRUE','WK_ENDED_FALSE'):
        original=json.loads((HERE/(mode+'_APPROVAL_NOT_AUTHORIZED_V1.json')).read_bytes())
        q=out/(mode+'_template.json');q.write_text(json.dumps(original))
        try:g.read_approval(q)
        except (ValueError,g.Refused):pass
        else:raise AssertionError('unauthorized template accepted')
        good=copy.deepcopy(original);good.update(user_approval_verbatim='SYNTHETIC ONLY',occupancy_window_id='synthetic-only',occupancy_hold_user_guaranteed=True,occupancy_released_user_confirmed=False,other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed=120,vpn_connected_user_confirmed=True,local_awake_user_confirmed=True,review_status='PASS',review_response_sha256='b'*64)
        q=out/(mode+'_synthetic_positive.json');q.write_text(json.dumps(good));g.read_approval(q)
        bad=copy.deepcopy(good)
        if mode=='WK_RUNNING_TRUE':bad['coexistence_other_mainline_job_name']='WRONG_JOB'
        else:bad['coexistence_other_mainline_job_name']='WK'
        q=out/(mode+'_negative.json');q.write_text(json.dumps(bad))
        try:g.read_approval(q)
        except (ValueError,g.Refused):pass
        else:raise AssertionError('invalid coexistence accepted')
        cases.append(dict(branch=mode,template_refused=True,synthetic_positive=True,negative_refused=True))
    (out/'TEST_RESULT.json').write_text(json.dumps(dict(status='PASS_LOCAL_REQUEST_CONTROLS_ONLY',cases=cases,server_connected=False,policy_operation_performed=False),sort_keys=True,indent=2))
    print(out)
if __name__=='__main__':main()
