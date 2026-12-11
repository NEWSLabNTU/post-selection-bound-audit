nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261007; N=/home/thsxw/cl131/policy_features_v0_1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N && { echo "STOP: $N exists"; exit 3; }
df -B1 /home/thsxw/cl131 | tail -1
AVAIL=$(df -B1 --output=avail /home/thsxw/cl131 | tail -1 | tr -d ' ')
EST=3400000000
echo "avail_bytes=$AVAIL estimated_bytes=$EST"
[ $((EST * 2)) -le "$AVAIL" ] || { echo "STOP: estimated output exceeds half of the free space"; exit 6; }
mkdir -p $N/code $N/out $N/tmp && cd $N/code && echo '__B64__' | base64 -d > deploy_cl156.tar && tar -xf deploy_cl156.tar < /dev/null && sha256sum deploy_cl156.tar policy_features.py tests/test_policy_features.py inputs/*
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $C/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $N/code/inputs/development_v2_full_recordings.csv 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
$PY -B -c "import numpy, sys; print('numpy', numpy.__version__); print(sys.version)" < /dev/null
cat > $N/run.sh <<RUN
cd $N/code
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp
nice -n 19 $PY -B -W ignore -m unittest -v tests.test_policy_features < /dev/null > $N/tests.log 2>&1
echo "tests_rc=\$?" > $N/stage.rc
grep -q "^tests_rc=0$" $N/stage.rc || exit 0
/usr/bin/time -v -o $N/run.time nice -n 19 $PY -B $N/code/policy_features.py --cache $C/cache_v2 --cache-header-sha256 b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002 --split-csv $N/code/inputs/development_v2_full_recordings.csv --split-sha256 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df --out $N/out < /dev/null > $N/run.stdout 2> $N/run.stderr
echo "run_rc=\$?" >> $N/stage.rc
RUN
cat $N/run.sh; sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 10; ps -o pid,lstart,stat,args --ppid $(cat $N/run.pid) | cut -c1-150; cat $N/stage.rc 2>/dev/null
date -Iseconds
echo === end
