# CL286 R investigation runner (detached on 241).  Waits for rv_rc, then for the GPU rule (GPU 1 free >= 8 GiB, or this
# task's own stage B GPU processes have exited after pos_done), then runs the read-only investigation as one process.
P=/home/thsxw/cl131; F7=$P/formal_s20261007; W=$P/cl286_noise_controls_execution; G=$W/stageB/gates
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
RC=$W/stageB/rinv/rinv.rc; LG=$W/stageB/logs
cd $W
echo "start=$(date -Ins) pid=$$" > $RC
while :; do grep -qE 'rv_rc|stopped' $G/stage.rc && break; sleep 20; done
grep -q '^rv_rc=0' $G/stage.rc || { echo "not_run=rv_not_ok $(date -Ins)" >> $RC; exit 0; }
echo "rv_seen=$(date -Ins)" >> $RC
while :; do
  FREE=$(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
  if [ "$FREE" -ge 8192 ] 2>/dev/null; then echo "gpu_gate=free_${FREE}MiB $(date -Ins)" >> $RC; break; fi
  if grep -qE 'pos_done|stopped' $G/stage.rc && ! pgrep -u thsxw -f 'code_b/cl286_gpu.py' > /dev/null; then
    echo "gpu_gate=own_exited free_${FREE}MiB $(date -Ins)" >> $RC; break; fi
  sleep 60
done
{ nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
  nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader; } > $LG/rinv_gpu_at_start.txt
test -e $G/R_INVESTIGATION.json && { echo "stopped=record_exists $(date -Ins)" >> $RC; exit 3; }
export PYTHONPATH=$F7/code:$W/code_b CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_VISIBLE_DEVICES=1 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
/usr/bin/time -v -o $LG/rinv.time nice -n 10 $PY -B stageB/rinv/cl286_rinv.py --gates $G --out $G/R_INVESTIGATION.json < /dev/null > $LG/rinv.log 2>&1
echo "rinv_rc=$? $(date -Ins)" >> $RC
