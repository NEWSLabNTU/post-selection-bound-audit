set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
WF=/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
D=$R/a/checks_r2
export PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$R/cache/mpl" XDG_CACHE_HOME="$R/cache" TMPDIR="$R/tmp"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 16777216
cd "$R/tmp"
LOW="ionice -c2 -n7 nice -n 19"
echo "START p5 $(date -Iseconds)" >> "$D/timeline.txt"
$LOW $PY -u -B "$R/code/p5_count.py" count "$R/code/plan_a.json" 38fbdbe73ed480ad231f6d5219b2c32ce986d3f46c618815690465110614d35c "$R/a/p5" > "$D/p5_stdout.txt" 2> "$D/p5_stderr.txt"
echo $? > "$D/p5_rc.txt"; echo "END p5 $(date -Iseconds) rc $(cat $D/p5_rc.txt)" >> "$D/timeline.txt"
echo "START p1 $(date -Iseconds)" >> "$D/timeline.txt"
$LOW $PY -u -B "$R/code/p1_keys.py" "$R/a/out" "$WF" c19fa662cefd2d767f234c490a85bcac413a222a2cf2f0438816a12a48de6e4c > "$D/p1_stdout.txt" 2> "$D/p1_stderr.txt"
echo $? > "$D/p1_rc.txt"; echo "END p1 $(date -Iseconds) rc $(cat $D/p1_rc.txt)" >> "$D/timeline.txt"
echo "CHAIN_DONE $(date -Iseconds)" >> "$D/timeline.txt"
