"""One new namespace, extract verified archive, run finite test once detached."""
import hashlib,json,os,subprocess,tarfile
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a1')
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
assert P.is_dir() and not (P/'package').exists() and not (P/'controller.launch.json').exists()
archive=P/'package.tar'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='41e25f1ae0685f0449f9743db21eb67aa5d553d3e5e390bfdb2978852a66cb22'
with tarfile.open(archive) as t:
    for m in t.getmembers():
        dest=(P/m.name).resolve()
        assert P in dest.parents and (m.isfile() or m.isdir()) and not m.issym() and not m.islnk()
    t.extractall(P)
files=json.loads((P/'package/FILES.json').read_text())
for name,digest in files.items():assert hashlib.sha256((P/'package'/name).read_bytes()).hexdigest()==digest
env=dict(os.environ);env.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
argv=['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B',str(P/'package/run_isolated.py')]
with (P/'controller.stdout').open('xb') as out,(P/'controller.stderr').open('xb') as err:
    proc=subprocess.Popen(argv,cwd=P,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
stat=Path('/proc',str(proc.pid),'stat').read_text().rsplit(')',1)[1].split()
r={'pid':proc.pid,'start_ticks':int(stat[19]),'argv':argv,'files_verified':len(files),'nvidia_smi':gpu.stdout}
with (P/'controller.launch.json').open('x') as f:json.dump(r,f,indent=2)
print(json.dumps(r))
