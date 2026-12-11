"""Execute saved P2 plan sequentially; no retry and no changes on failure."""
from pathlib import Path,PurePosixPath
import base64,hashlib,io,json,os,subprocess,sys,tarfile,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
scripts={str(p):sha(p) for p in C.glob('*p2*.py')};save('p2_cl558.before.json',dict(at=time.time(),scripts=scripts));rc=1
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def command(name,argv,data=None,timeout=None):
    save(name+'.argv.json',dict(argv=argv,input_sha256=None if data is None else hashlib.sha256(data).hexdigest()))
    with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:
        done=subprocess.run(argv,input=data,stdout=out,stderr=err,timeout=timeout)
    save(name+'.exit.json',dict(at=time.time(),rc=done.returncode))
    assert done.returncode==0,(name,done.returncode)
try:
    command('p2_r1_nvidia',ssh+['nvidia-smi'],timeout=90)
    command('p2_r1_build',ssh+['nice -n 19 ionice -c2 -n7 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 '+py+' -B -'],(C/'p2_r1_upload_and_build.py').read_bytes(),timeout=900)
    lines=[l for l in (R/'p2_r1_build.stdout.txt').read_text(encoding='utf-8').splitlines() if l.startswith('CL540_BUILT ')];assert len(lines)==1
    info=json.loads(lines[0][12:]);blob=base64.b64decode(info.pop('archive_base64'));assert hashlib.sha256(blob).hexdigest()==info['archive_sha256'];save('p2_r1_build_metadata.json',info)
    root=B/'p2c558_01';root.mkdir();task=root/'task';task.mkdir()
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        for item in tar.getmembers():
            name=PurePosixPath(item.name);assert item.isfile() and not name.is_absolute() and '..' not in name.parts
            raw=tar.extractfile(item).read();assert hashlib.sha256(raw).hexdigest()==info['members'][item.name]
            p=task.joinpath(*name.parts);p.parent.mkdir(parents=True,exist_ok=True)
            with p.open('xb') as f:f.write(raw)
    formal=B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()
    with log.open('xb') as f:f.write(formal.read_bytes())
    command('p2_r1_native',[sys.executable,'-B',str(C/'p2_r1_native_driver.py')])
    rc=0
finally:
    after={p:sha(Path(p)) for p in scripts};save('p2_cl558.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=scripts==after));assert scripts==after
print(json.dumps(dict(rc=rc)))
