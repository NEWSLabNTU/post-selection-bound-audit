set -eu
umask 077
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 15 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import sys,os,shutil,numpy,google.protobuf,datetime
from pathlib import Path
r=Path('/mnt/evo/thsxw/cl1137_reader_real_inputs')
free=shutil.disk_usage('/mnt/evo').free
mem=int(next(l.split()[1] for l in open('/proc/meminfo') if l.startswith('MemAvailable:')))*1024
print(datetime.datetime.now().astimezone(),sys.executable,sys.version,numpy.__version__,google.protobuf.__version__,free,mem,os.getloadavg(), 'need disk 81 GiB, RAM 4 GiB')
assert free>=81*2**30 and mem>=4*2**30
r.mkdir(mode=0o700)
for item in ['ksrc','msrc','inputs','inputs/indexes','inputs/indexes/cache','inputs/indexes/stage0','records']:
    (r/item).mkdir()
print('ROOT_READY',r)
PY
