#!/bin/bash
set -euC
umask 077
D=$PWD
M=/home/thsxw/mtr_formal_241/cl1138_gpu1
G=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581
trap 'rc=$?; echo "CL1237_END $(date -Is) rc $rc" > "$D/EXIT.txt"; cat "$D/EXIT.txt"' EXIT
date -Is
sha256sum -c files.sha256
/usr/bin/python3 -IB deps37.py > inventory.txt
grep '^INVENTORY_OK' inventory.txt
for seed in 08 06; do
    base=$M
    if [ "$seed" = 08 ];then base=$M/s08;fi
    rt="$base/rt$seed"
    for k in 1 2;do
        free=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits)
        echo "$(date -Is) $seed $G $free MiB"
        test "$free" -ge 12288
        if [ "$k" = 1 ];then sleep 5;fi
    done
    cd "$rt"
    env -i PATH="$PATH" HOME="$HOME" USER="$USER" LANG=C.UTF-8 PYTHONPATH="$base/pkg:$rt/shared/code/derived:$rt/shared/repos/MetaDrive:$rt/shared/repos/ScenarioNet:$rt/tools" CURVE_SEED="$seed" CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED="202610$seed" PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_VISIBLE_DEVICES="$G" "$rt/runtime/bin/python" -Bu "$D/mechanism37_v2.py"
    echo "SEED_END $seed rc 0 $(date -Is)"
    cd "$D"
done
