date -Iseconds; hostname; uptime
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
N=/home/thsxw/cl131/cl254_trainbias; V=$N/v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $V/dry $N/tmp $N/pack && cd $V && base64 -d > deploy.tar <<'B64EOF'
__B64__
B64EOF
tar -xf deploy.tar < /dev/null
got=$(sha256sum deploy.tar | cut -c1-64); echo "$got  deploy.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
sha256sum code/*.py code/tests/*.py config_real.json config_dry.json a3_783.csv
base64 -d <<'B64EOF' | gunzip > $V/dry/TR_TABLES.json
__TRB64__
B64EOF
got=$(sha256sum $V/dry/TR_TABLES.json | cut -c1-64); echo "$got  dry/TR_TABLES.json"; [ "$got" = "__TRSHA__" ] || { echo "STOP: dry tables SHA"; exit 4; }
{ declare -p N V PY C2 | sed 's/^declare -[-a-z]* //'; echo 'TRSHA=__TRSHA__'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONPATH=$C2/code
date -Iseconds > $V/dry/started
nice -n 19 $PY -B -m unittest -v tests.test_cl254 < /dev/null > $V/dry/tests.log 2>&1; echo $? > $V/dry/tests.rc
[ "$(cat $V/dry/tests.rc)" = 0 ] || exit 0
nice -n 19 $PY -B cl254_pack.py --config $V/config_real.json --n 200 --out $N/pack/pack200.h5 < /dev/null > $N/pack/pack.stdout 2> $N/pack/pack.stderr; echo $? > $N/pack/pack.rc
/usr/bin/time -v -o $V/dry/dry.time nice -n 19 $PY -B cl254_dev.py run --config $V/config_dry.json --tables $V/dry/TR_TABLES.json --tables-sha256 $TRSHA --out $V/dry/out < /dev/null > $V/dry/dry.stdout 2> $V/dry/dry.stderr; echo $? > $V/dry/dry.rc
date -Iseconds > $V/dry/done
RUN
} > $V/dry/run_dry.sh
nohup setsid bash $V/dry/run_dry.sh > $V/dry/run_dry.log 2>&1 < /dev/null &
sleep 20; echo launched; cat $V/dry/tests.rc; tail -n 6 $V/dry/tests.log; ls -la $V/dry $N/pack
