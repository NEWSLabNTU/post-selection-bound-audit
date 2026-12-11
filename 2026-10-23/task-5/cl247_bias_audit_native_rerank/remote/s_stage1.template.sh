date -Iseconds; uptime; nproc
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
N=/home/thsxw/cl131/cl247_bias; V=$N/__VER__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
test -e $V && { echo "STOP: $V exists"; exit 3; }
mkdir -p $V $N/tmp && cd $V && echo '__B64__' | base64 -d > deploy.tar && tar -xf deploy.tar < /dev/null
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy.tar __TARSHA__
sha256sum *.py config_*.json tests/test_cl247.py
{ declare -p N V PY C2 V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
date -Iseconds > stage1.started
nice -n 19 env PYTHONPATH=$V12 $PY -B -m unittest -v tests.test_cl247 < /dev/null > tests.log 2>&1; echo $? > tests.rc
[ "$(cat tests.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o replay.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl247_run.py replay --config config_real.json --out $V/replay_out < /dev/null > replay.stdout 2> replay.stderr; echo $? > replay.rc
[ "$(cat replay.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o dry.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl247_run.py run --config config_dry.json --out $V/dry_out < /dev/null > dry.stdout 2> dry.stderr; echo $? > dry.rc
date -Iseconds > stage1.done
RUN
} > $V/run1.sh
nohup setsid bash $V/run1.sh > $V/run1.log 2>&1 < /dev/null &
sleep 2; echo launched; ls $V
