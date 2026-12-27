nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
date -Is
df -h --output=avail /home/thsxw | tail -1
W=/home/thsxw/cl829_mtr_scoring
B=$W/bundle_s06_r1/candidate_01
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
test ! -e $W/run_rehearsal_s06_r1.sh
cat > $W/run_rehearsal_s06_r1.sh <<'RUN'
set -eu
W=/home/thsxw/cl829_mtr_scoring
B=$W/bundle_s06_r1/candidate_01
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
CACHE=/home/thsxw/cl788/full01_20261130_s05/full/cache
CSHA=7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d
F=d55a6bbe1eee4b14a66c0302e91b625fd3856bd6eebd9fae9c211f20e7c08de3
C=5efccd961032ccfad8715a530f7b83ab76bf39bfe84bdf84cf9a2ef61e2acad2
export PYTHONPATH=$B:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd $B
date -Is
FI=$($PY -B index_mtr_ledger.py $O/gpu1_formal_off_s06 $F formal $CACHE $CSHA); echo "$FI"
CI=$($PY -B index_mtr_ledger.py $O/gpu1_cert_off_s06 $C certificate $CACHE $CSHA); echo "$CI"
set +e
echo '{"split":"dev","destination":"'$W'/r17.primary","backup":"'$W'/r17.backup","formal":{"path":"'$O'/gpu1_formal_off_s06/index","sha256":"'$(echo "$FI" | awk '{print $2}')'"}}' > $W/r17.request.json
$PY -B scoring_entries.py score $W/r17.request.json $(sha256sum $W/r17.request.json | cut -d' ' -f1) 2> $W/r17.err
echo "R17 rc $? $(tail -n 1 $W/r17.err) outputs $(ls -d $W/r17.primary $W/r17.backup 2>/dev/null | wc -l)"
$PY -B rehearse_mtr.py r1 $O/gpu1_formal_off_s06/index $(echo "$FI" | awk '{print $2}') $O/gpu1_cert_off_s06/index $(echo "$CI" | awk '{print $2}') $F $C
echo "REHEARSE_RC $?"
date -Is
echo REHEARSAL_END
RUN
setsid nohup nice -n 19 bash $W/run_rehearsal_s06_r1.sh > $W/rehearsal_s06_r1.log 2>&1 < /dev/null &
echo "REHEARSAL_PID $!"
sleep 45
tail -c 3000 $W/rehearsal_s06_r1.log
echo START_DONE
