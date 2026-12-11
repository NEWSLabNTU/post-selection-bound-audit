"""S7 pinned producer/consumer, blocked-open, and native bounded path controls."""
from pathlib import Path
import importlib.util,json,hashlib,sys,shutil
R=Path(__file__).resolve().parent;T5=R.parents[2]
from f4_guard import install
install()
rows=[]
def check(name,actual,expected):
    row=dict(check=name,observed=actual,expected=expected);rows.append(row);print(json.dumps(row),flush=True)
    if actual!=expected:raise AssertionError(name)
def rejected(name,fn,error,text):
    try:fn()
    except error as exc:check(name,str(exc),text)
    else:raise AssertionError(name+' was accepted')
rejected('protected path before filesystem',lambda:(T5/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').open('rb'),PermissionError,'CL849 S6 protected path blocked before open')
baseline=(R/'SYNTHETIC_BASELINE.md').read_bytes();bad=(R/'MALFORMED_BASELINE.md').read_bytes()
check('synthetic baseline readable',len(baseline)>0,True)
check('local free capacity >=80GB',shutil.disk_usage(R).free>=80_000_000_000,True)
for revision in (11,12):
    code=R/('journal_v%d/amendment04'%revision)
    owning=T5/('cl286_noise_controls_execution/amendment04_revision%d_candidate/amendment04'%revision)
    for name in ('cl286_controller.py','cl286_runtime.py'):
        check('native copy %d %s'%(revision,name),hashlib.sha256((code/name).read_bytes()).hexdigest(),hashlib.sha256((owning/name).read_bytes()).hexdigest())
    sys.path.insert(0,str(code))
    spec=importlib.util.spec_from_file_location('s7_controller_%d'%revision,code/'cl286_controller.py')
    CT=importlib.util.module_from_spec(spec);spec.loader.exec_module(CT)
    check('baseline number %d'%revision,CT.last_number(baseline),2)
    rejected('malformed original %d'%revision,lambda:CT.last_number(bad),ValueError,'access log has no numbered entries')
    log=code.parent/'SYNTHETIC_JOURNAL.md'
    with log.open('xb') as f:f.write(baseline)
    receipt=dict(role='A1',seed='synthetic',freeze_sha256='1'*64,status='completed',opens=1,gets=1,closes=1,unique_windows=1,planned_windows=1)
    ack=CT.append_receipt(log,receipt,idempotent=True)
    check('append number %d'%revision,ack['number'],3)
    after=log.read_bytes()
    check('prefix preserved %d'%revision,after[:len(baseline)]==baseline,True)
    check('last number after append %d'%revision,CT.last_number(after),3)
    check('receipt_entry bytes %d'%revision,after==baseline+CT.receipt_entry(baseline,3,receipt,ack['local_time']),True)
    check('existing receipt %d'%revision,CT.existing_receipt(after,receipt),ack)
    check('idempotent append %d'%revision,CT.append_receipt(log,receipt,idempotent=True,existing_ack=ack),ack)
    check('idempotent bytes %d'%revision,log.read_bytes()==after,True)
    rejected('altered same-key receipt %d'%revision,lambda:CT.existing_receipt(after,dict(receipt,seed='wrong')),ValueError,'same receipt key has different authoritative content')
    for case in (['F4old'] if revision==11 else ['F4a','F4b','F4c','F4d','F4e','F4main']):
        task=T5/('cl286_noise_controls_execution/c849'+case)/'task'
        check('case root absent '+case,task.parent.exists(),False)
        for continuation in (False,True):
            path=CT.bounded_evidence(task,'truth_run_01','20991231T235959.999999Z',False,continuation)
            length=len(str(path))+len('/connections/'+'0'*24+'_nvidia-smi/connection_failure.json')
            check('native bounded path '+case+' continuation='+str(continuation),length<=240,True)
            rows.append(dict(path=str(path),observed_length=length,maximum=240))
    sys.path.pop(0)
with (R/'records/DESKTOP_CONTROLS.json').open('x',encoding='utf-8') as f:json.dump(dict(passed=True,rows=rows),f,indent=2)
print('DESKTOP_CONTROLS_PASS',flush=True)
