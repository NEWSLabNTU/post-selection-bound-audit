"""Read-only pre-attach check: package, original live identity, a-h, receipt, deadline."""
from pathlib import Path
from datetime import datetime
import hashlib,json,os,subprocess,sys,time
C=Path(__file__).resolve().parent
ref=json.loads((C/'reference.json').read_bytes()); I=ref['identity'];ROOT=Path(I['remote_work'])
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
checks=[]
def equal(name,actual,expected):
    checks.append(dict(name=name,actual=actual,expected=expected,match=actual==expected))
    if actual!=expected:
        print(json.dumps(dict(checks=checks,failed=name)));raise ValueError(name)
equal('freeze_sha',sha(ROOT/'CODE_FREEZE_CL286_AMENDMENT_04.md'),I['freeze_sha256'])
equal('bindings_sha',sha(ROOT/'BINDINGS_CL286_TRUTH_v3.json'),I['bindings_sha256'])
equal('manifest_sha',sha(ROOT/'amendment04/manifest.json'),I['manifest_sha256'])
manifest=json.loads((ROOT/'amendment04/manifest.json').read_bytes())
equal('manifest',manifest,ref['manifest'])
for name,digest in sorted(manifest.items()):equal('member:'+name,sha(ROOT/'amendment04'/name),digest)
run=ROOT/'preflight_runs'/ref['facts']['run_id'];launch=json.loads((run/'launch.json').read_bytes())
equal('launch_identity',launch,ref['launch'])
equal('launch_history_count',len(list((run/'launches').glob('*.json'))),1)
sys.path.insert(0,str(ROOT/'amendment04'));import cl286_truth as truth
equal('same_process',truth.same_process(launch),True)
equal('group_present',truth.group_present(launch),True)
actual=truth.process_identity(launch['pid'],include_command=False)
for name in ('pid','start_ticks','boot_id','session','process_group','uid'):equal('live:'+name,actual[name],launch[name])
equal('nice',os.getpriority(os.PRIO_PROCESS,launch['pid']),19)
equal('ionice',subprocess.check_output(['ionice','-p',str(launch['pid'])],text=True).strip(),'best-effort: prio 7')
for key in 'abcdefgh':equal(key+'.json',sha(run/(key+'.json')),ref['steps'][key])
equal('terminal_present',(run/'terminal.json').exists(),False)
names=sorted(p.name for p in (run/'journal').glob('*.json'))
equal('journal_members',names,['001_PREFLIGHT.receipt.json'])
equal('receipt_sha',sha(run/'journal/001_PREFLIGHT.receipt.json'),ref['receipt_sha'])
receipt=json.loads((run/'journal/001_PREFLIGHT.receipt.json').read_bytes())
deadline=datetime.fromisoformat(ref['facts']['receipt_expires']).timestamp()
equal('deadline_from_facts_matches_receipt',abs(deadline-receipt['expires_epoch'])<0.00001,True)
equal('before_deadline',time.time()<deadline,True)
print(json.dumps(dict(passed=True,at=time.time(),checks=checks,check_count=len(checks),launch=launch,receipt=receipt,heartbeat=json.loads((run/'heartbeat.json').read_bytes()),deadline=deadline)))
