"""Create a deployable CL1012 runtime archive and the isolated CPU bootstrap; never launch formal tasks."""
import base64, hashlib, io, sys, tarfile
from pathlib import Path
t,plan=map(Path,sys.argv[1:3])
plan_sha,run=sys.argv[3:]
assert hashlib.sha256(plan.read_bytes()).hexdigest()==plan_sha
assert run.startswith('wayformer_nuplan_policy31_rehearsal_20261211_cl1012_') and run.isascii() and run.isidentifier()
ports=t/'wayformer_posttraining_ports'; p=ports/'policy31'; b=p/'bindings_20261211'; o=p/'cl1012_r1'
m={}
for line in (b/'CL1010_RUNTIME_SHA256.txt').read_text().splitlines():
    h,n=line.split('  ',1)
    if n=='ACCEPTANCE_PLAN.md': continue
    if n.startswith('inputs/'): f=t/'cl224_policy_label_variants/v1_2/code'/n
    elif n.startswith('wfledger/'): f=t/'cl471_wayformer_training/cl787_stage_a'/n
    else: f=ports/n
    blob=f.read_bytes()
    if hashlib.sha256(blob).hexdigest()!=h: raise RuntimeError('old runtime byte mismatch: '+n)
    m[n]=blob
for f in sorted(o.iterdir()):
    if f.suffix in ('.py','.sh') and not f.name.startswith('package_cl1012'):
        m['policy31/cl1012_r1/'+f.name]=f.read_bytes()
m['ACCEPTANCE_PLAN.md']=plan.read_bytes()
manifest=''.join(f'{hashlib.sha256(blob).hexdigest()}  {n}\n' for n,blob in sorted(m.items())).encode()
manifest_sha=hashlib.sha256(manifest).hexdigest()
m['RUNTIME_SHA256.txt']=manifest
buf=io.BytesIO()
with tarfile.open(fileobj=buf,mode='w:gz') as tr:
    for n,data in sorted(m.items()):
        hdr=tarfile.TarInfo(n); hdr.size=len(data); hdr.mode=0o644
        tr.addfile(hdr,io.BytesIO(data))
def emit(n,data):
    (o/n).write_bytes(data); print(hashlib.sha256(data).hexdigest(),n)
emit('CL1012_RUNTIME_SHA256.txt',manifest)
emit('CL1012_RUNTIME.tar.gz',buf.getvalue())
s='''set -eu
nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
umask 077
root="$HOME/cl788/RUN_NAME"
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Is
mkdir "$root"
mkdir "$root/runtime"
printf %s 'PAYLOAD' | base64 -d | tar xz -C "$root/runtime"
cd "$root/runtime"
test "$(sha256sum RUNTIME_SHA256.txt | cut -d' ' -f1)" = 'MANIFEST'
test "$(sha256sum ACCEPTANCE_PLAN.md | cut -d' ' -f1)" = 'PLAN'
sha256sum -c RUNTIME_SHA256.txt
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH="$root/runtime"
feature="$HOME/cl788/wayformer_nuplan_policy31_bind_20261211/features"
test "$(sha256sum "$feature/MANIFEST.json" | cut -d' ' -f1)" = '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267'
printf 'WF31_FEATURE_INPUT_SHA '; sha256sum "$feature/eval_windows.csv"
nice -n 15 ionice -c 2 -n 7 "$py" -B -m policy31.cl1012_r1.verify_l "$feature/eval_windows.csv"
nice -n 15 ionice -c 2 -n 7 "$py" -B -m policy31.cl1012_r1.rehearse_r2 "$root"
date -Is
'''.replace('RUN_NAME',run).replace('PAYLOAD',base64.b64encode(buf.getvalue()).decode()).replace("'MANIFEST'","'"+manifest_sha+"'").replace("'PLAN'","'"+plan_sha+"'")
emit('stage_and_rehearse_cl1012_241.sh',s.encode())
