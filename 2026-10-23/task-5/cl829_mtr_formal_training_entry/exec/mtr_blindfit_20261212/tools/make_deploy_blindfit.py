"""Write one script for 241: the blind-fit code as hex text in a new folder, digests checked, then the unit tests on CPU (detached).
usage: python -B make_deploy_blindfit.py BUILD_DIR REMOTE_NAME OUT.sh"""
import hashlib
import io
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
build, name, out = H / sys.argv[1], sys.argv[2], H / sys.argv[3]
if out.exists():
    sys.exit('exists')
data = {p.relative_to(build / 'code').as_posix(): p.read_bytes() for p in sorted((build / 'code').rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
data['SHA256SUMS.txt'] = (build / 'SHA256SUMS.txt').read_bytes()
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
root=/home/thsxw/cl829_mtr_policy/@NAME@
date -Is
test ! -e "$root"
mkdir -p -m 700 "$root/code" "$root/tmp"
cd "$root/code"
cat > ../pkg.hex <<'HEXEND'
@HEX@
HEXEND
xxd -r -p ../pkg.hex > ../pkg.tgz
echo '@TGZ@  ../pkg.tgz' | sha256sum -c
tar -xzf ../pkg.tgz --no-same-owner
sha256sum -c --quiet SHA256SUMS.txt
echo DEPLOY_DONE
cat > ../run_tests.sh <<'RUNEND'
set -u
root=/home/thsxw/cl829_mtr_policy/@NAME@
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 TMPDIR="$root/tmp" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
cd "$root/code"
date -Is
"$py" -B -m unittest -v tests.test_cl449 tests.test_cl449_supp02; echo UNIT_RC $?
date -Is
echo BLINDFIT_UNIT_END
RUNEND
setsid nohup nice -n 15 ionice -c 2 -n 7 bash ../run_tests.sh > ../unit.log 2>&1 < /dev/null &
echo PID $!'''
L = L.replace('@NAME@', name).replace('@TGZ@', sha(raw)).replace('@HEX@', '\n'.join(h[i:i + 120] for i in range(0, len(h), 120)))
out.write_bytes((L + '\n').encode())
print(sha(out.read_bytes()), out.name, len(raw))
