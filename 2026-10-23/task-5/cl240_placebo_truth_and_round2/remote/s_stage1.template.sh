date -Iseconds; uptime
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
N=/home/thsxw/cl131/cl240_placebo
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007; S151=/home/thsxw/cl131/cl151_scoring; S152=/home/thsxw/cl131/cl152_desc
CODE=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code; F=/home/thsxw/cl131/policy_pipeline_v1_0/features
T=/home/thsxw/cl131/cl183_seed1/table_real; U=/home/thsxw/cl131/policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json
R=/home/thsxw/cl131/policy_real_cl231/runs/own
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $N/v1 $N/tmp && cd $N/v1 && echo '__B64__' | base64 -d > deploy_cl240_v1.tar && tar -xf deploy_cl240_v1.tar < /dev/null
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl240_v1.tar __TARSHA__
sha256sum cl240_core.py cl240_run.py cl240_ac.py config_real.json config_dry.json ac_expect.json tests/*.py
chk $S151/cl100_f3_scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
chk $S152/stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
TS=$(env PYTHONPATH=$C2/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$TS"
[ "$TS" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
{ declare -p N PY C2 S151 S152 CODE F T U R | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $N/v1
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
date -Iseconds > stage1.started
env CL240_SCORER=$S151/cl100_f3_scorer CL240_STAT_INFERENCE=$S152/stat_inference.py nice -n 19 $PY -B -m unittest -v tests.test_cl240 tests.test_driver < /dev/null > tests.log 2>&1; echo $? > tests.rc
[ "$(cat tests.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o ac.time nice -n 19 $PY -B cl240_ac.py --code $CODE --features $F --table $T --unlock $U --runs $R --out $N/v1/ac_out --expect ac_expect.json < /dev/null > ac.stdout 2> ac.stderr; echo $? > ac.rc
[ "$(cat ac.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o dry.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl240_run.py run --config config_dry.json --out $N/v1/dry_out < /dev/null > dry.stdout 2> dry.stderr; echo $? > dry.rc
date -Iseconds > stage1.done
RUN
} > $N/v1/run1.sh
cat $N/v1/run1.sh
nohup setsid bash $N/v1/run1.sh > $N/v1/run1.log 2>&1 < /dev/null &
sleep 2; echo launched; ls $N/v1
