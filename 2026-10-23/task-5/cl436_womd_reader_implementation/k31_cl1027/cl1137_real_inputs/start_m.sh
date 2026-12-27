set -euo pipefail
umask 077
cd /mnt/evo/thsxw/cl1137_reader_real_inputs
export TMPDIR=$PWD CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
date -Is
nice -n 15 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import os,shutil,sys
mem=int(next(l.split()[1] for l in open('/proc/meminfo') if l.startswith('MemAvailable:')))*1024
disk=shutil.disk_usage('.').free
print('available_memory_bytes',mem,'min',4*2**30,'load',os.getloadavg(),'free_evo_bytes',disk,'min',77*2**30,'nice',os.nice(0))
assert mem>=4*2**30 and disk>=77*2**30
PY
nice -n 15 ionice -c3 sha256sum -c - <<'HASHES'
6d9e66da845ee73a3ae35f88f365de8288d7b5f709ab47f85018b50915fefa0e  msrc/verify_mtr06.py
485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798  msrc/139__s07_formal__HEADER.json
d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8  msrc/139__s08_formal__HEADER.json
a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca  msrc/adapter.py
7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90  inputs/windows.jsonl
cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f  inputs/indexes/cache/WINDOWS.jsonl
ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d  inputs/indexes/EXCLUDED_INPUT_WINDOWS.jsonl
968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac  inputs/indexes/stage0/windows.jsonl
HASHES
date -Is
nice -n 15 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u msrc/verify_mtr06.py
date -Is
