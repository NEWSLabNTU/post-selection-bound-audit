nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W/disp
test ! -e run.sh
cat > run.sh <<'EOF_R'
W0=/home/thsxw/cl829_mtr_scoring
W=$W0/site_20261225
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
one() {
  S=$1; O=$2
  for i in $(seq 1 1440); do [ -e $W0/rehearsal_s$S/r3_full/packing/RECEIPT.json ] && break; sleep 15; done
  sha256sum $W0/rehearsal_s$S/r3_full/packing/RECEIPT.json
  $PY -B dispositions_r2.py 202610$S $W/r3/bundle_s$S/candidate_01 $W0/ledgers_20261225/prod_formal_s$S/index real/s$S real/s$S/J2_s$S.json real/s$S/SUMMARY.json $W0/rehearsal_s$S/r3_full/packing real/s$S/JUDGE_FULL.out real/s$O $W/disp/out_s$S entry
}
one 06 07 > disp_s06.log 2>&1 &
one 07 06 > disp_s07.log 2>&1 &
wait
echo DISP_END > END
EOF_R
setsid nohup taskset -c 0-7 nice -n 19 bash run.sh > run.log 2>&1 < /dev/null &
echo "PID $!"
echo R05_END
