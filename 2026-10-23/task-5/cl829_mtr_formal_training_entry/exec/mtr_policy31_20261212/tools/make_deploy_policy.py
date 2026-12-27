"""Write one script for 241: the runtime as hex text in a new rehearsal root, digests checked, then the CL1012 rehearsal and the MTR checks on CPU.
usage: python -B make_deploy_policy.py BUILD_DIR ROOT_NAME MANIFEST_SHA256 OUT.sh"""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
build, name, manifest, out = H / sys.argv[1] / 'runtime', sys.argv[2], sys.argv[3], H / sys.argv[4]
if out.exists():
    sys.exit('exists')
data = {p.relative_to(build).as_posix(): p.read_bytes() for p in sorted(build.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
if sha(data['RUNTIME_SHA256.txt']) != manifest:
    sys.exit('manifest')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as t:
    for n, b in data.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
raw = buf.getvalue()
h = raw.hex()
L = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
df -h --output=avail /home/thsxw | tail -1
root=/home/thsxw/cl829_mtr_policy/NAME
date -Is
test ! -e "$root"
mkdir -p -m 700 "$root/runtime"
cd "$root/runtime"
cat > ../pkg.hex <<'HEXEND'
HEX
HEXEND
xxd -r -p ../pkg.hex > ../pkg.tgz
echo 'TGZ  ../pkg.tgz' | sha256sum -c
tar -xzf ../pkg.tgz --no-same-owner
test "$(sha256sum RUNTIME_SHA256.txt | cut -d' ' -f1)" = MANIFEST
sha256sum -c --quiet RUNTIME_SHA256.txt
echo DEPLOY_DONE
cat > ../run.sh <<'RUNEND'
set -u
root=/home/thsxw/cl829_mtr_policy/NAME
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH="$root/runtime" PYTHONUNBUFFERED=1
cd "$root/runtime"
feature=/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features
test "$(sha256sum "$feature/MANIFEST.json" | cut -d' ' -f1)" = 47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267 && echo FEATURES_SAME
"$py" -B -m policy31.cl1012_r1.verify_l "$feature/eval_windows.csv"; echo VERIFY_L_RC $?
"$py" -B -m policy31.cl1012_r1.rehearse_r2 "$root"; echo REHEARSE_RC $?
s=/home/thsxw/cl829_mtr_scoring/rehearsal_s06/r2/normal.primary/formal
idx=/home/thsxw/cl829_mtr_scoring/rehearsal_s06/INDEXDIR
"$py" -B -m policy31.cl1012_r1.mtr_checks "$root/FAKE_REAL_PROFILE.json" "$idx" 8ea7f3785c38b9736e49fb6a49cafe78c9365e323a263df9eadcf8053f1c5925 "$s" "$root/mtr_checks"; echo MTR_CHECKS_RC $?
date -Is
echo POLICY31_END
RUNEND
setsid nohup nice -n 15 ionice -c 2 -n 7 bash ../run.sh > ../run.log 2>&1 < /dev/null &
echo PID $!'''
index_dir = sys.argv[5]
L = L.replace('NAME', name).replace('TGZ', sha(raw)).replace('= MANIFEST', '= ' + manifest).replace('/home/thsxw/cl829_mtr_scoring/rehearsal_s06/INDEXDIR', index_dir)
L = L.replace('\nHEX\n', '\n' + '\n'.join(h[i:i + 120] for i in range(0, len(h), 120)) + '\n')
out.write_bytes((L + '\n').encode())
print(sha(out.read_bytes()), out.name, len(raw))
