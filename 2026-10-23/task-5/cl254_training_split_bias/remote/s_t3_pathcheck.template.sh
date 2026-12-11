date -Iseconds; hostname; uptime
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
N=/mnt/disk1/thsxw/cl254_trainbias; V=$N/v2
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -d $V || { echo "STOP: $V missing"; exit 3; }
test -e $N/pack && { echo "STOP: $N/pack exists"; exit 3; }
mkdir -p $N/pack && $PY -c 'import sys, binascii; open(sys.argv[1], "wb").write(binascii.unhexlify(sys.stdin.read().replace("\n", "")))' $N/pack/pack200.h5 <<'HEXEOF'
__PACKHEX__
HEXEOF
got=$(sha256sum $N/pack/pack200.h5 | cut -c1-64); echo "$got  pack200.h5"; [ "$got" = "__PACKSHA__" ] || { echo "STOP: pack SHA"; exit 4; }
{ declare -p N V PY | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V/code
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONPATH=$V
ok=0
for i in $(seq 1 37); do
  free=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
  echo "$(date -Iseconds) check $i free_MiB $free" >> $N/pack/gpu_wait.log
  nvidia-smi --query-compute-apps=pid,used_memory,process_name --format=csv,noheader >> $N/pack/gpu_wait.log
  [ "$free" -ge 8192 ] && { ok=1; break; }
  [ $i -lt 37 ] && sleep 600
done
[ $ok = 1 ] || { echo gpu_wait_timeout > $N/pack/pathcheck.rc; exit 0; }
date -Iseconds > $N/pack/pathcheck.started
/usr/bin/time -v -o $N/pack/pathcheck.time nice -n 19 $PY -B cl254_train.py pathcheck --config $V/config_train.json --pack $N/pack/pack200.h5 --out $N/pack/out < /dev/null > $N/pack/pathcheck.stdout 2> $N/pack/pathcheck.stderr; echo $? > $N/pack/pathcheck.rc
nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader > $N/pack/gpu_after.txt
date -Iseconds > $N/pack/pathcheck.done
RUN
} > $N/pack/run_pathcheck.sh
nohup setsid bash $N/pack/run_pathcheck.sh > $N/pack/run_pathcheck.log 2>&1 < /dev/null &
sleep 45; echo launched; cat $N/pack/gpu_wait.log; echo "rc: $(cat $N/pack/pathcheck.rc 2>/dev/null)"; tail -n 20 $N/pack/pathcheck.stderr 2>/dev/null | cut -c1-600; ls -la $N/pack
echo "--- inventory"; tail -n 4 $N/inventory.stderr | cut -c1-300
