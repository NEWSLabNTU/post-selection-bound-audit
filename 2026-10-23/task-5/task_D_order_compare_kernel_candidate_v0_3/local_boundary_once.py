"""Actual entry to outer transport only; one real local ssh-keygen, zero SSH."""
import hashlib
import json
import locale
from pathlib import Path
import sys
import time
from unittest.mock import patch

import validation_entry
import launch_once
from contract import CASES

ROOT=Path(__file__).parent
OUT=ROOT/'local_evidence/entry_boundary'

class StopBeforeSSH(RuntimeError):pass

def put(name,value):
    path=OUT/name
    raw=value if isinstance(value,bytes) else (json.dumps(value,ensure_ascii=True,indent=2)+'\n').encode('ascii')
    with path.open('xb') as target:target.write(raw)

def main():
    if OUT.exists():raise FileExistsError('one local boundary observation only')
    OUT.mkdir(parents=False)
    manifest=(ROOT/'FILES.json').read_bytes();digest=hashlib.sha256(manifest).hexdigest()
    fixture=json.loads((ROOT/'fixtures/PRIOR_APPROVAL_REFERENCE_NOT_REUSABLE.json').read_text(encoding='utf-8'))
    fixture.update(manifest_sha256=digest,entry_sha256=hashlib.sha256((ROOT/'validation_entry.py').read_bytes()).hexdigest(),
        scope='LOCAL_TEST_FIXTURE_STOP_BEFORE_SSH',fixture_scope='LOCAL_TEST_FIXTURE_NO_SERVER_AUTHORITY',test_only=True)
    put('LOCAL_TEST_FIXTURE_APPROVAL.json',fixture)
    audit=[];profiles=[];boundary=[]
    def audit_hook(event,args):
        if event=='subprocess.Popen':audit.append({'event':event,'executable':str(args[0]),'argv':args[1]})
    def profile(frame,event,arg):
        if event=='return' and frame.f_code.co_name=='pinned_ed25519_keys' and frame.f_code.co_filename==validation_entry.__file__:
            profiles.append(arg)
    def stop_transport(argv,data,disconnect=False):
        row={'argv':argv,'payload_bytes':len(data),'payload_sha256':hashlib.sha256(data).hexdigest(),
             'disconnect':disconnect,'stop':'STOP_BEFORE_SSH'}
        boundary.append(row);put('boundary_payload.py',data)
        raise StopBeforeSSH('STOP_BEFORE_SSH')
    argv=launch_once.entry_argv(sys.executable,ROOT,OUT/'LOCAL_TEST_FIXTURE_APPROVAL.json',
                                ROOT/'TRANSPORT_ASCII.json',OUT/'entry_output')
    # entry_argv normally targets output/cases; its parent is local evidence here.
    (OUT/'entry_output').mkdir()
    sys.addaudithook(audit_hook)
    saved_profile=sys.getprofile();sys.setprofile(profile);started=time.time_ns();error=None
    try:
        # Only the outer transport implementation is replaced. __file__, approval,
        # manifest, config, payload and ssh-keygen execution are real.
        with patch.object(sys,'argv',argv[3:]),patch.object(validation_entry,'transport',side_effect=stop_transport):
            validation_entry.main()
    except BaseException as exc:error=type(exc).__name__+': '+str(exc)
    finally:sys.setprofile(saved_profile)
    observed={'started_ns':started,'finished_ns':time.time_ns(),'python':sys.version,'executable':sys.executable,
        'default_encoding':locale.getpreferredencoding(False),'entry_argv':argv,'manifest_sha256':digest,
        'approval_sha256':hashlib.sha256((OUT/'LOCAL_TEST_FIXTURE_APPROVAL.json').read_bytes()).hexdigest(),
        'transport_config_sha256':hashlib.sha256((ROOT/'TRANSPORT_ASCII.json').read_bytes()).hexdigest(),
        'public_key_validator_returns':profiles,'actual_subprocess_events':audit,'boundary_calls':boundary,'error':error,
        'mocked_function':'validation_entry.transport only','real_comparison':'BLOCKED_NOT_RUN'}
    observed['boundary_reached_once']=len(boundary)==1 and error=='StopBeforeSSH: STOP_BEFORE_SSH'
    observed['only_local_keygen_spawned']=len(audit)==1 and Path(audit[0]['executable']).name in ('ssh-keygen','ssh-keygen.exe')
    observed['ssh_spawned']=any(Path(x['executable']).name.lower() in ('ssh','ssh.exe') for x in audit)
    put('RAW_RESULT.json',observed)
    print(json.dumps(observed,ensure_ascii=True))
    return 0 if observed['boundary_reached_once'] and observed['only_local_keygen_spawned'] and not observed['ssh_spawned'] else 1

if __name__=='__main__':raise SystemExit(main())
