from pathlib import Path
from datetime import datetime
import hashlib,json,os,subprocess,sys,time
C=Path(__file__).resolve().parent;ref=json.loads((C/'reference.json').read_bytes())
I=ref['identity'];ROOT=Path(I['remote_work']);checks=[]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def eq(name,a,b):
    checks.append(dict(name=name,actual=a,expected=b,match=a==b))
    if a!=b:
        print(json.dumps(dict(checks=checks,failed=name)));raise ValueError(name)
eq('freeze',sha(ROOT/'CODE_FREEZE_CL286_AMENDMENT_04.md'),I['freeze_sha256'])
eq('bindings',sha(ROOT/'BINDINGS_CL286_TRUTH_v3.json'),I['bindings_sha256'])
eq('manifest_sha',sha(ROOT/'amendment04/manifest.json'),I['manifest_sha256'])
manifest=json.loads((ROOT/'amendment04/manifest.json').read_bytes());eq('manifest',manifest,ref['manifest'])
for n,h in sorted(manifest.items()):eq('member:'+n,sha(ROOT/'amendment04'/n),h)
run=ROOT/'preflight_runs'/ref['facts']['run_id'];launch=json.loads((run/'launch.json').read_bytes())
eq('launch_identity',launch,ref['launch']);eq('launch_count',len(list((run/'launches').glob('*.json'))),1)
sys.path.insert(0,str(ROOT/'amendment04'));import cl286_truth as truth
eq('same_process',truth.same_process(launch),True);eq('group_present',truth.group_present(launch),True)
actual=truth.process_identity(launch['pid'],include_command=False)
for name in ('pid','start_ticks','boot_id','session','process_group','uid'):eq('live:'+name,actual[name],launch[name])
eq('nice',os.getpriority(os.PRIO_PROCESS,launch['pid']),19)
eq('ionice',subprocess.check_output(['ionice','-p',str(launch['pid'])],text=True).strip(),'best-effort: prio 7')
for key in 'abcdefgh':eq(key+'.json',sha(run/(key+'.json')),ref['steps'][key])
eq('terminal_present',(run/'terminal.json').exists(),False)
eq('journal_members',sorted(p.name for p in (run/'journal').glob('*.json')),['001_PREFLIGHT.receipt.json'])
eq('receipt_sha',sha(run/'journal/001_PREFLIGHT.receipt.json'),ref['receipt_sha'])
receipt=json.loads((run/'journal/001_PREFLIGHT.receipt.json').read_bytes())
deadline=datetime.fromisoformat(ref['facts']['receipt_expires']).timestamp()
eq('deadline_matches',abs(deadline-receipt['expires_epoch'])<0.00001,True)
eq('before_deadline',time.time()<deadline,True)
print(json.dumps(dict(passed=True,at=time.time(),checks=checks,check_count=len(checks),launch=launch,receipt=receipt,heartbeat=json.loads((run/'heartbeat.json').read_bytes()),deadline=deadline)))
