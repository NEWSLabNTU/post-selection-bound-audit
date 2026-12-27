#!/usr/bin/env bash
set -eu
nvidia-smi
date -Is
uptime
grep -E '^Mem(Total|Available):' /proc/meminfo
df -B1 --output=avail /home
b=/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211
du -sb "$b/features"
stat -c '%s %n' "$b/folds.csv" "$b/features/"{MANIFEST.json,eval_windows.csv,windows_index.csv,index_oi.npy,hcv_m_o.npy,hcv_m_i.npy,x_o.npy,columns_v1_0.csv} /home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json
for seed in 06 07 08; do
 d="/home/thsxw/cl812_s${seed}_rehearsal_01/ledgers/formal"
 stat -c '%s %n' "$d/HEADER.json" "$d/INDEX.json"
 sha256sum "$d/HEADER.json" "$d/INDEX.json"
 python3 -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); print(json.dumps({k:d.get(k) for k in ("schema","batch_size","packing","model","cache_sha256","code_sha256","K","slots","store","input_list_sha256")},sort_keys=True))' "$d/HEADER.json"
done
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -x /usr/bin/time
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 "$py" -I -B -c 'import torch,numpy,json; print(json.dumps(dict(torch=torch.__version__,cuda=str(torch.version.cuda),numpy=numpy.__version__)))'
