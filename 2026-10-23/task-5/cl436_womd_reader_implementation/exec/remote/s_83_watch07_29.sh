nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
R=/home/thsxw/cl436_womd_reader; D=$R/dev_29; P=$R/preaccess07_29; WCH=$R/watch07_29
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
SEAL=/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/SEED_SEAL_20261007.json
test -d $D || { echo "STOP: $D missing"; exit 3; }
for d in $P $WCH; do test -e $d && { echo "STOP: $d exists"; exit 3; }; done
mkdir -p $WCH
# disarm the dev28 watcher: a plain file at its output path makes its run stop at once (os.makedirs)
O28=$R/preaccess07_28; if [ ! -e $O28 ] && [ ! -e $O28.rc ]; then echo "disarmed: superseded by dev29 (supplement 06)" > $O28; echo "dev28 watcher disarmed"; else echo "dev28 output path already present: $(ls -ld $O28 $O28.rc 2>&1 | tr '
' ' ')"; fi
got=$(sha256sum $D/code.tar | cut -c1-64); [ "$got" = "c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc" ] || { echo "STOP: tar"; exit 4; }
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
