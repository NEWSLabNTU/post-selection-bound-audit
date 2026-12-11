date -Iseconds; hostname
N=/mnt/disk1/thsxw/cl254_trainbias; V=$N/v2
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "old dry: run.rc $(cat $V/dry/run.rc 2>/dev/null)"; cat $V/dry/out/REVERSE.json 2>/dev/null; echo
test -e $V/dry2 && { echo "STOP: $V/dry2 exists"; exit 3; }
mkdir -p $V/dry2
{ declare -p N V PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONPATH=$V
nice -n 19 $PY -B cl254_train.py run --config $V/config_dry.json --index $V/dry/inventory --out $V/dry2/out < /dev/null > $V/dry2/run.stdout 2> $V/dry2/run.stderr; echo $? > $V/dry2/run.rc
RUN
} > $V/dry2/run_dry2.sh
nohup setsid bash $V/dry2/run_dry2.sh > $V/dry2/run_dry2.log 2>&1 < /dev/null &
for i in $(seq 1 60); do test -f $V/dry2/out/tables.done && break; test -f $V/dry2/run.rc && break; sleep 3; done
test -f $V/dry2/out/tables.done || { echo "STOP: no tables"; tail -n 20 $V/dry2/run.stderr; exit 5; }
sha256sum $V/dry2/out/TR_TABLES.json $V/dry/out/TR_TABLES.json
base64 -d <<'B64EOF' | gunzip > $V/dry2/out/DEV_TABLE_IN.json
__DVB64__
B64EOF
got=$(sha256sum $V/dry2/out/DEV_TABLE_IN.json | cut -c1-64); [ "$got" = "__DVSHA__" ] || { echo "STOP: dev table SHA"; exit 4; }
echo "$got" > $V/dry2/out/DEV_TABLE_IN.ready
for i in $(seq 1 30); do test -f $V/dry2/run.rc && break; sleep 3; done
echo "run.rc $(cat $V/dry2/run.rc 2>/dev/null)"; tail -n 6 $V/dry2/run.stderr | cut -c1-400
ls -la $V/dry2/out; cat $V/dry2/out/REVERSE.json
echo "=== END"
