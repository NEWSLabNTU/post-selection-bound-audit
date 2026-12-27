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
b3951b2bf40021fc03e5d6bc7e6b007ded1be3e0617f31e9c29153f134fa06d9  ksrc/run_k31.py
d43f1508311fba53cd8602b3e502a226a9cea3f110a343426336b479676d8531  ksrc/history_k31.py
23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455  ksrc/policies.py
7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af  ksrc/features_v1.py
3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a  inputs/scenario_descriptor_set.pb
7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90  inputs/windows.jsonl
cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f  inputs/indexes/cache/WINDOWS.jsonl
ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d  inputs/indexes/EXCLUDED_INPUT_WINDOWS.jsonl
968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac  inputs/indexes/stage0/windows.jsonl
83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794  inputs/native_history_stream_v1.tar
HASHES
date -Is
nice -n 15 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u ksrc/run_k31.py
date -Is
