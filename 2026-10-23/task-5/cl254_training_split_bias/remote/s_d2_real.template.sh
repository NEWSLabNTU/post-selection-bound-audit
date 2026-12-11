date -Iseconds; hostname; uptime
N=/home/thsxw/cl131/cl254_trainbias; V=$N/v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $N/real && { echo "STOP: $N/real exists"; exit 3; }
cd $V && sha256sum code/cl254_core.py code/cl254_dev.py code/cl240_core.py code/cl243_core.py code/cl244_core.py code/cl244_run.py code/cl247_core.py config_real.json a3_783.csv
mkdir -p $N/real
base64 -d <<'B64EOF' | gunzip > $N/real/TR_TABLES.json
__TRB64__
B64EOF
got=$(sha256sum $N/real/TR_TABLES.json | cut -c1-64); echo "$got  real/TR_TABLES.json"; [ "$got" = "__TRSHA__" ] || { echo "STOP: tables SHA"; exit 4; }
{ declare -p N V PY C2 | sed 's/^declare -[-a-z]* //'; echo 'TRSHA=__TRSHA__'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONPATH=$C2/code
date -Iseconds > $N/real/started
/usr/bin/time -v -o $N/real/run.time nice -n 19 $PY -B cl254_dev.py run --config $V/config_real.json --tables $N/real/TR_TABLES.json --tables-sha256 $TRSHA --out $N/real/out < /dev/null > $N/real/run.stdout 2> $N/real/run.stderr; echo $? > $N/real/run.rc
date -Iseconds > $N/real/done
RUN
} > $N/real/run_real.sh
nohup setsid bash $N/real/run_real.sh > $N/real/run_real.log 2>&1 < /dev/null &
sleep 60; echo launched; cat $N/real/started; echo "rc: $(cat $N/real/run.rc 2>/dev/null)"; tail -n 8 $N/real/run.stderr | cut -c1-700; ls -la $N/real
