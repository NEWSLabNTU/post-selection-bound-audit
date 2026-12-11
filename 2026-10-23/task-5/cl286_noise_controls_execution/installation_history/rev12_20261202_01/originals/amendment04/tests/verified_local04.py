"""Final local verification, with immutable production-source snapshot for the whole run."""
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
OUT=TASK/'amendment04_checks';DEST=TASK/'amendment04_work/verified'
root=Path('/tmp/cl286_amendment04_tests')/('verified_'+datetime.now().strftime('%Y%m%dT%H%M%S'))
root.mkdir(parents=True);DEST.mkdir(exist_ok=False)
def hashes():return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(PKG.glob('cl286_*.py'))}
source=hashes()
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',CL286_TEST_RUN_ROOT=str(root))
stops=['manifest','config','import','shadow import','h5 identity','four','three','boundary four','cross barred','cross unknown','wrapper rc','reconcile','m mismatch']
jobs=[('legacy','acceptance.py',[],None),('stop','verify_stops.py',stops,None),
      ('new','new_acceptance.py',['early','marker','permits','transport'],None),
      ('preflight_inputs_v2','new_acceptance.py',['preflight_inputs'],None),
      ('preflight_v2','new_acceptance.py',['preflight'],None),
      ('controller_v2','new_acceptance.py',['controller_stop','controller_preflight','controller_success255'],None),
      ('unit','transport04.py',[],None),
      ('lifecycle','lifecycle04.py',['paused_training','kill_attach','network_wait','proof_crash','between_roles','interrupted_open','preflight_continue'],None),
      ('guards','probe_guards.py',None,'GUARD_PROBES.json'),('revision03','revision03.py',None,'REVISION03.json')]
records=[]
for label,script,args,capture in jobs:
    start=datetime.now().astimezone().isoformat();out=DEST/label;out.mkdir()
    call_env=dict(env,CL286_TEST_TRACE=str(root/label/'trace'))
    argv=[sys.executable,'-S','-B',str(TEST/script)]+([str(root/label)]+args if args is not None else [])
    print('Starting',label,flush=True)
    with (out/'stdout.txt').open('xb') as stdout,(out/'stderr.txt').open('xb') as stderr:
        p=subprocess.run(argv,env=call_env,stdout=stdout,stderr=stderr)
    record=dict(case=label,argv=argv,start=start,end=datetime.now().astimezone().isoformat(),rc=p.returncode,production_sha256=hashes())
    assert record['production_sha256']==source,'production sources changed during final verification'
    if capture=='GUARD_PROBES.json':
        data=json.loads((out/'stdout.txt').read_text());(OUT/capture).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if capture:shutil.copyfile(OUT/capture,out/'results.json')
    elif (root/label/'results.json').exists():shutil.copyfile(root/label/'results.json',out/'results.json')
    if (root/label/'trace').exists():shutil.copytree(root/label/'trace',out/'trace')
    if (out/'results.json').exists():
        data=json.loads((out/'results.json').read_text());record['passed']=data['passed'];record['assertions']=len(data['checks'])
    else:record['passed']=False
    records.append(record)
    (DEST/'EXECUTIONS.json').write_text(json.dumps(dict(scratch=str(root),records=records),indent=2)+'\n')
    print(label,'rc',p.returncode,'assertions',record.get('assertions'),'passed',record['passed'],flush=True)
    if p.returncode or not record['passed']:
        print((out/'stdout.txt').read_text()[-4000:]);print((out/'stderr.txt').read_text()[-4000:]);raise SystemExit(1)
archive=DEST/'VERIFIED_LOCAL_EVIDENCE.tar.gz'
with tarfile.open(archive,'w:gz',compresslevel=1) as bundle:bundle.add(root,arcname=root.name)
h=hashlib.sha256()
with archive.open('rb') as stream:
    for chunk in iter(lambda:stream.read(8*1024*1024),b''):h.update(chunk)
(DEST/'completion.json').write_text(json.dumps(dict(at=datetime.now().astimezone().isoformat(),archive_sha256=h.hexdigest(),production_sha256=source,passed=True),indent=2)+'\n')
print('Verified complete',h.hexdigest(),flush=True)
