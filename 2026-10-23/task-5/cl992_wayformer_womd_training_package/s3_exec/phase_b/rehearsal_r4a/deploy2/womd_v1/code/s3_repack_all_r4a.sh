nvidia-smi -L
# CL992-S3 phase B step 8 (142): lzf lossless repack of the 100 raw roots, one root at a time, in shard-list order.
# Per root: CL465 repack_h5.py (cea427f3..., unchanged) raw 0.h5 -> lzf 0.h5; s3_relist.py; s3checks_r2.py p9 (P9);
# CL465 verify_repack.py (e091cd6c..., unchanged) as a second byte-wise check; DONE_LZF.json with the two digests.
# Resumes after a drop: roots with DONE_LZF.json are skipped; a root directory without it stops the run (X3).
# Before each root: /tmp3 avail minus the raw 0.h5 size above the accepted line; every 1800 s one throttle reading
# (s3_controller_wf.py --gate-once, the step-6 rules with one process): anything but CONTINUE stops before the next root.
# r3 (copy of s3_repack_all.sh 3b76aa85...; supplement 02 3b9f17f6 section 1): before each root the CL807 gate scan
# (s3_controller_wf_r3.py --gate-shards-once); while a CL807 CPU-gate shard runs, no root starts: the loop waits 600 s
# and scans again.  The 1800 s reading uses s3_controller_wf_r3.py --gate-once: exit 8 (a hold) waits 1800 s and reads
# again; exit 7 stops before the next root, as before.
# r4 (copy of s3_repack_all_r3.sh 24555890...; review 854bb367 section 5): calls s3_controller_wf_r4.py, whose gate scans go
# to the shared gate_scans_log and whose 1800 s reading applies the 4.2 exemption (decide_r4); nothing else changes.
# r4a (copy of s3_repack_all_r4.sh 22819ac3...; review 033e4d7f): calls s3_controller_wf_r4a.py, whose 1800 s reading
# records the CL807 commit rate without acting on it (decide_r4a), so its exit 8 comes from a gate shard alone.
set -u
W=/tmp3/thsxw_wf/womd_v1; C=$W/code; PY=/home/thsxw/cl464/venv310/bin/python
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export TMPDIR=$W/logs/lzf/runtime/tmp MPLCONFIGDIR=$W/logs/lzf/runtime/mpl XDG_CACHE_HOME=$W/logs/lzf/runtime/cache TORCH_HOME=$W/logs/lzf/runtime/torch
L=$W/logs/lzf; mkdir -p $L $TMPDIR $MPLCONFIGDIR $XDG_CACHE_HOME $TORCH_HOME
NI="nice -n 19 ionice -c2 -n7"
LAST=0
cd $C
for s in $(grep -v '^#' $C/TRAIN_SHARDS_v1.txt | tr -d '\r'); do
  R=$W/cache_raw/training-$s; Z=$W/cache_lzf/training-$s
  test -f $Z/DONE_LZF.json && continue
  test -f $R/DONE.json || { echo "STOP: raw root $s has no DONE.json"; exit 5; }
  test ! -e $Z || { echo "STOP: lzf root $s exists without DONE_LZF.json"; exit 6; }
  while :; do
    $PY -B $C/s3_controller_wf_r4a.py $C/controller_142.json --gate-shards-once; G=$?
    [ $G -eq 0 ] && break
    [ $G -eq 8 ] || { echo "STOP: CL807 gate scan before $s exited $G"; exit 7; }
    echo "HOLD: CL807 CPU-gate shard running before $s $(date -Iseconds)"; sleep 600
  done
  NOW=$(date +%s)
  if [ $((NOW - LAST)) -ge 1800 ]; then
    while :; do
      $PY -B $C/s3_controller_wf_r4a.py $C/controller_142.json --gate-once; G=$?
      [ $G -eq 0 ] && break
      [ $G -eq 8 ] || { echo "STOP: throttle reading before $s is not CONTINUE (exit $G)"; exit 7; }
      echo "HOLD: throttle reading before $s is a hold $(date -Iseconds)"; sleep 1800
    done
    LAST=$(date +%s)
  fi
  AVAIL=$(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' '); RAWB=$(stat -c %s $R/0.h5)
  [ $((AVAIL - RAWB)) -gt 510000000000 ] || { echo "PAUSE: /tmp3 avail $AVAIL minus $RAWB is not above the line"; exit 7; }
  mkdir -p $Z
  $NI $PY -B s3_run_child.py $L/$s.repack.json -- $PY -B repack_h5.py $R/0.h5 $Z/0.h5 lzf > $L/$s.repack.log 2>&1 || { echo "STOP: repack $s"; exit 8; }
  $NI $PY -B s3_relist.py $R $Z > $L/$s.relist.log 2>&1 || { echo "STOP: relist $s"; exit 8; }
  $NI $PY -B s3_run_child.py $L/$s.p9.json -- $PY -B s3checks_r2.py p9 --raw-root $R --lzf-root $Z --format h5 > $L/$s.p9.txt 2>&1 || { echo "STOP: P9 $s"; exit 9; }
  $NI $PY -B verify_repack.py $R/0.h5 $Z/0.h5 > $L/$s.verify.txt 2>&1 || { echo "STOP: verify_repack $s"; exit 9; }
  printf '{"shard":"%s","h5_sha256":"%s","file_list_sha256":"%s","ended":"%s"}\n' "$s" "$(sha256sum $Z/0.h5 | cut -c1-64)" "$(sha256sum $Z/file_list.pkl | cut -c1-64)" "$(date -Iseconds)" > $Z/DONE_LZF.json
  echo "lzf $s done $(date -Iseconds)"
done
df -B1 /tmp3
echo LZF_ALL_DONE
