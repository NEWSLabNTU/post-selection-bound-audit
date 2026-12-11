nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
R=/home/thsxw/cl436_womd_reader; D=$R/dev_28; P=$R/preaccess07_28; WCH=$R/watch07_28
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
SEAL=/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/SEED_SEAL_20261007.json
test -d $D || { echo "STOP: $D missing"; exit 3; }
for d in $P $WCH; do test -e $d && { echo "STOP: $d exists"; exit 3; }; done
mkdir -p $WCH
got=$(sha256sum $D/code.tar | cut -c1-64); [ "$got" = "5249ea0ec971a80ff0963c1bcfeb7bb2c32cc0f023cbc7d44cf4c0f88b8bde38" ] || { echo "STOP: tar"; exit 4; }
{ declare -p R D P WCH PY V12 SEAL | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
# wait (up to 40 h) for the 20261007 seal; launch only once it has been unchanged for 15 minutes
date -Ins > $WCH/started
last=""; stable=0
for i in $(seq 1 480); do
  if [ -f "$SEAL" ]; then
    cur="$(stat -c '%s %Y' "$SEAL")"
    if [ "$cur" = "$last" ]; then stable=$((stable+1)); else stable=0; last="$cur"; fi
    [ $stable -ge 3 ] && break
  fi
  date -Ins > $WCH/heartbeat
  sleep 300
done
[ $stable -ge 3 ] || { echo "seal not stable within the window" > $WCH/gave_up; exit 0; }
date -Ins > $WCH/seal_seen; sha256sum "$SEAL" > $WCH/seal_sha256
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D
date -Ins > $P.started
/usr/bin/time -v -o $P.time nice -n 19 ionice -c2 -n7 $PY -B -m standin.real_preaccess $P 20261007 < /dev/null > $P.out 2> $P.err; echo $? > $P.rc
date -Ins > $P.done
RUN
} > $WCH/watch.sh
nohup setsid bash $WCH/watch.sh > $WCH/watch.log 2>&1 < /dev/null &
sleep 2; echo "watcher launched"; ls $WCH
