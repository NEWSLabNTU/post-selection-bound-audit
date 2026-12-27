nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W
test ! -e run_small_s06_b.sh
cat > run_small_s06_b.sh <<'EOF_R'
W=/home/thsxw/cl829_mtr_scoring/site_20261225
B=$W/r3/bundle_s06/candidate_01
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
export PYTHONPATH=$B:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd $B
date -Is
$PY -B rehearse_mtr.py r3_small $O/gpu1_formal_off_s06/index 8ea7f3785c38b9736e49fb6a49cafe78c9365e323a263df9eadcf8053f1c5925 $O/gpu1_cert_off_s06/index 28b28005320f7c5cd6541552274161653167d63ea88787ada7ba900d208f3a24 d55a6bbe1eee4b14a66c0302e91b625fd3856bd6eebd9fae9c211f20e7c08de3 5efccd961032ccfad8715a530f7b83ab76bf39bfe84bdf84cf9a2ef61e2acad2 small
echo "REHEARSE_RC $?"
date -Is
echo REHEARSAL_END
EOF_R
setsid nohup taskset -c 0-7 nice -n 19 bash run_small_s06_b.sh > small_s06_b.log 2>&1 < /dev/null &
echo "PID $!"
for i in $(seq 1 11); do sleep 5; grep -q REHEARSAL_END small_s06_b.log && break; done
cut -c1-260 small_s06_b.log
