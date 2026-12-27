nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
date -Is
df -h --output=avail /home/thsxw | tail -1
W=/home/thsxw/cl829_mtr_scoring
test ! -e $W/run_rehearsal_s06_r2.sh
cat > $W/run_rehearsal_s06_r2.sh <<'RUN'
W=/home/thsxw/cl829_mtr_scoring
B=$W/bundle_s06_r2/candidate_01
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
F=d55a6bbe1eee4b14a66c0302e91b625fd3856bd6eebd9fae9c211f20e7c08de3
C=5efccd961032ccfad8715a530f7b83ab76bf39bfe84bdf84cf9a2ef61e2acad2
FI=8ea7f3785c38b9736e49fb6a49cafe78c9365e323a263df9eadcf8053f1c5925
CI=28b28005320f7c5cd6541552274161653167d63ea88787ada7ba900d208f3a24
export PYTHONPATH=$B:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd $B
date -Is
$PY -B scoring_entries.py score $W/r17.request.json $(sha256sum $W/r17.request.json | cut -d' ' -f1) 2> $W/r17_r2.err
echo "R17 rc $? $(tail -n 1 $W/r17_r2.err) outputs $(ls -d $W/r17.primary $W/r17.backup 2>/dev/null | wc -l)"
$PY -B rehearse_mtr.py r2 $O/gpu1_formal_off_s06/index $FI $O/gpu1_cert_off_s06/index $CI $F $C
echo "REHEARSE_RC $?"
date -Is
echo REHEARSAL_END
RUN
setsid nohup nice -n 19 bash $W/run_rehearsal_s06_r2.sh > $W/rehearsal_s06_r2.log 2>&1 < /dev/null &
echo "REHEARSAL_PID $!"
sleep 20
tail -c 2000 $W/rehearsal_s06_r2.log
echo START_DONE
