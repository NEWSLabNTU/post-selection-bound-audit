"""Drive F2 only; the native CL822 case driver and candidate are unmodified."""
from pathlib import Path
import base64, hashlib, json, shlex, sys, time
import p14_small_native_cl562 as d
from check import verify_b,verify_c,canonical,digest
D=Path(__file__).resolve().parent
PREPARE="""import sys,os
from pathlib import Path
root=Path(os.environ['CL286_P14_BUNDLE']);sys.path.insert(0,str(root))
import p14_prepare_remote as p
p.approval(starting=True);p.install_io_guard(root);(root/'preparation_records').mkdir();cases=root/'cases';cases.mkdir()
case=cases/'F2';case.mkdir();(case/'data').mkdir()
cfg,binding=p.build_small(case);p.enforce_resources(cfg);p.publish_case(case,cfg,binding)
"""
READ="""import sys,base64,hashlib,json
from pathlib import Path
run=Path(sys.argv[1])/'truth_run_01'
source=(run/'CL822_FAULT.json').read_bytes()
actual=(run/'A1.actual.json').read_bytes()
print('CL822_PRECONTINUE '+json.dumps(dict(source_base64=base64.b64encode(source).decode(),source_sha256=hashlib.sha256(source).hexdigest(),after_sha256=hashlib.sha256(actual).hexdigest(),last_byte=actual[-1],restored_sha256=hashlib.sha256(actual[:-1]+b'\\n').hexdigest())))
"""
def remote(plan,a,code,extra=()):
    return d.remote_command(plan,a,'-c',[code,*extra])
def main():
    approval=D/'APPROVAL.json';a,plan=d.gate(approval,starting=True)
    rec=D/'run_records';rec.mkdir();key=d.sha(approval);host=d.ssh_argv(plan)
    d.run_saved(host+['nvidia-smi'],'00_nvidia_smi',rec)
    d.gate(approval,starting=True)
    cmd=d.remote_command(plan,key,'-',[base64.b64encode(approval.read_bytes()).decode()])
    d.run_saved(host+[cmd],'01_upload',rec,(D/'p14_upload_small_cl562.py').read_bytes())
    d.gate(approval,starting=True)
    raw=d.run_saved(host+[remote(plan,key,PREPARE)],'02_prepare_F2_only',rec)
    info=d.parsed(raw,'P14_PREPARED ');assert info['case']=='F2'
    d.local_case(info,plan,a)
    local=Path(plan['local_roots']['F2']);task=local/'task';records=local/'records'
    def before_continue(frame,event,arg):
        if event=='call' and frame.f_code.co_name=='main' and Path(frame.f_code.co_filename)==task/'amendment04/cl286_controller.py' and '--continue' in (frame.f_locals.get('argv') or []):
            sys.setprofile(None)
            final=d.load(task/'truth_run_01/remote_final_status.json');returned=dict(final['receipts'][0]['receipt']['payload'])
            assert returned.pop('status')=='stopped' and returned.pop('child_exitcode')==1 and returned.pop('error')=='; child exit 1'
            returned['status']='completed';from_envelope=digest(canonical(returned))
            raw=d.run_saved(host+[remote(plan,key,READ,[info['root']])],'03_precontinue_fault_readonly',rec)
            j=d.parsed(raw,'CL822_PRECONTINUE ');source=base64.b64decode(j['source_base64'],validate=True)
            assert digest(source)==j['source_sha256']
            with (rec/'CL822_FAULT_original.json').open('xb') as f:f.write(source)
            fault=json.loads(source)
            verify_c(fault,j['after_sha256'],from_envelope)
            assert j['last_byte']==32 and j['restored_sha256']==from_envelope
            d.save(rec/'F2c_verified.json',dict(observed=fault,expected=dict(changed_bytes=1,original_sha256=from_envelope,disk_sha256=j['after_sha256']),restored_sha256=j['restored_sha256'],time_before_continue=time.time()))
    sys.setprofile(before_continue)
    try:d.case_main('F2',approval)
    finally:sys.setprofile(None)
    result=d.load(records/'NATIVE_RESULT.json'); final=d.load(task/'truth_run_01/remote_final_status.json')
    assert (rec/'F2c_verified.json').is_file()
    p=final['receipts'][0]['receipt']['payload'];error=result['continuation_error']
    assert 'remote launch failed:' in error and any(x in error for x in ['incomplete logged role cannot continue','completed/failed run cannot continue','every attempted role must be completed and reconciled before continuation'])
    calls=d.load(records/'native_calls.json'); launch=[x for x in calls if x['label']=='launch']
    assert len(launch)==2
    log=local/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';C=sys.modules['cl286_controller'];n=C.last_number(log.read_bytes())-d.load(records/'initial_copy.json')['number']
    verify_b(result['result']['spawns'],p['role'],p['status'],p['child_exitcode'],n,(task/'truth_run_01/publication.json').exists(),False,True)
    d.save(rec/'F2ab_verified.json',dict(first_terminal=final['terminal'],a1=dict(status=p['status'],code=p['child_exitcode']),copy_entries_added=n,publication=False,remote_denial=error,spawns=result['result']['spawns'],expected=dict(status='stopped',code=1,added=1,publication=False,spawns=['A1'],continue_denied=True),launch_requests=len(launch)))
if __name__=='__main__':main()
