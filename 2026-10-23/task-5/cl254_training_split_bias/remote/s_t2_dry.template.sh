date -Iseconds; hostname; uptime
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
N=/mnt/disk1/thsxw/cl254_trainbias; V=$N/v2
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -d $N || { echo "STOP: $N missing"; exit 3; }
test -e $V && { echo "STOP: $V exists"; exit 3; }
mkdir -p $V/dry && cd $V && base64 -d > deploy.tar <<'B64EOF'
__B64__
B64EOF
tar -xf deploy.tar < /dev/null
got=$(sha256sum deploy.tar | cut -c1-64); echo "$got  deploy.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
sha256sum code/*.py code/tests/*.py cl131/*.py bound_seed2.json config_train.json config_dry.json
{ declare -p N V PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONPATH=$V
date -Iseconds > $V/dry/started
nice -n 19 $PY -B -m unittest -v tests.test_cl254 < /dev/null > $V/dry/tests.log 2>&1; echo $? > $V/dry/tests.rc
[ "$(cat $V/dry/tests.rc)" = 0 ] || exit 0
nice -n 19 $PY -B cl254_train.py synth --out $V/dry/synth_a.h5 --n 600 --seed 1 && nice -n 19 $PY -B cl254_train.py synth --out $V/dry/synth_b.h5 --n 450 --seed 2
nice -n 19 $PY -B cl254_train.py inventory --config $V/config_dry.json --out $V/dry/inventory < /dev/null > $V/dry/inventory.stdout 2> $V/dry/inventory.stderr; echo $? > $V/dry/inventory.rc
[ "$(cat $V/dry/inventory.rc)" = 0 ] || exit 0
nice -n 19 $PY -B cl254_train.py run --config $V/config_dry.json --index $V/dry/inventory --out $V/dry/out < /dev/null > $V/dry/run.stdout 2> $V/dry/run.stderr; echo $? > $V/dry/run.rc
date -Iseconds > $V/dry/done
RUN
} > $V/dry/run_dry.sh
nohup setsid bash $V/dry/run_dry.sh > $V/dry/run_dry.log 2>&1 < /dev/null &
for i in $(seq 1 40); do test -f $V/dry/out/tables.done && break; test -f $V/dry/run.rc && break; test -f $V/dry/tests.rc && [ "$(cat $V/dry/tests.rc)" != 0 ] && break; sleep 3; done
echo "tests.rc $(cat $V/dry/tests.rc 2>/dev/null) inventory.rc $(cat $V/dry/inventory.rc 2>/dev/null) run.rc $(cat $V/dry/run.rc 2>/dev/null)"
tail -n 18 $V/dry/tests.log; cat $V/dry/inventory.stderr | cut -c1-400; tail -n 30 $V/dry/run.stderr | cut -c1-600
ls -la $V/dry $V/dry/out 2>/dev/null
echo "=== TR_TABLES (dry) sha"; sha256sum $V/dry/out/TR_TABLES.json 2>/dev/null
echo "=== B64 TR_TABLES"; test -f $V/dry/out/TR_TABLES.json && gzip -n -c $V/dry/out/TR_TABLES.json | base64 -w0; echo
echo "=== END"
