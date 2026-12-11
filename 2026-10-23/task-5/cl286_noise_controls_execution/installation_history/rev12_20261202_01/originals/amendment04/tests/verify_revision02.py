"""Archive complete local execution evidence and reject source drift during each verification group."""
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
TEST=Path(__file__).resolve().parent;PKG=TEST.parent;TASK=PKG.parent
group=sys.argv[1];tag=sys.argv[2] if len(sys.argv)>2 else datetime.now().strftime('%Y%m%dT%H%M%S')
dest=TASK/'amendment04_work/revision02_verified'/tag/group;dest.mkdir(parents=True,exist_ok=False)
root=Path('/tmp/cl286_amendment04_tests')/('rev02_'+tag+'_'+group);root.mkdir(parents=True)
def hashes():return {p.relative_to(PKG).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in PKG.rglob('*') if p.is_file() and p.suffix in ('.py','.json','.md') and 'tests' not in p.relative_to(PKG).parts and p.name!='manifest.json'}
source=hashes();env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',CL286_TEST_RUN_ROOT=str(root))
stop=['manifest','config','import','shadow import','h5 identity','four','three','boundary four','cross barred','cross unknown','wrapper rc','reconcile','m mismatch']
jobs={
 'r02unit':[('r02unit','revision02.py',['pending_paths','process','expiry'],None)],
 'r02preflight':[('r02preflight','revision02.py',['readonly','preflight_expiry'],None)],
 'r02access':[('r02access','revision02.py',['first_launch','payload','marker'],None)],
 'r02marker':[('r02marker','revision02.py',['marker'],None)],
 'r02payload':[('r02payload','revision02.py',['payload_unlogged'],None)],
 'r02cross':[('r02cross','revision02.py',['r02_staging','r02_copy','r02_promote'],None)],
 'legacy':[('legacy','acceptance.py',[],None),('stop','verify_stops.py',stop,None),('new','new_acceptance.py',['early','marker','permits','transport'],None),('preflight_inputs','new_acceptance.py',['preflight_inputs'],None),('preflight','new_acceptance.py',['preflight'],None),('controller','new_acceptance.py',['controller_stop','controller_preflight','controller_success255'],None)],
 'lifecycle':[('unit','transport04.py',[],None),('lifecycle','lifecycle04.py',['paused_training','kill_attach','network_wait','proof_crash','between_roles','interrupted_open','preflight_continue','ack_timeout','conflicting_entry'],None)],
 'fullscale':[('fullscale','lifecycle04.py',['fullscale_disconnect'],None)],
 'access':[('access','revision01.py',['mid_open','parent_after_marker','parent_after_actual','worker_after_actual','parent_before_journal','constructor_exit','timeout','probe'],None)],
 'startup':[('startup','revision01.py',['startup_'+f for f in ('intent','request_intent','request','history','current','heartbeat','before_prepared','prepared')],None)],
 'cross':[('cross','revision01.py',['cross_staging','cross_authorized','cross_promoted','cross_checkpoint'],None)],
 'newunit':[('newunit','revision01.py',['process','data','torn'],None)],
 'extra':[('extra','revision01.py',['committed','startup_directory'],None)],
 'preflight_start':[('preflight_start','revision01.py',['preflight_identity'],None)],
 'scope':[('guards','probe_guards.py',None,'stdout'),('revision03','revision03.py',None,'REVISION03.json')]
}[group]
records=[];all_passed=True
for label,script,args,capture in jobs:
    out=dest/label;out.mkdir();scratch=root/label
    call_env=dict(env,CL286_TEST_TRACE=str(scratch/'trace'))
    argv=[sys.executable,'-S','-B',str(TEST/script)]+([str(scratch)]+args if args is not None else [])
    record=dict(case=label,argv=argv,started=datetime.now().astimezone().isoformat(),production_sources=source,test_sha256=hashlib.sha256((TEST/script).read_bytes()).hexdigest())
    print('starting',group,label,flush=True)
    with (out/'stdout.txt').open('xb') as stdout,(out/'stderr.txt').open('xb') as stderr:
        p=subprocess.run(argv,env=call_env,stdout=stdout,stderr=stderr)
    record.update(rc=p.returncode,ended=datetime.now().astimezone().isoformat(),source_unchanged=hashes()==source)
    if capture=='stdout':
        (out/'results.json').write_bytes((out/'stdout.txt').read_bytes())
    elif capture:shutil.copyfile(TASK/'amendment04_checks'/capture,out/'results.json')
    elif (scratch/'results.json').exists():shutil.copyfile(scratch/'results.json',out/'results.json')
    result=json.loads((out/'results.json').read_bytes()) if (out/'results.json').exists() else dict(passed=False)
    record.update(passed=bool(result['passed']) and not p.returncode and record['source_unchanged'],assertions=len(result.get('checks',[])))
    records.append(record);all_passed &= record['passed']
    print(label,'passed',record['passed'],'assertions',record['assertions'],flush=True)
    (dest/'EXECUTIONS.json').write_bytes((json.dumps(dict(records=records,scratch=str(root),passed=all_passed),indent=2)+'\n').encode())
    if not record['passed']:
        print((out/'stderr.txt').read_text(errors='replace')[-2500:],flush=True)
        print(json.dumps(result.get('exceptions',[]),ensure_ascii=False)[-2500:],flush=True)
        break
archive=dest/'LOCAL_EVIDENCE.tar.gz'
with tarfile.open(archive,'w:gz',compresslevel=1) as tar:tar.add(root,arcname=root.name)
h=hashlib.sha256()
with archive.open('rb') as stream:
    for chunk in iter(lambda:stream.read(8*1024*1024),b''):h.update(chunk)
(dest/'completion.json').write_bytes((json.dumps(dict(passed=all_passed,archive_sha256=h.hexdigest(),production_sources=source),indent=2)+'\n').encode())
raise SystemExit(0 if all_passed else 1)
