date '+%F %T'
O=/home/thsxw/mtr_womd_first_read_3/code; K=/home/thsxw/mtr_womd_label_free_3; H=/home/thsxw/mtr_womd_label_free_4
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
test -e $K/WAIT_CHAIN && test -e $H/WAIT_CHAIN && test ! -e $K/root || exit 3
chmod 700 $O; echo "$(date '+%F %T'): superseded by /home/thsxw/mtr_womd_first_read_4; this file keeps the program here from running" > $O/SUPERSEDED.txt; chmod 400 $O/SUPERSEDED.txt; chmod 500 $O
pin=$(sha256sum < $K/RELEASE.json | cut -c1-64)
for w in check prelabel; do taskset -c 8-23 nice -n 19 $P -B -s $O/parent41.py $K/RELEASE.json $pin $w > $K/by_hand_$w.txt 2>&1; echo "$w rc $?"; tail -n 2 $K/by_hand_$w.txt | cut -c1-300; done
ls $K/root 2>&1 | head -3
mv $K/WAIT_CHAIN $K/WAIT_CHAIN_lifted_3; ls $K
cat $H/chain.txt; cat /mnt/evo/thsxw/cl1341_first_read_b07/probe/console.txt | tail -n 20 | cut -c1-90
