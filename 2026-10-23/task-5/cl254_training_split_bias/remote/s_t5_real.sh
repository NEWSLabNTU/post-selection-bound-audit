date -Iseconds; hostname; uptime
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
N=/mnt/disk1/thsxw/cl254_trainbias; V=$N/v2
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $N/real && { echo "STOP: $N/real exists"; exit 3; }
[ "$(cat $N/inventory.rc)" = 0 ] || { echo "STOP: inventory rc"; exit 3; }
cd $V && sha256sum code/cl254_core.py code/cl254_train.py code/cl240_core.py code/cl243_core.py code/cl244_core.py code/cl247_core.py config_train.json bound_seed2.json
sha256sum $N/inventory/INVENTORY.json
mkdir -p $N/real
{ declare -p N V PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONPATH=$V
ok=0
for i in $(seq 1 37); do
  free=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
  echo "$(date -Iseconds) check $i free_MiB $free" >> $N/real/gpu_wait.log
  nvidia-smi --query-compute-apps=pid,used_memory,process_name --format=csv,noheader >> $N/real/gpu_wait.log
  [ "$free" -ge 8192 ] && { ok=1; break; }
  [ $i -lt 37 ] && sleep 600
done
[ $ok = 1 ] || { echo gpu_wait_timeout > $N/real/run.rc; exit 0; }
date -Iseconds > $N/real/started
( while [ ! -f $N/real/run.rc ]; do echo "$(date -Iseconds) $(nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv,noheader -i 0) | $(nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | tr '\n' ';')" >> $N/real/gpu_during.log; sleep 300; done ) &
/usr/bin/time -v -o $N/real/run.time nice -n 19 ionice -c2 -n7 $PY -B cl254_train.py run --config $V/config_train.json --index $N/inventory --out $N/real/out < /dev/null > $N/real/run.stdout 2> $N/real/run.stderr; echo $? > $N/real/run.rc
date -Iseconds > $N/real/done
RUN
} > $N/real/run_real.sh
nohup setsid bash $N/real/run_real.sh > $N/real/run_real.log 2>&1 < /dev/null &
sleep 90; echo launched; cat $N/real/gpu_wait.log; echo "rc: $(cat $N/real/run.rc 2>/dev/null)"; tail -n 20 $N/real/run.stderr 2>/dev/null | cut -c1-600; ls -la $N/real
nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader
