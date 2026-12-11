#!/bin/bash
# NDPNet 06 WOMD; invoke only after the owner separately releases this exact full run.
set -eu
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
N=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/private_ndpnet_s06_20261209
GPU=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
O="$W/ledger_ndpnet_20261006"
C="$N/epoch32.ckpt"
CK=acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b
AD=0c6702b56b373afb6a42fcba80d0589b51cd4a829e26aabb23ca614fcd6966d9
AC=36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
cd "$W"
test ! -e "$O"
test "$(cat runtime/ndp06_env_setup.exit)" = 0
printf '%s  %s\n' "$CK" "$C" '032e2341a893c93b01fc4a9d9ae27f2b614c8b9cd068fb02db32d40ba95ce69b' "$N/training_config.json" "$AD" entry/predict_ledger_243_ndpnet.py "$AC" entry/shared_actions.py '220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a' entry/registered_pool.py '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90' native_v1/windows.jsonl 'd36b6404b861e8633e5b87f4d5eda4a11cea2f8766ca4940c7d2aa325aedf293' entry/readback_ledger.py | sha256sum -c -
nvidia-smi --query-gpu=name,uuid,memory.free --format=csv,noheader
test "$(nvidia-smi --query-gpu=uuid --format=csv,noheader)" = "$GPU"
test -z "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)" || { echo GPU_BUSY; exit 2; }
df -B1 --output=avail "$W"
export CUDA_VISIBLE_DEVICES="$GPU" PYTHONDONTWRITEBYTECODE=1 TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "NDP06_FORMAL_START $(date --iso-8601=seconds) batch_size=1"
"$W/venv/bin/python" -B entry/predict_ledger_243_ndpnet.py --model ndpnet --seed 20261006 --checkpoint "$C" --inputs "$W/native_v1" --output "$O" --device cuda:0
CUDA_VISIBLE_DEVICES= "$W/venv/bin/python" -B entry/readback_ledger.py --ledger "$O" --index "$W/native_v1/windows.jsonl" --model ndpnet --seed 20261006 --checkpoint-sha "$CK" --adapter-sha "$AD" --actions-sha "$AC"
echo "NDP06_FORMAL_READBACK_COMPLETE $(date --iso-8601=seconds)"
