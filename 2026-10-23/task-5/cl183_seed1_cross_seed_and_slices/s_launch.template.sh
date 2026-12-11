nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
nproc; free -g | head -2; uptime; df -BG /home | tail -1
date -Iseconds
# CL183: deploy to the new dir /home/thsxw/cl131/cl183_seed1 (must not exist); CPU only, nice 19; detached driver.
C7=/home/thsxw/cl131/formal_s20261007; C168=/home/thsxw/cl131/cl168_cross_seed
N=/home/thsxw/cl131/cl183_seed1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $N/src $N/tmp && cd $N && echo '__B64__' | base64 -d > deploy_cl183.tar && (cd src && tar -xf ../deploy_cl183.tar < /dev/null)
got=$(sha256sum deploy_cl183.tar | cut -c1-64); echo "$got  deploy_cl183.tar"; [ "$got" = __TARSHA__ ] || { echo "STOP: tar SHA"; exit 4; }
cat > manifest.sha256 <<'MAN'
__MANIFEST__
MAN
(cd src && sha256sum -c ../manifest.sha256) || { echo "STOP: manifest"; exit 4; }
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $C168/cl152_desc.py 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
chk $C168/stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
chk $C168/inputs/development_v2_full_recordings.csv 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
chk $C168/cl100_f3_scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
chk $C168/cl100_f3_scorer/reference_predictors.py c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
chk /home/thsxw/cl131/cl172_additivity/run/s2_r1/PER_WINDOW_B7_s2.csv $(grep ' cl172_additivity_and_cheap_estimators/results/s2_r1/PER_WINDOW_B7_s2.csv$' src/cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt | cut -c1-64)
chk /home/thsxw/cl131/cl172_additivity/run/s3_r1/PER_WINDOW_B7_s3.csv $(grep ' cl172_additivity_and_cheap_estimators/results/s3_r1/PER_WINDOW_B7_s3.csv$' src/cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt | cut -c1-64)
T=$(env PYTHONPATH=$C7/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$T"
[ "$T" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
$PY -B -c "import numpy, sys; print('numpy', numpy.__version__); print(sys.version)" < /dev/null
: > $N/SHA256SUMS_CL183_STAGE.txt
cat > $N/run.sh <<RUN
cd $N
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONPATH=$C7/code
echo "start=\$(date -Iseconds)" > $N/stage.rc
/usr/bin/time -v -o $N/driver.time nice -n 19 $PY -B $N/src/cl183_seed1_cross_seed_and_slices/cl183_driver.py $N $N/src < /dev/null > $N/driver.stdout 2> $N/driver.stderr
echo "driver_rc=\$?" >> $N/stage.rc
echo "end=\$(date -Iseconds)" >> $N/stage.rc
RUN
cat $N/run.sh; sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 10; ps -o pid,lstart,stat,args --ppid $(cat $N/run.pid) | cut -c1-150; cat $N/stage.rc
date -Iseconds
echo === end
