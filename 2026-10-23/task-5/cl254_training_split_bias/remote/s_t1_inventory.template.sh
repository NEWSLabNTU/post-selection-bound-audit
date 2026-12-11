date -Iseconds; hostname; uptime
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
N=/mnt/disk1/thsxw/cl254_trainbias; V=$N/v1
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $V $N/tmp && cd $V && base64 -d > deploy.tar <<'B64EOF'
__B64__
B64EOF
tar -xf deploy.tar < /dev/null
got=$(sha256sum deploy.tar | cut -c1-64); echo "$got  deploy.tar"; [ "$got" = "__TARSHA__" ] || { echo "STOP: tar SHA"; exit 4; }
sha256sum code/*.py cl131/*.py bound_seed2.json config_train.json
{ declare -p N V PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONPATH=$V
date -Iseconds > $N/inventory.started
/usr/bin/time -v -o $N/inventory.time nice -n 19 ionice -c2 -n7 $PY -B cl254_train.py inventory --config $V/config_train.json --out $N/inventory < /dev/null > $N/inventory.stdout 2> $N/inventory.stderr; echo $? > $N/inventory.rc
date -Iseconds > $N/inventory.done
RUN
} > $N/run_inventory.sh
nohup setsid bash $N/run_inventory.sh > $N/run_inventory.log 2>&1 < /dev/null &
sleep 5; echo launched; ls -la $N; cat $N/inventory.stderr
