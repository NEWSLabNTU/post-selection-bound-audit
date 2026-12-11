nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL168: deploy to a new dir, then (CPU only, nice 19) unit tests, then the single real run. No truth, no predictor.
C7=/home/thsxw/cl131/formal_s20261007
S151=/home/thsxw/cl131/cl151_scoring/out
S167=/home/thsxw/cl131/formal_s20261008/cl167/scoring/out
N=/home/thsxw/cl131/cl168_cross_seed
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $N && cd $N && echo '__B64__' | base64 -d > deploy_cl168.tar && tar -xf deploy_cl168.tar < /dev/null
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl168.tar __TARSHA__
chk cl168_cross.py __SCRIPTSHA__
chk tests/test_cl168_cross.py __TESTSHA__
chk cl152_desc.py 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
chk stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
chk inputs/development_v2_full_recordings.csv 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
chk cl100_f3_scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
chk cl100_f3_scorer/reference_predictors.py c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
echo "== inputs (read only)"
chk $S151/actions.csv c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be
chk $S151/windows.csv 01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe
chk $S167/actions.csv 1852e47580318d25d4886879ba3924db2561a88bc8cee4760cde2357ef559884
chk $S167/windows.csv 7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736
T=$(env PYTHONPATH=$C7/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$T"
[ "$T" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
mkdir -p $N/tmp $N/out
cat > $N/run.sh <<RUN
cd $N
export CUDA_VISIBLE_DEVICES= PYTHONPATH=$C7/code TMPDIR=$N/tmp
nice -n 19 env CL168_TOOLS=$C7/code CL168_CL152=$N/cl152_desc.py CL168_SCORER=$N/cl100_f3_scorer CL168_STAT_INFERENCE=$N/stat_inference.py $PY -B -W ignore -m unittest -v tests.test_cl168_cross < /dev/null > $N/tests.log 2>&1
echo "tests_rc=\$?" > $N/stage.rc
grep -q "^tests_rc=0$" $N/stage.rc || exit 0
/usr/bin/time -v -o $N/run.time nice -n 19 $PY -B $N/cl168_cross.py --actions-s $S151/actions.csv --windows-s $S151/windows.csv --actions-t $S167/actions.csv --windows-t $S167/windows.csv --cl152 $N/cl152_desc.py --stat-inference $N/stat_inference.py --city-csv $N/inputs/development_v2_full_recordings.csv --scorer-dir $N/cl100_f3_scorer --out $N/out < /dev/null > $N/run.stdout 2> $N/run.stderr
echo "run_rc=\$?" >> $N/stage.rc
RUN
cat $N/run.sh; sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 5; ps -o pid,lstart,stat,args --ppid $(cat $N/run.pid) | cut -c1-150
date -Iseconds
echo === end
