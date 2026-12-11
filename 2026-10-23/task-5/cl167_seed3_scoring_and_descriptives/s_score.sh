nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL167 step 1: seed-3 dev scoring with cl131.scoring, parameters as CL151, CPU only, nice 19.
C7=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
L=/home/thsxw/cl131/formal_s20261008/ledger; W=/home/thsxw/cl131/formal_s20261008/cl167; N=$W/scoring
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $W || exit 3
grep -q "^test1_compare_rc=0$" $W/stage.rc || { echo "STOP: wrapper tests not finished"; exit 3; }
test -e $N && { echo "STOP: $N exists"; exit 3; }
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $L/HEADER.json 9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42
grep -c 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381 $L/HEADER.json || { echo "STOP: ledger not bound to seed-3 checkpoint"; exit 4; }
chk $C7/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $W/unlock_scoring.json 861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510
chk /home/thsxw/cl131/formal_s20261008/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
chk $W/cl100_f3_scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
chk $W/cl100_f3_scorer/reference_predictors.py c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
T=$(env PYTHONPATH=$C7/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$T"
[ "$T" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
mkdir -p $N
cat > $N/run.sh <<RUN
cd $N
/usr/bin/time -v -o $N/scoring.time nice -n 19 env CUDA_VISIBLE_DEVICES= PYTHONPATH=$C7/code $PY -B -m cl131.scoring --ledger $L --cache $C7/cache_v2 --h5 $D/h5_b1/0.h5 --scorer-dir $W/cl100_f3_scorer --out $N/out --dev-unlock-json $W/unlock_scoring.json < /dev/null > $N/scoring.stdout 2> $N/scoring.stderr
echo "rc=\$?" > $N/scoring.rc
RUN
cat $N/run.sh; sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 5; ps -o pid,lstart,stat,args --ppid $(cat $N/run.pid) | cut -c1-150
date -Iseconds
echo === end
