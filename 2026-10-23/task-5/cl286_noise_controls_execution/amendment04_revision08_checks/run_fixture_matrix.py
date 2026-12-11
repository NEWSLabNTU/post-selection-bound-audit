"""Prepare and run four saved synthetic cases; stop on any unexpected result."""
from pathlib import Path
import hashlib,io,json,subprocess,sys,tarfile,time
from run_probe_before import C,T,R,REMOTE,SSH,SCP,TARGET,OPTIONS,PYTHON,sha,save,command

def stage_inputs():
    scope=json.loads((R/'CANDIDATE_SCOPE.json').read_bytes())
    members={}
    for version,base,key in (('before',T,'before'),('after',T/'amendment04_revision08_candidate','after')):
        for name,expected in scope[key].items():
            assert sha(base/name)==expected
            members['code_'+version+'/'+name]=(base/name).read_bytes()
    for path in sorted((C/'test_sources').iterdir()):members['test_sources/'+path.name]=path.read_bytes()
    archive=C/'fixture_bundle.tar'
    with archive.open('xb') as stream:
        with tarfile.open(fileobj=stream,mode='w') as bundle:
            for name,body in sorted(members.items()):
                info=tarfile.TarInfo(name);info.size=len(body);info.mtime=0;info.mode=0o644
                bundle.addfile(info,io.BytesIO(body))
    save(C/'fixture_bundle_reference.json',dict(sha256=sha(archive),members={name:hashlib.sha256(body).hexdigest() for name,body in members.items()}))

if __name__=='__main__':
    scripts={str(path):sha(path) for path in (Path(__file__),C/'remote_fixture_case.py',C/'remote_fixture_setup.py',C/'run_probe_before.py')}
    save(R/'fixture_matrix.before.json',dict(at=time.time(),scripts=scripts))
    rc=1
    try:
        stage_inputs()
        command('fixture_nvidia_smi',[SSH,'-n','-T']+OPTIONS+[TARGET,'nvidia-smi'])
        command('upload_fixture_bundle',[SCP]+OPTIONS+[str(C/'fixture_bundle.tar'),str(C/'fixture_bundle_reference.json'),str(C/'remote_fixture_setup.py'),str(C/'remote_fixture_case.py'),TARGET+':'+REMOTE+'/'])
        prefix='nice -n 19 ionice -c2 -n7 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 '+PYTHON+' -B '
        command('fixture_setup',[SSH,'-n','-T']+OPTIONS+[TARGET,prefix+REMOTE+'/remote_fixture_setup.py'])
        for version,fixture in (('before','old'),('before','distinct'),('after','old'),('after','distinct')):
            label='fixture_'+version+'_'+fixture
            command(label,[SSH,'-n','-T']+OPTIONS+[TARGET,prefix+REMOTE+'/remote_fixture_case.py '+version+' '+fixture],timeout=1500)
            print(json.dumps(dict(case=label,rc=0,stdout=str(R/(label+'.stdout.txt')))),flush=True)
            for name in ('FIRST_RESULT.json','PASSED.json','observations.jsonl'):
                command('fetch_'+label+'_'+name.replace('.','_'),[SCP]+OPTIONS+[TARGET+':'+REMOTE+'/cases/'+version+'_'+fixture+'/'+name,str(R/(label+'.'+name))])
        rc=0
    finally:
        after={path:sha(path) for path in scripts}
        save(R/'fixture_matrix.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=after==scripts))
    assert after==scripts
    print(json.dumps(dict(rc=rc,scripts_unchanged=True,four_expected_results_verified=True)))
