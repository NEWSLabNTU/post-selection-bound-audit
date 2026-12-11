#!/bin/bash
# CL992-S3 phase B step 2 on 241 (plan r2 section 4 item 3, kept by plan r3 section 4 item 3):
#   P11 metadata lists before (converted_v2, cache_v2, cl211_logs, raw/training; s3_meta_241.py, name rule applied),
#   P1, P1_RESULT.json, P2agg, P2m (top-level names of converted_v2 == shard list, then mkmanifest of converted_v2),
#   the 00008 reconversion (s3_reconvert_00008.sh, phase A, unchanged), P3, the reconversion's guard events,
#   P11 metadata lists after and metadiff.
# Started detached (nohup setsid) by the launch script; every write under $S3.  One receipt per step in $S3/receipts,
# a line per step start/end in $S3/logs/runner.log, $S3/STEP2_DONE.json at the end, also after a stop.
# A FAIL of P1, P2agg, P2m or the reconversion stops the runner (dispatch section 7 Class A); P3 and P11 are checks
# whose result is recorded, and no later step here depends on them.
set -u
export LC_ALL=C
S3=/mnt/evo/thsxw/womd_train/cl992_s3
WT=/mnt/evo/thsxw/womd_train
PY=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python
C=$S3/code
NICE="nice -n 19 ionice -c2 -n7"
SL_SHA=1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
RL_SHA=a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c
NSHARDS=100
NSCENES=472
TOOL_SHA=baeb535b7203417db6a9a599c64b490b99cf1f0c929541e307a8e94c497209b6
ROOTS="converted_v2 cache_v2 cl211_logs raw/training"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export TMPDIR=$S3/runtime/tmp XDG_CACHE_HOME=$S3/runtime/cache MPLCONFIGDIR=$S3/runtime/mpl
mkdir -p $S3/receipts $S3/logs $S3/meta $S3/manifests $S3/p1 $S3/runtime/tmp $S3/runtime/cache $S3/runtime/mpl

declare -A RC
ORDER=''
STOPPED_AT=''

log() { echo "$(date '+%F %T %z') $*" >> $S3/logs/runner.log; }

run() {  # run NAME CMD...: CMD's stdout and stderr go to receipts/NAME.txt; its exit code is kept
  local name=$1
  shift
  log "START $name"
  "$@" > $S3/receipts/$name.txt 2>&1
  local rc=$?
  RC[$name]=$rc
  ORDER="$ORDER $name"
  log "END $name rc=$rc receipt_sha256=$(sha256sum $S3/receipts/$name.txt | cut -c1-64)"
  return $rc
}

finish() {  # finish STATUS: write STEP2_DONE.json and end
  local first=1 k
  {
    printf '{"status": "%s", "stopped_at": "%s", "ended": "%s", "steps": [' "$1" "$STOPPED_AT" "$(date -Iseconds)"
    for k in $ORDER; do
      [ $first = 1 ] || printf ', '
      first=0
      printf '{"name": "%s", "rc": %s}' "$k" "${RC[$k]}"
    done
    printf ']}\n'
  } > $S3/STEP2_DONE.json
  log "FINISH $1 stopped_at=$STOPPED_AT"
  df -B1 /mnt/evo >> $S3/logs/runner.log
  exit 0
}

stop_at() { STOPPED_AT=$1; finish STOPPED; }

names_check() {  # top-level entries of converted_v2 against the shard list, before any file under it is hashed
  diff <(ls -1A $WT/converted_v2 | sort) <(grep -v '^#' $C/TRAIN_SHARDS_v1.txt | grep -v '^[[:space:]]*$' | sort)
  local rc=$?
  echo "NAMES_CHECK rc=$rc entries=$(ls -1A $WT/converted_v2 | wc -l)"
  return $rc
}

log "RUNNER_START pid=$$ host=$(hostname)"
df -B1 /mnt/evo >> $S3/logs/runner.log

for r in $ROOTS; do
  n=${r//\//_}
  run meta_before_$n $NICE $PY -I -B $C/s3_meta_241.py $WT/$r $S3/meta/before_$n.txt || stop_at meta_before_$n
done

run P1 $NICE $PY -I -B $C/s3checks_r2.py p1 --shard-list $C/TRAIN_SHARDS_v1.txt --shard-list-sha $SL_SHA \
  --raw-list $WT/raw/training/SHA256SUMS_RAW_TRAIN.txt --raw-list-sha $RL_SHA --raw-dir $WT/raw/training --expect-n $NSHARDS
P1RC=$?
if [ $P1RC = 0 ]; then P1S=PASS; else P1S=FAIL; fi
printf '{"status": "%s", "rc": %s, "receipt": "%s", "receipt_sha256": "%s", "written": "%s"}\n' "$P1S" "$P1RC" \
  "$S3/receipts/P1.txt" "$(sha256sum $S3/receipts/P1.txt | cut -c1-64)" "$(date -Iseconds)" > $S3/p1/P1_RESULT.json
[ $P1RC = 0 ] || stop_at P1

run P2agg $NICE $PY -I -B $C/s3checks_r2.py p2agg --converted-root $WT/converted_v2 --aggregate $C/final_aggregate.json \
  --shard-list $C/TRAIN_SHARDS_v1.txt --recorded-prefix $WT/converted_v2 || stop_at P2agg

run P2m_names names_check || stop_at P2m_names
run P2m $NICE $PY -I -B $C/s3checks_r2.py mkmanifest --root $WT/converted_v2 --out $S3/manifests/converted_v2.sha256 || stop_at P2m

run reconvert bash $C/s3_reconvert_00008.sh || stop_at reconvert

run P3 $NICE $PY -I -B $C/s3checks_r2.py p3 --reference $WT/converted_v2/00008 --candidate $S3/reconvert/00008 \
  --reference-prefix $WT/converted_v2 --candidate-prefix $S3/reconvert --receipt $S3/reconvert_logs/00008/receipt.json \
  --expect-scenes $NSCENES --expect-interpreter $PY --expect-tool-sha $TOOL_SHA

run guard_events cat $S3/reconvert_logs/00008/conversion_guard.json

for r in $ROOTS; do
  n=${r//\//_}
  run meta_after_$n $NICE $PY -I -B $C/s3_meta_241.py $WT/$r $S3/meta/after_$n.txt
  run P11_$n $PY -I -B $C/s3checks_r2.py metadiff --row P11_$n --before $S3/meta/before_$n.txt --after $S3/meta/after_$n.txt
done

finish DONE
