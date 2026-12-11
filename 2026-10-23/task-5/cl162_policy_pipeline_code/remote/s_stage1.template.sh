nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Iseconds
N=/home/thsxw/cl131/policy_pipeline_v1_0
C=/home/thsxw/cl131/formal_s20261007/cache_v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N && { echo "STOP: $N exists"; exit 3; }
AVAIL=$(df -B1 --output=avail /home/thsxw/cl131 | tail -1 | tr -d ' ')
EST=20000000000
echo "avail_bytes=$AVAIL estimated_bytes=$EST"
[ $((EST * 2)) -le "$AVAIL" ] || { echo "STOP: estimate exceeds half of free space"; exit 6; }
mkdir -p $N/code $N/logs $N/tmp $N/labels $N/runs && cd $N/code && echo '__B64__' | base64 -d > deploy_cl162.tar && tar -xf deploy_cl162.tar < /dev/null && sha256sum deploy_cl162.tar
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $C/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $N/code/inputs/folds.csv 7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf
chk $N/code/inputs/stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
chk $N/code/inputs/development_v2_matched_recordings.csv fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d
chk $N/code/inputs/scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
sha256sum $N/code/cl162/*.py $N/code/tests/*.py
cat > $N/stage1.sh <<RUN
cd $N/code
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp CL162_INPUTS=$N/code/inputs OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8
nice -n 19 $PY -B -W ignore -m unittest -v tests.test_cl162 < /dev/null > $N/logs/tests.log 2>&1
echo "tests_rc=\$?" > $N/stage1.rc
grep -q "^tests_rc=0$" $N/stage1.rc || exit 0
/usr/bin/time -v -o $N/logs/features.time nice -n 19 $PY -B -m cl162.features_v1 --cache $C --cache-header-sha256 b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002 --folds-csv $N/code/inputs/folds.csv --folds-sha256 7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf --out $N/features < /dev/null > $N/logs/features.stdout 2> $N/logs/features.stderr
echo "features_rc=\$?" >> $N/stage1.rc
grep -q "^features_rc=0$" $N/stage1.rc || exit 0
for k in noise planted heavy; do
  nice -n 19 $PY -B -m cl162.labels --features $N/features --out $N/labels/\$k --kind \$k --seed 162000 < /dev/null > $N/logs/labels_\$k.log 2>&1
  echo "labels_\${k}_rc=\$?" >> $N/stage1.rc
done
/usr/bin/time -v -o $N/logs/probe.time nice -n 19 $PY -B -m cl162.probe $N/features $N/labels/planted $N/logs/probe.json cpu 8 200 < /dev/null > $N/logs/probe.log 2>&1
echo "probe_rc=\$?" >> $N/stage1.rc
RUN
sha256sum $N/stage1.sh
nohup setsid sh $N/stage1.sh < /dev/null > $N/logs/stage1_wrapper.log 2>&1 &
echo $! > $N/stage1.pid
sleep 5; cat $N/stage1.rc 2>/dev/null; ps -o pid,stat,args --ppid $(cat $N/stage1.pid) | cut -c1-150
date -Iseconds
echo === end
