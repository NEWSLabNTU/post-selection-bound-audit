nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261007; N=/home/thsxw/cl131/cl160_uncertainty
S151=/home/thsxw/cl131/cl151_scoring; S152=/home/thsxw/cl131/cl152_desc
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $N && cd $N && echo '__B64__' | base64 -d > deploy_cl160.tar && tar -xf deploy_cl160.tar < /dev/null && sha256sum deploy_cl160.tar cl160_uncert.py tests/test_cl160_uncert.py
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $C/ledger/HEADER.json 26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e
chk $C/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $S152/out/window_quantities.csv bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767
chk $S151/cl100_f3_scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
chk $S151/cl100_f3_scorer/reference_predictors.py c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
T=$(env PYTHONPATH=$C/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$T"
[ "$T" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
$PY -B -c "import numpy, sys; print('numpy', numpy.__version__); print(sys.version)" < /dev/null
mkdir -p $N/tmp $N/out
cat > $N/run.sh <<RUN
cd $N
export CUDA_VISIBLE_DEVICES= PYTHONPATH=$C/code TMPDIR=$N/tmp
nice -n 19 env CL160_TOOLS=$C/code CL160_SCORER=$S151/cl100_f3_scorer $PY -B -W ignore -m unittest -v tests.test_cl160_uncert < /dev/null > $N/tests.log 2>&1
echo "tests_rc=\$?" > $N/stage.rc
grep -q "^tests_rc=0$" $N/stage.rc || exit 0
/usr/bin/time -v -o $N/run.time nice -n 19 $PY -B $N/cl160_uncert.py --ledger $C/ledger --cache $C/cache_v2 --actions $S151/out/actions.csv --cl152-windows $S152/out/window_quantities.csv --scorer-dir $S151/cl100_f3_scorer --out $N/out < /dev/null > $N/run.stdout 2> $N/run.stderr
echo "run_rc=\$?" >> $N/stage.rc
RUN
cat $N/run.sh; sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 10; ps -o pid,lstart,stat,args --ppid $(cat $N/run.pid) | cut -c1-150
date -Iseconds
echo === end
