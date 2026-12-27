nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
O=/home/thsxw/mtr_womd_first_read_2/code; K=/home/thsxw/mtr_womd_label_free_2; H=/home/thsxw/mtr_womd_label_free_3
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
test -e $K/WAIT_CHAIN && test -e $H/WAIT_CHAIN || exit 3
chmod 700 $O; echo "2026-12-24 01:30: superseded by /home/thsxw/mtr_womd_first_read_3; this file keeps the program here from running" > $O/SUPERSEDED.txt; chmod 400 $O/SUPERSEDED.txt; chmod 500 $O
pin=$(sha256sum < $K/RELEASE.json | cut -c1-64)
for w in check prelabel; do taskset -c 8-23 nice -n 19 $P -B -s $O/parent41.py $K/RELEASE.json $pin $w > $K/by_hand_$w.txt 2>&1; echo "$w rc $?"; tail -n 2 $K/by_hand_$w.txt | cut -c1-300; done
ls -la $K | cut -c30-110; ls $K/root 2>&1 | head
echo; tail -n 15 /mnt/evo/thsxw/cl1341_first_read_b06/probe/console.txt | cut -c1-100; echo; tail -n +23 /home/thsxw/cl1341_first_read_b05/probe/console.txt | cut -c1-100; cat $H/chain.txt
