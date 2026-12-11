"""Saved CL519 local driver. Only exclusive new records and a new remote probe dir."""
from pathlib import Path
import hashlib,json,subprocess,sys,time

C=Path(__file__).resolve().parent
T=C.parent
R=C/'records'
REMOTE='/home/thsxw/cl131/cl286_rev08_20261122'
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe'
SCP=r'C:\Windows\System32\OpenSSH\scp.exe'
TARGET='thsxw@10.4.42.241'
OPTIONS=['-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20']
PYTHON='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def save(path,value):
    with path.open('x',encoding='utf-8') as stream:
        json.dump(value,stream,indent=2)

def command(label,argv,timeout=60):
    save(R/(label+'.argv.json'),argv)
    with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
        try:
            result=subprocess.run(argv,stdout=out,stderr=err,timeout=timeout)
        except BaseException as exc:
            save(R/(label+'.exit.json'),dict(error=repr(exc),at=time.time()))
            raise
    save(R/(label+'.exit.json'),dict(rc=result.returncode,at=time.time()))
    if result.returncode:
        raise RuntimeError(label+' failed, rc='+str(result.returncode))

if __name__=='__main__':
    R.mkdir(exist_ok=False)
    scripts={str(path):sha(path) for path in (Path(__file__),C/'probe_before.py')}
    candidate={name:sha(T/'amendment04'/name) for name in ('cl286_truth.py','cl286_roles.py','cl286_runtime.py','cl286_analysis.py','cl286_preflight.py','cl286_controller.py')}
    reference=dict(candidate=candidate,production_config_sha256=sha(T/'amendment04/config.json'))
    save(C/'probe_reference.json',reference)
    with (C/'production_config.json').open('xb') as stream:
        stream.write((T/'amendment04/config.json').read_bytes())
    save(R/'probe_before.before.json',dict(at=time.time(),scripts=scripts,reference=reference))
    rc=1
    try:
        command('nvidia_smi',[SSH,'-n','-T']+OPTIONS+[TARGET,'nvidia-smi'])
        command('create_probe_directory',[SSH,'-n','-T']+OPTIONS+[TARGET,'nice -n 19 ionice -c2 -n7 mkdir -m 700 '+REMOTE])
        command('upload_probe',[SCP]+OPTIONS+[str(C/'probe_before.py'),str(C/'production_config.json'),str(C/'probe_reference.json'),TARGET+':'+REMOTE+'/'])
        command('probe_before',[SSH,'-n','-T']+OPTIONS+[TARGET,'nice -n 19 ionice -c2 -n7 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 '+PYTHON+' -B '+REMOTE+'/probe_before.py'],timeout=300)
        rc=0
    finally:
        after={path:sha(path) for path in scripts}
        save(R/'probe_before.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=after==scripts))
    assert after==scripts
    print((R/'probe_before.stdout.txt').read_text(encoding='utf-8'))
    print(json.dumps(dict(rc=rc,scripts_unchanged=True,records=str(R))))
