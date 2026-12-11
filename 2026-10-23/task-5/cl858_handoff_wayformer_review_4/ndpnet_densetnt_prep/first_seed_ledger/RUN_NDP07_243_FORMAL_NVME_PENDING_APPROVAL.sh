#!/bin/bash
# DRAFT only. Do not run without a separate owner release for seed 07.
set -eu
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
S="$HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210"
C="$S/weights/epoch32.ckpt"
A="$W/entry/predict_ledger_243_ndpnet_s07_progress.py"
I="$S/native_v1"
O="$S/ledger_ndpnet_20261007"
G=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
test ! -e "$O"
test "$(findmnt -T "$S" -n -o SOURCE)" = /dev/nvme1n1p1
test "$(nvidia-smi --query-gpu=uuid --format=csv,noheader)" = "$G"
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
df -B1 --output=avail "$S"
sha256sum -c <<EOF_SUMS
6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e  $C
0acf72e2f8b3799e4d0508b963b29e71925b5194fe41b4c513fe7f82b10a8225  $S/weights/training_config.json
7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90  $I/windows.jsonl
c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2  $A
36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a  $W/entry/shared_actions.py
d36b6404b861e8633e5b87f4d5eda4a11cea2f8766ca4940c7d2aa325aedf293  $W/entry/readback_ledger.py
EOF_SUMS
cd "$W"
export CUDA_VISIBLE_DEVICES="$G" PYTHONDONTWRITEBYTECODE=1 TMPDIR="$S" XDG_CACHE_HOME="$S" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
"$W/venv/bin/python" -B "$A" --model ndpnet --seed 20261007 --checkpoint "$C" --inputs "$I" --output "$O" --device cuda:0
CUDA_VISIBLE_DEVICES= "$W/venv/bin/python" -B entry/readback_ledger.py --ledger "$O" --index "$I/windows.jsonl" --model ndpnet --seed 20261007 --checkpoint-sha 6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e --adapter-sha c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2 --actions-sha 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
echo NDP07_FORMAL_READBACK_COMPLETE

