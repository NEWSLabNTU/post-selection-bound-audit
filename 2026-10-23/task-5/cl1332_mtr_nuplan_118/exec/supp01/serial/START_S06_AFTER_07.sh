nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
[ "$(hostname)" = newslab-118-server ]
cd $P/cause_full_s06
echo '2e1ffa835d73a7d213d1a8e3d6d67bef48cfd7b41e27f86fc138581822915da3  run.sh' | sha256sum -c --quiet
test ! -e $P/cause_full_s06/run_r2.sh
cat > $P/cause_full_s06/run_r2.sh <<'EOF_S'
# cause run over the full comparison, one seed on one card: plan (CPU), then the parts one after another (GPU), then merge and judge (CPU)
# A finished part is kept; the same command continues.  A file STOP_AFTER_PART_r2 in this folder ends the run between two parts.
# r2 of run.sh (owner 2026-12-24): started after seed 07 has ended; a part starts only with 80 GiB of host memory available; a killed part (137) is not run again.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
S=s06
CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
PAUSE=60
cd $P/cause_full_$S || exit 2
exec 9> RUN.lock
flock 9                                   # waits for the first run.sh of this folder
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
end() { echo "$(date -Is) CAUSE_END $S $1"; exit "$2"; }
echo "$(date -Is) begin $S"
if [ ! -f PLAN.json ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B plan_cause.py ../full_compare_$S/FULL_formal_vs_certificate_$S.json $L/prod_formal_$S $L/prod_certificate_$S . 5 2127 1500 > PLAN.out 2> PLAN.err < /dev/null
  RC=$?
  echo "$(date -Is) plan exit $RC"
  [ $RC -eq 0 ] || end "STOPPED: plan exit $RC" 1
fi
while read -r NAME SHA LISTED NEAR EST; do
  [ -f DIAG64_$NAME.json ] && continue
  [ -e STOP_AFTER_PART_r2 ] && end "PAUSED before $NAME" 3
  WAITS=0; FAILS=0; HOST=0
  while [ "$(awk '/^MemAvailable:/{print int($2/1048576)}' /proc/meminfo)" -lt 80 ]; do
    [ $HOST -eq 0 ] && echo "$(date -Is) $NAME waits for host memory"
    HOST=$((HOST+1)); [ $HOST -lt 1440 ] || end "STOPPED: $NAME host memory" 1
    sleep $PAUSE
  done
  echo "$(date -Is) $NAME host memory available $(awk '/^MemAvailable:/{print int($2/1048576)}' /proc/meminfo) GiB, waited $HOST"
  while :; do
    N=$(ls $NAME.*.out 2> /dev/null | wc -l)
    [ $WAITS -eq 0 ] && echo "$(date -Is) $NAME try $N listed $LISTED companions $NEAR estimate $EST s"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_full_$S.py $P/jobs/prod_s06_gpu1/prod_formal_s06.json 5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06 $NAME.json $SHA $P/jobs/prod_s06_gpu1/prod_certificate_s06.json 357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed DIAG64_$NAME.json $P/jobs/checks_gpu0/gpu0_formal_off_s06.json e97e71a24837aa6597d56de0d0a8d81598c0ccf25d25256d68d94f062b09d18c > $NAME.$N.out 2> $NAME.$N.err < /dev/null
    RC=$?
    [ $RC -eq 137 ] && end "STOPPED: $NAME killed (137), not run again" 1
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); [ -e STOP_AFTER_PART_r2 ] && end "PAUSED before $NAME" 3; sleep $PAUSE; continue; fi
    if [ $RC -ne 0 ] && [ $RC -ne 4 ] && [ $FAILS -lt 3 ]; then FAILS=$((FAILS+1)); echo "$(date -Is) $NAME exit $RC, once more"; sleep $PAUSE; continue; fi
    break
  done
  echo "$(date -Is) $NAME exit $RC waits $WAITS failures $FAILS"
  [ $RC -eq 0 ] || end "STOPPED: $NAME exit $RC" 1
done < ORDER.txt
[ -f DIAG64_FULL.json ] || env $ENVV CUDA_VISIBLE_DEVICES= $PY -B merge_cause.py . > MERGE.out 2>&1 || end 'STOPPED: merge' 1
env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_FULL.json --selftest > JUDGE_FULL.out 2>&1
RC=$?
end "JUDGE_EXIT $RC" $RC
EOF_S
echo 'c346442a162c0fa1d7b83f736b161b25b12e0c5be8bf4bd1a7338c030fb26ad3  run_r2.sh' | sha256sum -c --quiet
test ! -e $P/cause_full_s06/after07.sh
cat > $P/cause_full_s06/after07.sh <<'EOF_S'
# seed 06 after seed 07 (owner 2026-12-24): waits for the end of the cause run of seed 07, then runs run_r2.sh once
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P/cause_full_s06 || exit 2
exec 8> AFTER07.lock
flock -n 8 || { echo "a waiter is alive"; exit 9; }
echo "$(date -Is) waiting for seed 07"
for I in $(seq 1 2880); do
  grep -q 'CAUSE_END s07 JUDGE_EXIT' $P/cause_full_s07/RUN.log && break
  sleep 60
done
if ! grep -q 'CAUSE_END s07 JUDGE_EXIT 0$' $P/cause_full_s07/RUN.log; then echo "$(date -Is) AFTER07_END seed 07 did not end with five of five, seed 06 not started"; exit 1; fi
echo "$(date -Is) seed 07 ended, start of run_r2.sh"
bash run_r2.sh >> RUN_r2.log 2>&1 < /dev/null
RC=$?
echo "$(date -Is) AFTER07_END run_r2 exit $RC"
exit $RC
EOF_S
echo '00da7ddf227cd1e818085e54cd56576695145ccc109558b307bc9194a41399a3  after07.sh' | sha256sum -c --quiet
echo FILES_OK 2
setsid nohup bash after07.sh > AFTER07.log 2>&1 < /dev/null &
echo "AFTER07_PID $!"
sleep 5
cat AFTER07.log
tail -n 2 RUN.log | cut -c1-160
echo START_DONE
